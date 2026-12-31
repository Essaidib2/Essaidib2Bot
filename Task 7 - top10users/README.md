# Top 10 contributors

**Script:** `top10users.py`

## Purpose
Finds the most active non-anonymous, non-bot contributors on `zgh.wikipedia`
during the preceding 30 days and publishes the results as a wikitable.

## What it does
- Reads recent changes over the last 30 days.
- Excludes anonymous edits and edits marked as bot edits in the recent-changes
  query.
- Attempts to exclude bot accounts using username patterns (`bot` or `robot`)
  and the account's `bot` user group.
- Counts edits per user and selects the 10 highest counts.
- Updates `ⴰⵍⴱⵓⴹ:ⴰⵏⵎⴰⵍⴰ ⵏ ⵉⵏⵙⵙⵎⵔⵙⵏ` with a wikitable.

## Requirements
- Python 3
- Pywikibot
- A configured account with permission to edit the destination page.

## Configuration
The functions accept `days` and `limit` arguments; their defaults are 30 days
and 10 users. The destination page title is set in `main()`.
