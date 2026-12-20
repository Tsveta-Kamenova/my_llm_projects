from functools import lru_cache
from urllib.parse import urljoin, urldefrag, urlparse

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

# Tags that rarely contain the page's real content
NOISE_TAGS = ["script", "style", "noscript", "svg", "img", "input",
              "form", "nav", "header", "footer", "aside"]

# One shared session reuses connections between requests
session = requests.Session()
session.headers.update(HEADERS)


@lru_cache(maxsize=64)
def _fetch_html(url):
    """Download a page once and keep the raw bytes, so repeated calls
    for the same URL do not download it again."""
    response = session.get(url, timeout=10)
    response.raise_for_status()
    content_type = response.headers.get("Content-Type", "")
    if "html" not in content_type.lower():
        raise ValueError(f"Not an HTML page ({content_type or 'unknown type'}): {url}")
    return response.content


def fetch_website_contents(url, max_chars=20_000):
    """Return the title and main text of the page, cut at a line break
    so it never ends in the middle of a word."""
    soup = BeautifulSoup(_fetch_html(url), "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else "No title found"

    # Prefer the main content area when the page marks one
    container = soup.find("main") or soup.find("article") or soup.body
    
    text = ""
    if container:
        # Inside <main> or <article>, a <header> or <footer> usually belongs to the content
        noise = NOISE_TAGS if container is soup.body else [
            t for t in NOISE_TAGS if t not in ("header", "footer")
        ]
        for tag in container(noise):
            tag.decompose()
        text = container.get_text(separator="\n", strip=True)

    result = f"{title}\n\n{text}"
    if len(result) <= max_chars:
        return result
    cut = result[:max_chars]
    return cut.rsplit("\n", 1)[0] if "\n" in cut else cut


def fetch_website_links(url, same_site_only=False):
    """Return clean, absolute, de-duplicated http(s) links found on the page."""
    soup = BeautifulSoup(_fetch_html(url), "html.parser")
    site = urlparse(url).netloc
    links = []

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if not href or href.startswith("#"):
            continue
        absolute, _ = urldefrag(urljoin(url, href))
        if urlparse(absolute).scheme not in ("http", "https"):
            continue  # skips mailto:, tel:, javascript:
        if same_site_only and urlparse(absolute).netloc != site:
            continue
        links.append(absolute)

    return list(dict.fromkeys(links))  # removes duplicates, keeps order