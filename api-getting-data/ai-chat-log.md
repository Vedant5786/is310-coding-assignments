# AI Chat Log: GETting Culture Across APIs

AI tool: Claude (Anthropic).

## Prompt 1 (my request)

I asked Claude to catch me up on all of the IS 310 coding assignments, said to write the files, and told it my NetID.

## Claude's response

Claude read the homework and listed what it needed: query a MediaWiki Action API and print the response, query a second API and print it, connect the two by looking up an item from one in the other, save only item data with the API name in the filename, check the status code, not crash on a bad lookup, and write a README paragraph comparing the two APIs.

Decisions:
- API 1: the MediaWiki Action API on Tolkien Gateway, which does not need a key.
- API 2: Open Library, which does not need a key either.
- Connection: books listed in `Category:Books by J.R.R. Tolkien` on the wiki are looked up by title in Open Library, with a `match` column to record agreements, different titles, no results and failures.
- The NetID is read from an environment variable.

## Checking the APIs

Claude used my Chrome browser to confirm that the wiki API works at `/w/api.php`, that the category `Books by J.R.R. Tolkien` exists and has 88 pages, and that page info returns `length` and `touched`. It also checked that Open Library accepts `title`, `author` and `fields` parameters in a search.

## Testing

Claude tested the script with fake responses for one matching title, one different title, one empty result and the category list. The statuses came out as `title match`, `different title, check by hand` and `no result`. The real run has to be done on my computer because Claude's workspace cannot reach those sites.

## After I ran the script

I ran `getting_culture.py` on my computer. It printed both API responses and saved 30 rows. The match results were 23 title matches, 5 different titles and 2 with no result. I attached the CSV and asked Claude to check it.

Claude read through each row instead of trusting the `match` column. It found that one "match" (Beowulf) had no publish year and zero editions, that a bundled title matched only one part of the bundle, that three wiki pages for Leaf by Niggle all pointed at one Open Library work, and that two "different title" rows were really the same book. These are written up in the "What I found" section of the README. It also pointed out that my title check is too strict, and that is a limit of the script that I describe and did not fix.

## What I checked

I read the script so I can explain it, ran it on my own computer to make the CSV, and looked through the `match` column to see which lookups failed.
