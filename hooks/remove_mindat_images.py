"""Remove Mindat-sourced images from rendered pages while preserving photo links."""

from __future__ import annotations

import re


_IMAGE_TAG = re.compile(r"<img\\b[^>]*>", re.IGNORECASE | re.DOTALL)
_MINDAT_IMAGE = re.compile(
    r"""<img\\b(?=[^>]*\\bsrc\\s*=\\s*['"](?:https?:)?//(?:www\\.)?mindat\\.org/)[^>]*>""",
    re.IGNORECASE | re.DOTALL,
)
_MINDAT_LINK = re.compile(
    r"""(?P<open><a\\b(?=[^>]*\\bhref\\s*=\\s*['"]https?://(?:www\\.)?mindat\\.org/)[^>]*>)"""
    r"(?P<body>.*?)"
    r"(?P<close></a\\s*>)",
    re.IGNORECASE | re.DOTALL,
)
_TABLE_ROW = re.compile(r"<tr\\b[^>]*>.*?</tr\\s*>", re.IGNORECASE | re.DOTALL)


def _replace_image_link(match: re.Match[str]) -> str:
    """Keep the Mindat photo page link, but do not embed its image."""
    if not _IMAGE_TAG.search(match.group("body")):
        return match.group(0)
    return f'{match.group("open")}Ver fotografía en Mindat{match.group("close")}'


def _remove_linked_row_images(match: re.Match[str]) -> str:
    """Remove copied/local image files when that same photo row cites Mindat."""
    row = match.group(0)
    if not _MINDAT_LINK.search(row):
        return row
    return _IMAGE_TAG.sub("", row)


def on_page_content(html: str, page, config, files, **kwargs) -> str:
    """Filter only Mindat photos; preserve unrelated images and all Mindat links."""
    html = _MINDAT_LINK.sub(_replace_image_link, html)
    html = _TABLE_ROW.sub(_remove_linked_row_images, html)
    return _MINDAT_IMAGE.sub("", html)
