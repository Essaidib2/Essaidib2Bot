# Category cleanup and consolidation

**Script:** `catsfixer.py`

## Purpose
Collects category assignments from category links and the `{{ⴰⵙⵎⵉⵍ|...}}`
template, validates them, resolves category redirects, removes missing
categories, and writes the surviving categories back as one template.

## What it does
- Reads both `[[ⴰⵙⵎⵉⵍ:Category]]` and `[[Category:Category]]` links.
- Reads category parameters from existing `{{ⴰⵙⵎⵉⵍ|A|B|...}}` templates.
- Removes sort keys when extracting category names.
- Drops categories that do not exist.
- Replaces redirects with their target category, provided the target exists.
- Keeps a category when an API/checking error occurs, rather than dropping it
  because of a transient failure.
- Removes the original category links/templates and appends one consolidated
  `{{ⴰⵙⵎⵉⵍ|...}}` template.
- Skips redirects and protected pages.

## Requirements
- Python 3
- Pywikibot
- A configured account with permission to edit `zgh.wikipedia`.
