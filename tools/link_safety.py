"""Reject missing URL values at generated HTML boundaries, preserving label text."""
import re

MISSING = re.compile(r'(^|[/#?=&])(?:null|undefined|none)(?=$|[/#?=&.]|%23)', re.I)
ANCHOR = re.compile(r'<a\b[^>]*\bhref\s*=\s*([\x22\x27])(.*?)\1[^>]*>(.*?)</a>', re.I | re.S)


def valid_link(value):
    return isinstance(value, str) and bool(value.strip()) and not MISSING.search(value.strip())


def strip_missing_links(text):
    return ANCHOR.sub(lambda m: m[0] if valid_link(m[2]) else m[3], text)
