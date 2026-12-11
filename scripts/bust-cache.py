#!/usr/bin/env python3
"""Rewrite every ?v=... cache-busting value in the site's HTML from file contents.

    python3 scripts/bust-cache.py          # update files in place
    python3 scripts/bust-cache.py --check  # exit 1 if anything is stale

Any src, href or srcset that points at a local file and ends in ?v=<anything>
gets ?v=<first 10 hex chars of the file's SHA-256>. To cache-bust a new asset,
link it with ?v=0 and run this script (the pre-commit hook and the GitHub
Action run it for you).
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_PREFIX = "/rileyfinck/"  # GitHub Pages project path; "/" once on a custom domain
SKIP_DIRS = {".git", "node_modules", ".lighthouseci"}

REF = re.compile(r'((?:src|href|srcset)=")([^"?#\s]+)\?v=([0-9A-Za-z]+)(")')


def resolve(html_file: Path, url: str) -> Path | None:
    if re.match(r"^[a-z]+:", url) or url.startswith("//"):
        return None
    if url.startswith(SITE_PREFIX):
        return ROOT / url[len(SITE_PREFIX):]
    if url.startswith("/"):
        return ROOT / url.lstrip("/")
    return (html_file.parent / url).resolve()


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:10]


def main() -> int:
    check = "--check" in sys.argv
    stale, missing = [], []
    for html in sorted(ROOT.rglob("*.html")):
        if SKIP_DIRS & set(html.relative_to(ROOT).parts):
            continue
        text = html.read_text()

        def swap(m: re.Match) -> str:
            target = resolve(html, m.group(2))
            if target is None:
                return m.group(0)
            if not target.is_file():
                missing.append(f"{html.relative_to(ROOT)}: {m.group(2)}")
                return m.group(0)
            new = digest(target)
            if new != m.group(3):
                stale.append(f"{html.relative_to(ROOT)}: {m.group(2)} {m.group(3)} -> {new}")
            return f"{m.group(1)}{m.group(2)}?v={new}{m.group(4)}"

        updated = REF.sub(swap, text)
        if updated != text and not check:
            html.write_text(updated)

    for line in missing:
        print(f"missing file: {line}", file=sys.stderr)
    for line in stale:
        print(("stale: " if check else "updated: ") + line)
    if missing:
        return 2
    return 1 if (check and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
