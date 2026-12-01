# Source & Style

This folder has two parts: an inspection of a digital collection website (below) and a web page about one digitized object (`index.html`).

## Part 1: Inspecting the cultural web

**Site I looked at:** Wikimedia Commons, https://commons.wikimedia.org

**Why I chose it:** Commons is a large open collection of images and other media. Many historical sports photographs are stored there, and it is where I found the photograph for `index.html`. I wanted to understand what kind of system holds that material.

**Repository:** Commons runs on MediaWiki, the same software as Wikipedia. The source code is developed by the Wikimedia Foundation on its own Gerrit server, with a mirror on GitHub at https://github.com/wikimedia/mediawiki.

### What I found when I inspected it

I opened the object page for the photograph in Chrome and read its page settings with a few JavaScript checks in the console, which Claude ran for me. You can repeat them yourself with "View page source" and the developer tools.

- **Document type and structure.** The page starts with `<!DOCTYPE html>` and is regular HTML with a `head` and a `body`.
- **Software.** The `generator` meta tag says `MediaWiki 1.48.0-wmf.6`, and the page's MediaWiki settings say the skin is `vector-2022` and the site name is "Wikimedia Commons". The "wmf" in the version tells me this is a development version that Wikimedia deploys on its own servers.
- **CSS and JavaScript.** There are no plain `style.css` or `main.js` files like the ones I wrote for this class. The styles and scripts are loaded through `load.php`, which is MediaWiki's ResourceLoader. It bundles many CSS and JavaScript modules into a small number of requests. That means I cannot just open one `.css` file and read the design.
- **Files I did not recognize.** `load.php` and `index.php` were not files I knew. They are PHP programs on the server, and the browser only sees the HTML, CSS and JavaScript that they send back.

### Who built it and how many people

Wikimedia Foundation staff and a large number of volunteer developers build MediaWiki and the extensions Commons uses, and a much bigger group of volunteers upload and describe the images. I can tell from the Gerrit and GitHub project pages and from the version string, which has weekly deployment numbers, that this is not a small team. It is a very large, ongoing project with many contributors over many years, not a one person site like my portfolio page. I did not count the contributors myself.

### What the inspection showed me about culture as data

The metadata I used for my page (title, creator, date, rights) is stored as page text and templates that volunteers wrote, and the "date" is a note that says "as per date stamp". The system gives the object a tidy record, but the information in it depends on whoever described the file.

## Part 2: Styling the cultural web

`index.html` presents one digitized object: **Red Grange circa 1923**, a photograph of the Illinois football player. The page has the required parts: the doctype, `html`, `head` and `body`, a heading, a `div`, paragraphs, links, lists, a `style` element and a `script` element. It has the title, the image, a description of what it represents, links to the original object page and the category in the original collection, and metadata (creator, date, format, rights, holding collection).

The image is loaded from Wikimedia's servers, so the page needs an internet connection to show it.

## Files

- `README.md`
- `index.html`
- `ai-chat-log.md`
