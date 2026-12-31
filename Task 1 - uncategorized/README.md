# Uncategorized-page maintenance

**Script:** `uncategorized.py`

## Purpose
Scans all pages in the main namespace of `zgh.wikipedia` and maintains the
`{{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵎⵉⵍⵏ}}` maintenance template.

## What it does
- Detects category markers in either `[[Category:...]]`, `[[ⴰⵙⵎⵉⵍ:...]]`,
  or the `{{ⴰⵙⵎⵉⵍ|...}}` template.
- Adds the maintenance template at the top when no category marker is found.
- Removes the maintenance template when a category marker is present.
- Skips redirect and protected pages.
- Recognizes whitespace around category markers and the maintenance template.

## Requirements
- Python 3
- Pywikibot
- A configured Pywikibot account with edit rights on `zgh.wikipedia`.
