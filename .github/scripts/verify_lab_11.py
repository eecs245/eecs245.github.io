"""Follow the published course links and check the Lab 11 downloads."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import urlopen
import time

SITE = "https://eecs245.org/"
RESOURCE = "resources/labs/lab11/"


class Page(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.links = set()
        self.url = url
        self.feed(fetch(url).decode())

    def handle_starttag(self, tag, attrs):
        if tag == "a" and (href := dict(attrs).get("href")):
            self.links.add(urljoin(self.url, href))


def fetch(url):
    with urlopen(f"{url}?verify={time.time_ns()}", timeout=20) as response:
        return response.read()


def verify():
    lab_url = urljoin(SITE, RESOURCE)
    if lab_url not in Page(SITE).links:
        raise ValueError("The homepage does not yet link to Lab 11.")
    links = Page(lab_url).links
    for filename in ("lab11.pdf", "lab11-solutions.pdf"):
        url = urljoin(lab_url, filename)
        if url not in links or fetch(url) != (Path(RESOURCE) / filename).read_bytes():
            raise ValueError(f"The Lab 11 link or download is incorrect: {filename}")


if __name__ == "__main__":
    for attempt in range(30):
        try:
            verify()
            print("Verified homepage → Lab 11 → worksheet and solutions PDFs.")
            break
        except (OSError, ValueError) as error:
            if attempt == 29:
                raise
            print(error, flush=True)
            time.sleep(20)
