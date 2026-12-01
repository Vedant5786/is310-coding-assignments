# Web Scraping: Tolkien Gateway

## What this folder has

- `wiki_scraping.py`: the scraper
- `tolkien_gateway_pages.csv`: the data it saved
- `requirements.txt`: packages needed (`requests` and `beautifulsoup4`)
- `ai-chat-log.md`: record of the AI help I used

## The wiki and my question

I scraped **Tolkien Gateway** (https://tolkiengateway.net), an independent, volunteer written wiki about J.R.R. Tolkien's work. It is one of the wikis the course lesson said was reachable, and it is not behind Cloudflare bot protection.

My question is: **does Tolkien Gateway write more about some peoples of Middle-earth than others?** The script compares article pages from three categories: Dwarves, Elves and Men. Researchers who study fan communities and how they document fiction could care about this, because a wiki shows what a community decides is worth writing about, and that is not always the same thing as what an author wrote about.

## robots.txt

The robots.txt file is here: https://tolkiengateway.net/robots.txt

It does not block general crawlers from the article or category pages that I use. It blocks a list of specific bots by name, such as GPTBot, SEO crawlers, `wget` and `libwww`, and it blocks any agent that calls itself `fast`. It also says in a comment that some spiders go much too fast and that sites that do this may get blocked. My script sends its own User-Agent that names the course and my NetID, waits 1.5 seconds between requests, checks `robots.txt` with Python's `robotparser` before each page, and only scrapes a sample of 75 pages in total.

## How it works

1. **Level 1:** the script downloads each category page (for example `Category:Dwarves`) and collects the links to the pages inside it.
2. **Level 2:** it picks a random sample of 25 pages from each category (the random seed is fixed, so the sample is repeatable) and downloads each one.
3. For each article it counts the paragraphs, the words inside paragraphs, the `h2` sections, the images, the links to other wiki pages inside paragraphs, and the category tags at the bottom.

It checks `response.status_code` and skips any page that does not return 200.

## How to run it

```
python -m venv .venv
.venv\Scripts\Activate.ps1      (Windows PowerShell)
python -m pip install -r requirements.txt
$env:IS310_NETID = "your_netid"
python wiki_scraping.py
```

On macOS or Linux use `source .venv/bin/activate` and `export IS310_NETID=your_netid`. The script saves `tolkien_gateway_pages.csv` in this folder and prints the median word count for each category at the end.

## What I found

I scraped 75 pages, 25 from each category. The median number of words in paragraphs was 181 for Dwarves, 131 for Elves and 131 for Men. The averages tell a different story: 474 words for Elves, 411 for Men and 365 for Dwarves. The averages are higher because a few pages are very long. The five longest pages were Great Journey (3,614 words), Firstborn (2,562), Hobbits (2,366), Men (2,283) and Durin's Folk (1,666). None of those is a single character. They are about a group of people or an idea.

Looking through the titles, 25 of the 75 pages are about a group or an idea (like Hobbits, Firstborn or Elven customs) and the other 50 are about one character. This is a judgment call on a few titles, but the pattern is clear. The group and idea pages have a median of 347 words, and the single character pages have a median of 147. The three categories are also mixed differently: 22 of the 25 Dwarves pages are single characters, but only 11 of the 25 Elves pages and 17 of the 25 Men pages are. So a lot of the difference between the categories comes from what kinds of pages happened to land in the sample.

The longest single character pages were Bofur (933 words), Tinfang Warble (883), Kíli (833), Thráin (778) and Ori (766), so four of the top five are Dwarves. Dwarf pages also had more sections (a median of 5, against 3 for Elves and Men). I cannot tell from this data why that is.

So my answer to the question is that I cannot say. The medians are close, the sample is small, and the categories are not made of the same kinds of pages.

## What I measured and what I did not

The number I care about is how much the community values or knows about each people of Middle-earth. The number I actually measured is how many words are in the paragraphs of a sample of pages in a category. Those are far apart. A long article could mean a character is important in the books, or it could mean one editor was very interested in that character. A short article could mean a minor character, or just that nobody has written more yet. The categories are also not equal. A category like Men has many pages for people who barely appear in the books, and the category pages also hold some pages that are not about one character, like lists or groups. The word count also leaves out text that sits in tables, lists and sidebars.

Someone would be wrong to conclude from this scrape that Tolkien cared more about one people than another, or that readers care more about them. At most, it shows how much text this wiki's editors have written on the pages in the sample.
