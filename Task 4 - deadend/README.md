# Dead-end article maintenance

**Script:** `deadend.py`

## Purpose
Maintains the `{{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵖⵓⵏⵏ ⵉⴳⵏⵙⴰⵏⵏ}}` template based on how many
distinct main-namespace pages an article links to.

## What it does
- Counts unique linked pages in namespace `0`.
- Adds the maintenance template when the page links to fewer than 3 distinct
  main-namespace pages.
- Removes the template when it links to 3 or more.
- Skips redirects and protected pages.
- Processes all pages in namespace `0` on `zgh.wikipedia`.

## Requirements
- Python 3
- Pywikibot
- A configured Pywikibot account with edit rights on `zgh.wikipedia`.
