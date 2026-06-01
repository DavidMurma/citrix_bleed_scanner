from urllib.parse import urlparse


def validate_target(url):
    parsed = urlparse(url)

    if not parsed.scheme:
        raise ValueError(
            "URL must include http:// or https://"
        )

    if not parsed.netloc:
        raise ValueError(
            "Invalid URL format"
        )

    return url