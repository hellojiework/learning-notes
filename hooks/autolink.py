"""Turn remaining bare URLs into links and open external links in a new tab.

pymdownx.magiclink follows GitHub-style boundaries, so a URL placed directly
after a fullwidth colon (簡報：https://...) is left as plain text. This hook
only rewrites rendered HTML and does not change the Markdown sources.
"""

from html import escape
from html.parser import HTMLParser
import re

URL_RE = re.compile(r"https?://[^\s<]+")
TRAILING = "?!.,:*_~^'\""
SKIP_TAGS = {"a", "code", "pre", "script", "style"}


class _AutolinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.parts = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip_depth += 1
        if tag == "a":
            self.parts.append(_external_anchor(attrs, self.get_starttag_text()))
            return
        self.parts.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and self.skip_depth:
            self.skip_depth -= 1
        self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        if self.skip_depth:
            self.parts.append(data)
            return
        self.parts.append(_linkify(data))

    def handle_entityref(self, name):
        self.parts.append(f"&{name};")

    def handle_charref(self, name):
        self.parts.append(f"&#{name};")

    def handle_comment(self, data):
        self.parts.append(f"<!--{data}-->")

    def handle_decl(self, decl):
        self.parts.append(f"<!{decl}>")


def _split_url(raw):
    url = raw
    trail = ""
    while url and url[-1] in TRAILING:
        trail = url[-1] + trail
        url = url[:-1]
    while url.endswith(")") and url.count("(") < url.count(")"):
        trail = ")" + trail
        url = url[:-1]
    return url, trail


def _external_anchor(attrs, original):
    href = dict(attrs).get("href") or ""
    if not href.startswith(("http://", "https://")):
        return original
    attr_map = dict(attrs)
    attr_map["target"] = "_blank"
    rel = set((attr_map.get("rel") or "").split())
    rel.update({"noopener", "noreferrer"})
    attr_map["rel"] = " ".join(sorted(rel))
    rendered = " ".join(
        f'{name}="{escape(value, quote=True)}"' if value is not None else name
        for name, value in attr_map.items()
    )
    return f"<a {rendered}>"


def _linkify(text):
    def replace(match):
        url, trail = _split_url(match.group(0))
        if not url:
            return match.group(0)
        href = escape(url, quote=True)
        label = escape(url)
        return (
            f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>{trail}'
        )

    return URL_RE.sub(replace, text)


def on_page_content(html, **kwargs):
    parser = _AutolinkParser()
    parser.feed(html)
    parser.close()
    return "".join(parser.parts)
