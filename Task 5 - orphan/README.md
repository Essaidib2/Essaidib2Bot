# Orphan-article maintenance

**Script:** `orphan.py`

## Purpose
Maintains the `{{ⴰⵎⵏⵏⵉ ⴰⴳⵓⵊⵉⵍ}}` template according to the number of
backlinks received by each main-namespace page on `zgh.wikipedia`.

## What it does
- Counts backlinks using `page.backlinks()`.
- Adds the orphan template when fewer than 3 backlinks are found.
- Removes the template when 3 or more backlinks are found.
- Skips portal pages whose titles begin with `ⴰⵡⵡⵓⵔ:`, redirects, and
  protected pages.
- Prints processing status and catches errors per page.

## Requirements
- Python 3
- Pywikibot
- A configured Pywikibot account with edit rights on `zgh.wikipedia`.
