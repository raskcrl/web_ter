from urllib.parse import parse_qs, urlparse
import re


def _extract_youtube_id(url):
    if not url:
        return ""
    try:
        parsed = urlparse(url.strip())
    except Exception:
        return ""

    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if host.startswith("m."):
        host = host[2:]

    video_id = ""
    if host == "youtu.be":
        video_id = parsed.path.strip("/").split("/")[0]
    elif host in {"youtube.com", "youtube-nocookie.com"}:
        path = parsed.path.strip("/")
        parts = path.split("/") if path else []
        if path == "watch":
            video_id = parse_qs(parsed.query).get("v", [""])[0]
        elif parts[:1] == ["shorts"] and len(parts) > 1:
            video_id = parts[1]
        elif parts[:1] == ["embed"] and len(parts) > 1:
            video_id = parts[1]
        elif parts[:1] == ["v"] and len(parts) > 1:
            video_id = parts[1]

    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id or ""):
        return ""
    return video_id


def youtube_embed_url(url):
    video_id = _extract_youtube_id(url)
    if not video_id:
        return ""
    return f"https://www.youtube-nocookie.com/embed/{video_id}"


from django import template

register = template.Library()
register.filter("youtube_embed_url", youtube_embed_url)
