"""Fetch and parse RSS into a flat list of headlines."""
import html
import re
import urllib.request
import xml.etree.ElementTree as ET

from .feeds import FEEDS

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")


def _text(node, tag):
    el = node.find(tag)
    if el is None or el.text is None:
        return ""
    return html.unescape(re.sub(r"<[^>]+>", " ", el.text)).strip()


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def parse_feed(name, url, timeout=25):
    raw = fetch(url, timeout=timeout)
    root = ET.fromstring(raw)
    items = []
    for node in root.iter("item"):
        title = _text(node, "title")
        if not title:
            continue
        items.append({
            "source": name,
            "title": title,
            "summary": _text(node, "description")[:600],
            "published": _text(node, "pubDate"),
            "link": _text(node, "link"),
        })
    return items


def collect():
    items, errors = [], []
    for name, url in FEEDS:
        try:
            got = parse_feed(name, url)
            items.extend(got)
        except Exception as e:
            errors.append({"source": name, "url": url, "error": f"{type(e).__name__}: {e}"})
    return items, errors
