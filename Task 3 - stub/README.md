# Stub-article maintenance

**Script:** `stub.py`

## Purpose
Maintains the `{{ⴰⵎⵏⵏⵉ ⴰⵎⵓⴷ}}` stub template on pages in the main namespace
of `zgh.wikipedia`, based on the number of words containing Tifinagh characters.

## What it does
- Searches page text for words containing characters in the Tifinagh Unicode
  range `U+2D30–U+2D7F`.
- Adds the stub template when the calculated count is below 250.
- Removes the template when the count is 250 or more.
- Skips portal pages beginning with `ⴰⵡⵡⵓⵔ:`, redirects, and protected pages.
- Prints progress and catches errors per page.

## Requirements
- Python 3
- Pywikibot
- A configured Pywikibot account with edit rights on `zgh.wikipedia`.
