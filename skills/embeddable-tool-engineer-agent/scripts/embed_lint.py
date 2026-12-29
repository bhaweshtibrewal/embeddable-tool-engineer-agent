#!/usr/bin/env python3
"""Lint an embeddable tool's front-end files for common embed mistakes. Standard library only.

usage: embed_lint.py <folder or file> [...]
Scans .html .htm .js .jsx .ts .tsx .css .vue .svelte files. Exit 1 when any problem is found.
"""
import pathlib
import re
import sys

EXT = {".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".css", ".vue", ".svelte"}
CHECKS = [
    (re.compile(r"postMessage\([^)]*,\s*['\"]\*['\"]"), "postMessage to any origin: name the exact host origin"),
    (re.compile(r"documentElement\.(scrollHeight|offsetHeight)|document\.body\.(scrollHeight|offsetHeight)"),
     "height measured from the document: measure a content wrapper instead"),
    (re.compile(r"(sk-[A-Za-z0-9]{16,}|service_role|SERVICE_ROLE|api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,})"),
     "looks like a secret in browser code: move it to the server"),
    (re.compile(r"font-size\s*:\s*(1[0-5]|[0-9])px"), "font size under 16px: inputs this small make phones zoom"),
]
LISTENER = re.compile(r"addEventListener\(\s*['\"]message['\"]")
ORIGIN = re.compile(r"\.origin\b")
VIEWPORT = re.compile(r"<meta[^>]+name=['\"]viewport['\"]", re.I)


def files(paths):
    for p in map(pathlib.Path, paths):
        if p.is_dir():
            yield from (f for f in sorted(p.rglob("*")) if f.suffix in EXT and "node_modules" not in f.parts)
        elif p.suffix in EXT:
            yield p


def lint_text(name, text):
    probs = []
    for i, line in enumerate(text.splitlines(), 1):
        for rx, msg in CHECKS:
            if rx.search(line):
                probs.append(f"{name}:{i}: {msg}")
    if LISTENER.search(text) and not ORIGIN.search(text):
        probs.append(f"{name}: message listener without an origin check")
    if name.endswith((".html", ".htm")) and "<head" in text.lower() and not VIEWPORT.search(text):
        probs.append(f"{name}: no viewport meta tag")
    return probs


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    probs = []
    for f in files(argv):
        probs += lint_text(str(f), f.read_text(encoding="utf-8", errors="ignore"))
    for p in probs:
        print(p)
    print(f"embed_lint: {len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
