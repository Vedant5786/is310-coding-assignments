# AI Chat Log: Web Scraping

AI tool: Claude (Anthropic).

## Prompt 1 (my request)

I asked Claude to catch me up on all of the IS 310 coding assignments and told it my NetID. I asked it to write the files and I would run and commit them.

## Claude's response

Claude read the web scraping homework and summarized it: pick an independent community wiki (not Fandom), check robots.txt, write `wiki_scraping.py` with `requests` and BeautifulSoup, send an honest User-Agent, use `time.sleep`, check the status code, scrape at least two levels of pages, save a CSV or JSON, and write a README with the robots.txt link, the question, and a reflection on proxies.

Decisions:
- Wiki: Tolkien Gateway, one of the wikis the lesson lists.
- Question: does the wiki write more about some peoples of Middle-earth (Dwarves, Elves, Men) than others?
- Level 1 is the category page, level 2 is a random sample of 25 articles per category with a fixed seed.
- The NetID is read from an environment variable so it is not hardcoded in the file.

## Checking the site

Claude opened the robots.txt file and some article pages in my Chrome browser and checked the page structure with JavaScript: category members are links inside `#mw-pages`, and the article text is inside `#mw-content-text .mw-parser-output`. It confirmed that the categories have 74 (Dwarves), 43 (Elves) and 62 (Men) pages.

## Testing

Claude could not reach the wiki from its own workspace, so it tested the script with fake responses: the robots.txt check, a category page, a good page, and a 404 page. The script skipped the 404 page and wrote the correct CSV columns. The real scrape has to be run on my computer.

## After I ran the script

I ran `wiki_scraping.py` on my computer. It scraped 75 pages and printed median word counts of 131 for Elves and 131 for Men. I attached the CSV and asked Claude to check that the equal medians were not a bug.

Claude looked through the CSV. The two medians really are both 131, which is a coincidence (the Elves sample has a Calben page and the Men sample has a Fengel page with 131 words each, and they sit in the middle). Claude then summarized the data and found that the longest pages were groups and ideas and not single characters, and that the three categories were made up of different kinds of pages. That became the "What I found" section of the README. Claude's wording in that section described the result as inconclusive, and I kept it that way.

## What I checked

I read `wiki_scraping.py` so I can explain each part, and I ran it on my own computer to produce `tolkien_gateway_pages.csv`.
