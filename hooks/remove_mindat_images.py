"""Replace Mindat-hosted photos with their original links in rendered pages."""

from __future__ import annotations

import re


_MINDAT_IMAGE = re.compile(
    r'<img\\b(?=[^>]*\\bsrc\\s*=\\s*["\\'](?:https?:)?//(?:www\\.)?mindat\\.org/)[^>]*>',
    re.IGNORECASE | re.DOTALL,
)
_MINDAT_LINK = re.compile(
    r'(?P<open><a\\b(?=[^>]*\\bhref\\s*=\\s*["\\']https?://(?:www\\.)?mindat\\.org/)[^>]*>)'
    r'(?P<body>.*?)'
    r'(?P<close></a>)',
    re.IGNORECASE | re.DOTALL,
)


def _replace_link(match: re.Match[str]) -> str:
    if not _MINDAT_IMAGE.search(match.group("body")):
        return match.group(0)
    return f'{match.group("open")}Ver fotografía en Mindat{match.group("close")}'


def on_page_content(html: str, page, config, files, **kwargs) -> str:
    """Remove remote Mindat images while keeping each photo-page link clickable."""
    html = _MINDAT_LINK.sub(_replace_link, html)
    return _MINDAT_IMAGE.sub("", html)
