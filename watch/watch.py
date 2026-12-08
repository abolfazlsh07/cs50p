import re
from urllib.parse import urlsplit


def parse(url):
    source = re.search(r"""src\s*=\s*["']([^"']+)["']""", url)
    if not source:
        return None
    parts = urlsplit(source.group(1))
    match = re.fullmatch(r"/embed/([A-Za-z0-9_-]+)", parts.path)
    short_match = re.fullmatch(r"/([A-Za-z0-9_-]+)", parts.path)
    if parts.hostname == "youtu.be" and short_match:
        video_id = short_match.group(1)
    elif parts.hostname in {"youtube.com", "www.youtube.com"} and match:
        video_id = match.group(1)
    else:
        video_id = None
    return f"https://youtu.be/{video_id}" if video_id else None


def main():
    # parse returns None for unrelated iframe sources.
    print(parse(input("HTML: ")))


if __name__ == "__main__":
    main()