#!/usr/bin/env python3
"""Regenerate the Markdown copies (index.md, research.md, ...) from the HTML pages.

Run from anywhere:  python3 scripts/build_md.py
Standard library only. Edit the HTML, run this, commit both.
"""
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://zacburton.com"
PAGES = {  # html source -> (markdown output, canonical path)
    "index.html": ("index.md", "/"),
    "research/index.html": ("research.md", "/research/"),
    "projects/index.html": ("projects.md", "/projects/"),
    "teaching/index.html": ("teaching.md", "/teaching/"),
}


class ToMarkdown(HTMLParser):
    """Converts the small HTML subset these pages use (h1, h2, p, ul/li, a, strong, em, cite, br)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf, self.href = [], "", None
        self.in_main = self.in_header = self.skip = False
        self.stack = []

    def flush(self, prefix="", suffix="\n\n"):
        text = re.sub(r"[ \t\r\n]+", " ", self.buf).strip()
        text = re.sub(r" ?\x00 ?", "  \n  " if prefix.startswith("-") else "  \n", text)
        if text:
            self.out.append(prefix + text + suffix)
        self.buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "header":
            self.in_header = True
        if tag == "main":
            self.in_main = True
        if not (self.in_main or self.in_header):
            return
        if tag in ("h1", "h2", "p", "li", "nav"):
            self.buf = ""
            self.stack.append(tag)
        if self.in_header and tag == "nav":
            self.skip = True
        if tag == "p" and a.get("class") == "site":
            self.skip = True
        if tag == "a":
            self.href = a.get("href")
            self.buf += "["
        if tag == "strong":
            self.buf += "**"
        if tag in ("cite", "em"):
            self.buf += "*"
        if tag == "br":
            self.buf += "\x00"

    def handle_endtag(self, tag):
        if not (self.in_main or self.in_header):
            return
        if tag == "a":
            href = self.href or ""
            if href.startswith("/"):
                href = BASE + href
            elif href and not re.match(r"[a-z]+:", href) and not href.startswith("#"):
                href = BASE + "/" + href
            self.buf += f"]({href})"
        if tag == "strong":
            self.buf += "**"
        if tag in ("cite", "em"):
            self.buf += "*"
        if tag == "h1":
            self.flush("# ")
        if tag == "h2":
            self.flush("## ")
        if tag == "p" and self.stack and self.stack[-1] == "p":
            if not self.skip:
                self.flush()
            else:
                self.buf = ""
            self.skip = False
        if tag == "li":
            self.flush("- ", "\n")
        if tag == "ul":
            self.out.append("\n")
        if tag == "nav":
            self.skip = False
            self.buf = ""
        if tag in ("h1", "h2", "p", "li", "nav") and self.stack:
            self.stack.pop()
        if tag == "header":
            self.in_header = False
        if tag == "main":
            self.in_main = False

    def handle_data(self, data):
        if self.in_main or self.in_header:
            self.buf += data.replace("[", "(").replace("]", ")")


def main():
    for src, (dest, path) in PAGES.items():
        parser = ToMarkdown()
        parser.feed((ROOT / src).read_text())
        body = re.sub(r"\n{3,}", "\n\n", "".join(parser.out)).strip() + "\n"
        (ROOT / dest).write_text(body + f"\n---\nCanonical page: {BASE}{path}\n")
        print("wrote", dest)


if __name__ == "__main__":
    main()
