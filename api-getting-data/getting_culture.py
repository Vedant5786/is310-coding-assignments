# getting_culture.py
# GETting Culture Across APIs homework
#
# API 1: the MediaWiki Action API on Tolkien Gateway (no key needed).
# API 2: the Open Library search API (no key needed).
# Connection: for each Tolkien book listed on Tolkien Gateway, look the title up
# in Open Library and see whether the two sources agree.
#
# Before running, set your NetID so the User-Agent says who is asking:
#   Windows PowerShell:  $env:IS310_NETID = "your_netid"
#   macOS / Linux:       export IS310_NETID=your_netid

import csv
import json
import os
import random
import re
import time

import requests

WIKI_API = "https://tolkiengateway.net/w/api.php"
OPEN_LIBRARY_API = "https://openlibrary.org/search.json"
CATEGORY = "Category:Books by J.R.R. Tolkien"
HOW_MANY = 30            # a random sample of the books
DELAY_SECONDS = 1.0
OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "tolkien_gateway_open_library_items.csv")

netid = os.environ.get("IS310_NETID") or input("Enter your NetID for the User-Agent: ").strip()
HEADERS = {
    "User-Agent": f"is310-course-script/1.0 (student project; {netid}@illinois.edu)"
}


def get_json(url, params):
    """GET a URL and return the parsed JSON, or None if anything goes wrong."""
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=15)
    except requests.RequestException as error:
        print(f"  Request failed: {error}")
        return None
    time.sleep(DELAY_SECONDS)
    if response.status_code != 200:
        print(f"  Status code {response.status_code} for {response.url}")
        return None
    try:
        return response.json()
    except ValueError:
        print("  Response was not JSON.")
        return None


def get_wiki_books():
    """API 1: list the pages in the books category, then get page info for each."""
    params = {
        "action": "query", "list": "categorymembers", "cmtitle": CATEGORY,
        "cmlimit": 100, "cmtype": "page", "format": "json",
    }
    data = get_json(WIKI_API, params)
    if data is None:
        return []
    print("Tolkien Gateway response (first 300 characters):")
    print(json.dumps(data)[:300], "\n")
    return data["query"]["categorymembers"]


def get_wiki_info(title):
    """API 1 again: page size and last edited date for one page."""
    params = {"action": "query", "prop": "info", "titles": title, "format": "json"}
    data = get_json(WIKI_API, params)
    if data is None:
        return {}
    pages = data["query"]["pages"]
    return next(iter(pages.values()))


def search_open_library(title):
    """API 2: search Open Library for a Tolkien book with this title."""
    # Wiki titles like "Beowulf: A Translation and Commentary" are longer than
    # the title Open Library has, so cut at a colon, semicolon or bracket.
    short_title = re.split(r"[:;(\[]", title)[0].strip()
    params = {
        "title": short_title, "author": "Tolkien", "limit": 1,
        "fields": "key,title,author_name,first_publish_year,edition_count",
    }
    return short_title, get_json(OPEN_LIBRARY_API, params)


def same_title(a, b):
    """Rough check that two titles are the same book."""
    clean = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower()).replace("the ", "", 1).strip()
    return clean(a) == clean(b)


def main():
    books = get_wiki_books()
    if not books:
        print("No books came back from Tolkien Gateway, so there is nothing to do.")
        return

    random.seed(310)
    sample = random.sample(books, min(HOW_MANY, len(books)))
    rows = []
    printed_open_library = False

    for book in sample:
        title = book["title"]
        print(f"Looking up: {title}")
        info = get_wiki_info(title)
        short_title, result = search_open_library(title)

        if result is not None and not printed_open_library:
            print("Open Library response (first 300 characters):")
            print(json.dumps(result)[:300], "\n")
            printed_open_library = True

        row = {
            "wiki_title": title,
            "wiki_page_length_bytes": info.get("length"),
            "wiki_last_touched": info.get("touched"),
            "open_library_title": None,
            "open_library_first_publish_year": None,
            "open_library_edition_count": None,
            "match": "lookup failed",
        }

        docs = result.get("docs", []) if result else []
        if result is not None and not docs:
            row["match"] = "no result"
        elif docs:
            doc = docs[0]
            row["open_library_title"] = doc.get("title")
            row["open_library_first_publish_year"] = doc.get("first_publish_year")
            row["open_library_edition_count"] = doc.get("edition_count")
            if same_title(short_title, doc.get("title", "")):
                row["match"] = "title match"
            else:
                row["match"] = "different title, check by hand"
        rows.append(row)

    # Only the item data is saved, not the full API responses.
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved {len(rows)} rows to {OUTPUT_FILE}")

    summary = {}
    for row in rows:
        summary[row["match"]] = summary.get(row["match"], 0) + 1
    print("Match results:", summary)


if __name__ == "__main__":
    main()
