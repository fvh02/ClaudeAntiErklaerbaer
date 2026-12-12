#!/usr/bin/env python3
"""Flags explanatory filler text and vague control labels in UI code.

Usage: check.py <folder-or-file> [...]
Scans .swift, .html, .js, .jsx, .ts and .tsx files. Exit code 1 if anything was found.
"""
import re
import sys
from pathlib import Path

SKIP_DIRS = {"node_modules", ".build", "build", "dist", "Vendor", "Pods", ".git", "DerivedData", "xtool"}
EXTENSIONS = {".swift", ".html", ".js", ".jsx", ".ts", ".tsx"}
STATUS_EMOJI = re.compile(r"[✅❌⚠\U0001F389\U0001F680✨\U0001F525\U0001F44B\U0001F4A1]")
WORD = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿß]{2,}")

# Labels that do not say what happens (English and German). Fine only for acknowledging alerts.
VAGUE = {"ok", "yes", "no", "submit", "continue", "go", "proceed", "confirm", "delete", "remove", "load", "check", "end",
         "ja", "nein", "weiter", "bestätigen", "löschen", "entfernen", "laden", "prüfen", "beenden", "absenden"}


def is_sentence(text: str) -> bool:
    """A static string of six or more words reads as an explanation. Interpolations do not count as words."""
    has_placeholder = "\\(" in text or "${" in text or "{" in text
    plain = re.sub(r"\\\([^)]*\)|\$\{[^}]*\}|\{[^}]*\}", " ", text)
    return len(WORD.findall(plain)) >= (10 if has_placeholder else 6)


def string_literals(code: str):
    return re.findall(r"\"((?:[^\"\\\n]|\\.)*)\"|'((?:[^'\\\n]|\\.)*)'|`((?:[^`\\]|\\.)*)`", code)


def block_after(text: str, start: int) -> str:
    depth, i = 1, start
    while i < len(text) and depth:
        depth += (text[i] == "{") - (text[i] == "}")
        i += 1
    return text[start:i]


def check_swift(text: str):
    hits = []
    for m in re.finditer(r"\b(footer|description|message):\s*\{", text):
        block = block_after(text, m.end())
        literals = [a for a, _, _ in string_literals(block)]
        kind = {"footer": "footer with a sentence", "description": "empty-state description",
                "message": "dialog message"}[m.group(1)]
        if m.group(1) == "footer" and not any(is_sentence(t) for t in literals):
            continue
        if m.group(1) == "message" and not any(len(WORD.findall(t)) >= 2 for t in literals):
            continue
        hits.append((text.count("\n", 0, m.start()) + 1, kind))
    for no, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("//"):
            continue
        if re.search(r"\bdescription:\s*Text\(", line):
            hits.append((no, "empty-state description"))
        for t in re.findall(r"Text\(\s*\"((?:[^\"\\]|\\.)*)\"", line):
            if is_sentence(t):
                hits.append((no, "explanatory sentence"))
        for t in re.findall(r"(?:Button|Label)\(\s*\"([^\"]+)\"", line):
            acknowledges = t.strip().lower() == "ok" and re.search(r"=\s*nil|dismiss|alert", line)
            if t.strip().lower() in VAGUE and not acknowledges:
                hits.append((no, f"vague action label \"{t}\""))
        if STATUS_EMOJI.search(line) and '"' in line:
            hits.append((no, "emoji as status"))
    return hits


def check_web(text: str):
    hits = []
    for no, line in enumerate(text.splitlines(), 1):
        if re.search(r"class=[\"'][^\"']*\b(hint|help|info|note|muted|leise|hinweis)\b[^\"']*[\"'][^>]*>([^<$]{30,})", line):
            hits.append((no, "hint paragraph"))
        for m in re.finditer(r"confirm\(\s*([\"'`])(.*?)\1", line):
            if is_sentence(m.group(2)):
                hits.append((no, "long confirm() text"))
        for m in re.finditer(r">([^<>{}\n]{20,})<", line):
            if is_sentence(m.group(1)) and not re.search(r"<(script|style|code|pre)", line):
                hits.append((no, "explanatory sentence"))
        for m in re.finditer(r"<button[^>]*>\s*([^<]{1,20}?)\s*</button>", line):
            if m.group(1).strip().lower() in VAGUE:
                hits.append((no, f"vague action label \"{m.group(1).strip()}\""))
        if STATUS_EMOJI.search(line):
            hits.append((no, "emoji as status"))
    return hits


def files(paths):
    for p in paths:
        if p.is_file():
            yield p
            continue
        for f in p.rglob("*"):
            if f.suffix in EXTENSIONS and not SKIP_DIRS.intersection(f.parts) and not f.name.endswith(".min.js"):
                yield f


def main():
    paths = [Path(a) for a in sys.argv[1:]] or [Path.cwd()]
    total = 0
    for f in sorted(files(paths)):
        text = f.read_text(errors="ignore")
        hits = check_swift(text) if f.suffix == ".swift" else check_web(text)
        lines = text.splitlines()
        for no, kind in sorted(set(hits)):
            print(f"{f}:{no}: {kind}: {lines[no - 1].strip()[:140]}")
            total += 1
    print(f"\n{total} finding(s)" if total else "Clean: no explanatory text or vague labels found.")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
