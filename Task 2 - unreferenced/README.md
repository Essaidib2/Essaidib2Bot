# Unreferenced-article maintenance

**Script:** `unreferenced.py`

## Purpose
Scans main-namespace pages on `zgh.wikipedia` and adds or removes the
`{{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⴰⵖⵓⵍⵏ}}` template according to the number of opening
`<ref>` tags found in the page wikitext.

## What it does
- Counts opening `<ref ...>` tags using a regular expression.
- Adds the maintenance template when the count is below 5.
- Removes the template when the count is 5 or greater.
- Skips portal pages whose titles begin with `ⴰⵡⵡⵓⵔ:`, redirects,
  protected pages, and pages in `ⵜⴰⵙⵏⴰ ⵏ ⵓⵙⵙⵉⵙⴼⵉⵡ`.
- Reports per-page errors and continues processing.

## Requirements
- Python 3
- Pywikibot
- A configured Pywikibot account with edit rights on `zgh.wikipedia`.
