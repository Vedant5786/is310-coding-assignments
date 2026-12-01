# GETting Culture Across APIs

## What this folder has

- `getting_culture.py`: the script
- `tolkien_gateway_open_library_items.csv`: the item data it saved (not the full API responses)
- `requirements.txt`: `requests`
- `ai-chat-log.md`: record of the AI help I used

No API keys were needed, so none are in this folder.

## What the script does

1. **API 1, the MediaWiki Action API on Tolkien Gateway.** It lists the pages in `Category:Books by J.R.R. Tolkien` and prints the response. For each book in a random sample of 30 it asks for the page's size and last edit date.
2. **API 2, the Open Library search API.** For each book it searches by title and author "Tolkien" and prints the first response.
3. **Connecting them.** The wiki title is the item I look up in Open Library. If the titles agree, it is marked `title match`. If Open Library returns a different title it is marked `different title, check by hand`, and if it returns nothing it is marked `no result`. A failed request is `lookup failed`.
4. It checks the status code before reading JSON, and a bad lookup only adds a row with a note and does not stop the script.

I chose Open Library because it needs no key and it describes books through editions, which is a different way to organize them than a fan wiki.

## How to run it

```
python -m venv .venv
.venv\Scripts\Activate.ps1      (Windows PowerShell)
python -m pip install -r requirements.txt
$env:IS310_NETID = "your_netid"
python getting_culture.py
```

On macOS or Linux use `source .venv/bin/activate` and `export IS310_NETID=your_netid`.

## What I found

Of the 30 books in my sample, 23 were marked `title match`, 5 were `different title, check by hand` and 2 had `no result`. When I looked through the rows, the labels were not as clean as they seem.

- **One "match" is not a good match.** The wiki page "Beowulf: A Translation and Commentary" matched an Open Library record called "Beowulf" that has no publish year and zero editions. My script cuts titles at the colon before searching, so it ended up with a different, thinner record. I would not trust that row.
- **Bundled titles.** "Tree and Leaf; Smith of Wootton Major; The Homecoming of Beorhtnoth" matched only "Tree and Leaf", because the script cuts at the semicolon. The wiki treats the bundle as one book, and Open Library has the parts as separate records.
- **Three wiki pages, one library record.** "Leaf by Niggle", "Leaf by Niggle (book)" and "Leaf by Niggle (paperback)" all matched the same Open Library work, "Leaf by Niggle / Smith of Wootton Major" (first published 1985, 2 editions). The wiki keeps a page for each version, but Open Library keeps one work.
- **Different titles that are really the same book.** "Unfinished Tales" matched "Unfinished Tales of Númenor and Middle-earth", which is a longer title for the same thing. "Bilbo's Last Song (at the Grey Havens)" was marked different only because Open Library capitalizes "At". My title check is too strict for cases like these.
- **No result.** "The Devil's Coach-Horses (booklet)" and "The Middle-earth Treasury" were not found.

The Open Library edition counts were uneven. The median was 13 editions, but The Hobbit had 482 and The Fellowship of the Ring had 319. I also compared the wiki page length with the edition count for the 28 books that had a count, and the correlation was weak (about 0.32). A longer wiki page does not clearly mean a book has more editions.

## Comparing the two APIs

**What each one asked of me.** Neither API needed a key or an account. Both are public and use GET requests. The MediaWiki API on Tolkien Gateway did not ask for anything special, but the wiki's robots.txt says some bots go too fast and get blocked, so I sent a User-Agent with my NetID anyway and waited a second between requests. Open Library asks developers to identify themselves with a User-Agent that has contact information, and that suggests its intended users are developers, researchers and library projects who might send many requests. The MediaWiki API feels aimed at people who already know the wiki software, since the same API works on any MediaWiki site and the parameters are not easy to guess.

**Rate limits.** I did not hit a rate limit in my small run, but both services expect polite use. Open Library says identified requests get 3 requests per second and unidentified ones get 1, and that its API is not meant for bulk downloading. The wiki's robots.txt warns about spiders that ignore 429 rate limit responses. That tells me both expect people to use them at a small scale, in sample sizes like mine and not whole site downloads.

**How the data is shaped.** The MediaWiki response is nested and keyed by page id, so even a simple fact like page length takes a few steps to reach. It is organized around pages and categories, which makes questions like "what pages belong to this group" easy and questions like "who wrote this book and when" hard, since that information is in the text of the page and not in fields. Open Library is organized around works and editions, with fields for author, first publish year and edition count. That makes questions about publication easy, but it cannot say anything about how readers or fans talk about a book.

**Who runs it and what happens if it goes away.** Tolkien Gateway is run by a fan community. I could not tell from the API how it is funded, so I do not know how stable it is. Open Library is a project of the Internet Archive, a nonprofit. If either one shut down or started charging, a project that depended on the API would lose that data source, so saving the item data to a file, as this script does, is a safer choice than querying live every time.

**What is missing, and whose culture is shown.** The wiki lists things that Open Library does not treat as books, such as an audiobooks page and categories of documents, so those lookups fail or match something else. That is a finding and not just an error: the wiki's idea of a "book" and the library's idea of a "work" are different. Both sources are mostly in English and focus on English language editions. Open Library's records depend on what volunteers and libraries have entered, so translations and small press printings are less likely to be there, and the wiki only documents what fans decided to write about.
