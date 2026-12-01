# AI Chat Log: Source & Style

AI tool: Claude (Anthropic).

## Prompt 1 (my request)

I asked Claude to catch me up on the IS 310 coding assignments, using my group's college sports topic, and said it should write the files so I could commit them.

## Claude's response

Claude read the Source & Style homework and listed the requirements for the README (a website inspection with technologies, who built it and links) and `index.html` (doctype, heading, div, paragraph, link, list, style or script, plus metadata for one digitized object).

It tried the Library of Congress for a photograph of Red Grange, but the site showed a bot check page, and Claude did not try to get around it. It switched to Wikimedia Commons instead, where it used the Commons API to get the record for "Red Grange circa 1923" (creator Underwood & Underwood, date stamp November 30, 1923, public domain, 482 by 683 pixels).

## Inspection

Claude opened the Commons file page in my Chrome browser and ran JavaScript to read the page: the doctype is html, the generator tag is MediaWiki 1.48.0-wmf.6, the skin is vector-2022, and the CSS and JavaScript come from `load.php`. These facts are in the README.

## Testing

Claude did not have a way to download the image from the shell, so the page links to the image on Wikimedia's servers.

## What I checked

I opened `index.html` in my browser to see that the image and metadata display, and I read the README so I can explain how the site is built.
