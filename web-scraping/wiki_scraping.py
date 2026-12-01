# wiki_scraping.py
# Community Wikis and Web Scraping homework
#
# Question: does Tolkien Gateway write more about some peoples of Middle-earth
# than others? I scrape three category pages (level 1) and then a sample of the
# character pages listed in them (level 2), and count simple things on each page.
#
# Before running, set your NetID so the User-Agent says who is scraping:
#   Windows PowerShell:  $env:IS310_NETID = "your_netid"
#   macOS / Linux:       export IS310_NETID=your_netid

import csv
import os
import random
import statistics
import time
from urllib import robotparser
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://tolkiengateway.net"
CATEGORIES = ["Dwarves", "Elves", "Men"]
PAGES_PER_CATEGORY = 25      # a random sample so the scrape stays small and polite
DELAY_SECONDS = 1.5          # pause between requests
OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tolkien_gateway_pages.csv")

netid = os.environ.get("IS310_NETID") or input("Enter your NetID for the User-Agent: ").strip()
HEADERS = {
    "User-Agent": f"is310-course-scraper/1.0 (student project; {netid}@illinois.edu)"
}


def get_page(url):
    """Download a page. Return the response, or None if it did not work."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
    except requests.RequestException as error:
        print(f"  Request failed for {url}: {error}")
        return None
    time.sleep(DELAY_SECONDS)
    if response.status_code != 200:
        print(f"  Skipping {url}: status code {response.status_code}")
        return None
    return response


def allowed_by_robots():
    """Read robots.txt and check that our User-Agent may fetch pages."""
    response = requests.get(BASE_URL + "/robots.txt", headers=HEADERS, timeout=15)
    time.sleep(DELAY_SECONDS)
    if response.status_code != 200:
        print(f"Could not read robots.txt (status {response.status_code}). Stopping to be safe.")
        return None
    parser = robotparser.RobotFileParser()
    parser.parse(response.text.splitlines())
    return parser


def get_category_members(category):
    """Level 1: read a category page and return a list of (title, url)."""
    url = f"{BASE_URL}/wiki/Category:{category}"
    response = get_page(url)
    if response is None:
        return []
    soup = BeautifulSoup(response.text, "html.parser")
    members = []
    for link in soup.select("#mw-pages li a"):
        members.append((link.get_text(strip=True), urljoin(BASE_URL, link["href"])))
    return members


def scrape_article(category, title, url):
    """Level 2: read one article and count things on it."""
    response = get_page(url)
    if response is None:
        return None
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.select_one("#mw-content-text .mw-parser-output")
    if content is None:
        print(f"  No article content found on {url}")
        return None

    paragraphs = content.find_all("p")
    word_count = sum(len(p.get_text().split()) for p in paragraphs)
    return {
        "category": category,
        "title": title,
        "url": url,
        "paragraphs": len(paragraphs),
        "words_in_paragraphs": word_count,
        "sections": len(content.find_all("h2")),
        "images": len(content.find_all("img")),
        "links_in_paragraphs": len([a for p in paragraphs for a in p.find_all("a", href=True)
                                    if a["href"].startswith("/wiki/")]),
        "category_tags": len(soup.select("#catlinks li")),
    }


def main():
    robots = allowed_by_robots()
    if robots is None:
        return

    random.seed(310)   # so the same sample is picked every time
    rows = []

    for category in CATEGORIES:
        print(f"Category: {category}")
        url = f"{BASE_URL}/wiki/Category:{category}"
        if not robots.can_fetch(HEADERS["User-Agent"], url):
            print("  robots.txt does not allow this page. Skipping.")
            continue
        members = get_category_members(category)
        print(f"  Found {len(members)} pages in the category.")
        sample = random.sample(members, min(PAGES_PER_CATEGORY, len(members)))

        for title, page_url in sample:
            if not robots.can_fetch(HEADERS["User-Agent"], page_url):
                print(f"  robots.txt does not allow {page_url}. Skipping.")
                continue
            print(f"  Scraping {title}")
            row = scrape_article(category, title, page_url)
            if row:
                rows.append(row)

    if not rows:
        print("Nothing was scraped, so no file was written.")
        return

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved {len(rows)} rows to {OUTPUT_FILE}")

    print("\nMedian words in paragraphs by category:")
    for category in CATEGORIES:
        counts = [r["words_in_paragraphs"] for r in rows if r["category"] == category]
        if counts:
            print(f"  {category}: {statistics.median(counts)} (from {len(counts)} pages)")


if __name__ == "__main__":
    main()
