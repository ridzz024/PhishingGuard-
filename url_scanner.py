import ipaddress
import re
from dataclasses import dataclass
from urllib.parse import urlsplit


_SHORTENERS = {
    "bit.ly",
    "goo.gl",
    "is.gd",
    "ow.ly",
    "t.co",
    "tinyurl.com",
}
_SUSPICIOUS_TERMS = re.compile(
    r"(?:^|[^a-z0-9])(account|bank|billing|confirm|login|password|secure|"
    r"signin|update|verify|wallet)(?:$|[^a-z0-9])",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class URLAssessment:
    normalized_url: str
    score: int
    level: str
    indicators: tuple[str, ...]


def analyze_url(value: str) -> URLAssessment:
    raw_url = value.strip()
    if not raw_url:
        raise ValueError("Enter a website URL.")

    candidate = raw_url if "://" in raw_url else f"https://{raw_url}"
    try:
        parsed = urlsplit(candidate)
        hostname = parsed.hostname
        parsed.port
    except ValueError as exc:
        raise ValueError("Enter a valid website URL.") from exc

    if parsed.scheme.lower() not in {"http", "https"} or not hostname:
        raise ValueError("Enter a valid HTTP or HTTPS website URL.")
    if any(character.isspace() for character in hostname):
        raise ValueError("The website address cannot contain spaces.")

    try:
        ascii_hostname = hostname.encode("idna").decode("ascii").lower()
    except UnicodeError as exc:
        raise ValueError("The website domain is invalid.") from exc

    indicators = []
    score = 0

    try:
        ipaddress.ip_address(ascii_hostname)
    except ValueError:
        pass
    else:
        score += 3
        indicators.append("The host is an IP address rather than a domain name.")

    if any(label.startswith("xn--") for label in ascii_hostname.split(".")):
        score += 2
        indicators.append("The domain uses an internationalized (punycode) label.")

    if parsed.username is not None or parsed.password is not None:
        score += 3
        indicators.append("The URL contains user information before the host.")

    if any(
        ascii_hostname == domain or ascii_hostname.endswith(f".{domain}")
        for domain in _SHORTENERS
    ):
        score += 2
        indicators.append("The URL uses a known link-shortening service.")

    labels = ascii_hostname.split(".")
    if len(labels) >= 5:
        score += 2
        indicators.append("The host contains several subdomain levels.")
    elif len(labels) == 4:
        score += 1
        indicators.append("The host contains multiple subdomain levels.")

    if len(candidate) > 200:
        score += 2
        indicators.append("The URL is unusually long.")
    elif len(candidate) > 100:
        score += 1
        indicators.append("The URL is long.")

    if parsed.scheme.lower() == "http":
        score += 1
        indicators.append("The URL does not use HTTPS.")

    if _SUSPICIOUS_TERMS.search(f"{ascii_hostname}{parsed.path}"):
        score += 1
        indicators.append("The host or path contains a sensitive-action keyword.")

    score = min(score, 10)
    if score >= 5:
        level = "High"
    elif score >= 2:
        level = "Some"
    else:
        level = "Low"

    return URLAssessment(candidate, score, level, tuple(indicators))
