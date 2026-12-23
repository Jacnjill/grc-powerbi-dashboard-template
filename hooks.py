"""MkDocs hooks: downloads from downloads.yml, the page "At a glance" block, role tags and legacy URLs."""

from __future__ import annotations

import posixpath
import shutil
import subprocess
from datetime import date
from pathlib import Path

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.plugins import event_priority

ROOT = Path(__file__).resolve().parent
DEST = ROOT / "docs" / "downloads"
MANIFEST = ROOT / "downloads.yml"
RAW = "https://raw.githubusercontent.com/Jacnjill/grc-powerbi-dashboard-template/main/"
PLACEHOLDER = "<!-- downloads:all -->"

ROLES = {
    "ciso": ("CISO / Head of Security", "roles/ciso.md"),
    "grc": ("GRC / ISMS analyst", "roles/grc-analyst.md"),
    "auditor": ("Internal auditor", "roles/internal-auditor.md"),
    "owner": ("Control owner / auditee", "roles/control-owner.md"),
    "risk": ("Risk manager", "roles/risk-manager.md"),
    "privacy": ("Privacy officer / DPO", "roles/privacy-officer.md"),
    "engineer": ("Security engineer", "roles/security-engineer.md"),
    "smb": ("Small-business owner", "roles/smb-owner.md"),
}
GLANCE_FIELDS = [("purpose", "Purpose"), ("inputs", "Inputs"), ("outputs", "Outputs"), ("tools", "Tools")]

_manifest: dict = {}
_nav_titles: dict[str, str] = {}


def _walk_nav(items) -> None:
    for item in items or []:
        if isinstance(item, dict):
            for title, value in item.items():
                if isinstance(value, str):
                    _nav_titles[value] = title
                else:
                    _walk_nav(value)


def _load_manifest() -> dict:
    data = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
    for group in data["groups"]:
        for f in group["files"]:
            src = f["src"]
            f["name"] = Path(src).name
            f["dest"] = src if src.startswith("powerquery/") else f["name"]
            if not (ROOT / src).is_file():
                raise PluginError(f"downloads.yml: file not found: {src}")
    return data


def _all_files() -> list[dict]:
    return [f for g in _manifest["groups"] for f in g["files"]]


def _last_updated(src: str) -> str:
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", src], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        out = ""
    return out or date.fromtimestamp((ROOT / src).stat().st_mtime).isoformat()


def _size(src: str) -> str:
    n = (ROOT / src).stat().st_size
    return f"{n / 1024:.0f} KB" if n >= 1024 else f"{n} B"


def _rel(target: str, page) -> str:
    return posixpath.relpath(target, posixpath.dirname(page.file.src_uri) or ".")


def on_config(config):
    global _manifest
    _manifest = _load_manifest()
    _walk_nav(config["nav"])
    for f in _all_files():
        if f.get("page") and f["page"] not in _nav_titles:
            raise PluginError(f"downloads.yml: page {f['page']} is not in the nav")
    return config


def on_pre_build(config) -> None:
    if DEST.exists():
        shutil.rmtree(DEST)
    for f in _all_files():
        target = DEST / f["dest"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f["src"], target)
    for item in _manifest.get("legacy", []):
        url = item["url"]
        if url.startswith("downloads/"):
            target = DEST / url.removeprefix("downloads/")
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / item["src"], target)


def _downloads_tables(page) -> str:
    out = []
    for group in _manifest["groups"]:
        out += [f"## {group['title']}", ""]
        if group.get("intro"):
            out += [group["intro"].strip(), ""]
        out += ["| File | What it is | You need | Size | Updated | Explained on |",
                "| --- | --- | --- | ---: | --- | --- |"]
        for f in group["files"]:
            link = f"[{f['name']}]({_rel('downloads/' + f['dest'], page)})"
            raw = f"<br><small>[raw file]({RAW}{f['src']})</small>"
            built = f"<br><small>Built by `{f['built_by']}`</small>" if f.get("built_by") else ""
            where = f"[{_nav_titles[f['page']]}]({_rel(f['page'], page)})" if f.get("page") else ""
            out.append(f"| {link}{raw} | {f['desc']}{built} | {f.get('needs', '')} | {_size(f['src'])} | "
                       f"{_last_updated(f['src'])} | {where} |")
        out.append("")
    for folder in _manifest.get("folders", []):
        out += [f"## {folder['title']}", ""]
        if folder.get("intro"):
            out += [folder["intro"].strip(), ""]
        out += ["| Folder | What it is | You need | Explained on |", "| --- | --- | --- | --- |"]
        where = f"[{_nav_titles[folder['page']]}]({_rel(folder['page'], page)})" if folder.get("page") else ""
        out += [f"| [{folder['name']}]({folder['url']}) | {folder['desc']} | {folder.get('needs', '')} | {where} |", ""]
    return "\n".join(out)


def _glance(page) -> str:
    meta = page.meta
    lines = ['!!! abstract "At a glance"', ""]
    for key, label in GLANCE_FIELDS:
        if meta.get(key):
            lines.append(f"    - **{label}:** {meta[key]}")
    roles = meta.get("roles") or []
    for r in roles:
        if r not in ROLES:
            raise PluginError(f"{page.file.src_uri}: unknown role '{r}'")
    if roles:
        links = ", ".join(f"[{ROLES[r][0]}]({_rel(ROLES[r][1], page)})" for r in roles)
        lines.append(f"    - **For:** {links}")
    names = {f["name"]: f for f in _all_files()}
    dl = meta.get("downloads") or []
    for n in dl:
        if n not in names:
            raise PluginError(f"{page.file.src_uri}: download '{n}' is not in downloads.yml")
    if dl:
        links = ", ".join(f"[{n}]({_rel('downloads/' + names[n]['dest'], page)})" for n in dl)
        lines.append(f"    - **Downloads:** {links}")
    nxt = meta.get("next")
    if nxt:
        lines.append(f"    - **Next step:** [{nxt['title']}]({nxt['url']})")
    return "\n".join(lines) + "\n"


@event_priority(100)
def on_page_markdown(markdown: str, page, config, files) -> str:
    roles = page.meta.get("roles")
    if roles and "tags" not in page.meta:
        page.meta["tags"] = [ROLES[r][0] for r in roles if r in ROLES]
    if PLACEHOLDER in markdown:
        markdown = markdown.replace(PLACEHOLDER, _downloads_tables(page))
    if page.meta.get("purpose"):
        lines = markdown.split("\n")
        for i, line in enumerate(lines):
            if line.startswith("# "):
                lines.insert(i + 1, "\n" + _glance(page))
                break
        markdown = "\n".join(lines)
    return markdown


def on_post_build(config) -> None:
    site_dir = Path(config["site_dir"])
    # Stop GitHub Pages running Jekyll over the already-built MkDocs site.
    (site_dir / ".nojekyll").write_text("")
    for item in _manifest.get("legacy", []):
        target = site_dir / item["url"]
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / item["src"], target)
