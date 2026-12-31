#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
from datetime import datetime, timedelta, timezone
import pywikibot

_bot_cache = {}

def is_bot_user(site, username):
    """Checks if a user is a bot using name patterns and API groups."""
    if any(indicator in username.lower() for indicator in ["bot", "robot"]):
        return True
    if username in _bot_cache:
        return _bot_cache[username]
    try:
        user = pywikibot.User(site, username)
        is_bot = "bot" in user.groups()
        _bot_cache[username] = is_bot
        time.sleep(0.05) 
        return is_bot
    except Exception:
        return False

def get_wiki_wide_top_contributors(site, days=30, limit=10):
    """Retrieves top contributors across the entire wiki using RecentChanges."""
    # FIX: Use timezone-aware UTC to resolve DeprecationWarning
    end_date = datetime.now(timezone.utc)
    start_date = end_date - timedelta(days=days)

    # FIX: Corrected the string formatting error that caused 'zgh' is not defined
    print(f"Analyzing all wiki activity for: {site.sitename}")
    print(f"Range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")

    user_edits = {}
    
    # site.recentchanges() fetches global wiki activity
    rc_gen = site.recentchanges(
        start=end_date,
        end=start_date,
        reverse=False, 
        bot=False,     
        anon=False     
    )

    count = 0
    for item in rc_gen:
        username = item['user']
        if not is_bot_user(site, username):
            user_edits[username] = user_edits.get(username, 0) + 1
        
        count += 1
        if count % 100 == 0:
            print(f"Processed {count} recent edits...", end='\r')

    print(f"\nFinished processing {count} total recent changes.")
    
    top = sorted(user_edits.items(), key=lambda x: x[1], reverse=True)[:limit]
    return top

def update_contributors_table(site, page_title, top_contributors):
    """Saves the result as a wikitable on the target page."""
    page = pywikibot.Page(site, page_title)
    
    header = (
        '{| class="wikitable"\n'
        '|+ 10 ⵉⵏⵙⵙⵎⵔⵙⵏ ⵉⵎⵣⵡⵓⵔⴰ ⴳ ⵡⴰⵢⵢⵓⵔ ⵉⵣⵔⵉⵏ\n'
        '|-\n'
        '! # !! ⴰⵏⵙⵙⵎⵔⵙ !! ⵉⵙⵏⴼⵍⵏ\n'
    )
    
    rows = ""
    if top_contributors:
        for rank, (user, count) in enumerate(top_contributors, 1):
            rows += f"|-\n| {rank} || [[User:{user}|{user}]] || {count}\n"
    else:
        rows = "|-\n| 1 || ⴰⵡⴷ ⵢⴰⵏ || 0\n"

    footer = (
        "|}\n<br>ⴰⵙⴷⵖⵉ ⴰⵎⴳⴳⴰⵔⵓ: "
        "{{SUBST:CURRENTDAY}} {{SUBST:CURRENTMONTHNAME}} {{SUBST:CURRENTYEAR}}\n"
    )

    new_text = header + rows + footer
    
    if page.text != new_text:
        page.text = new_text
        page.save(summary="ⴰⵙⴷⵖⵉ ⵏ ⵓⵏⵎⴰⵍⴰ ⵏ ⵉⵏⵙⵙⵎⵔⵙⵏ ⵉⵎⵣⵡⵓⵔⴰ")
        return True
    return False

def main():
    try:
        # Establish connection to zgh wikipedia[cite: 1]
        site = pywikibot.Site('zgh', 'wikipedia')
        site.login()
        
        display_page = "ⴰⵍⴱⵓⴹ:ⴰⵏⵎⴰⵍⴰ ⵏ ⵉⵏⵙⵙⵎⵔⵙⵏ"
        
        top_users = get_wiki_wide_top_contributors(site)
        
        print("\nTop Wiki Contributors:")
        for rank, (u, e) in enumerate(top_users, 1):
            print(f"{rank}. {u} - {e} edits")

        if update_contributors_table(site, display_page, top_users):
            print("\n✅ Table updated successfully!")
        else:
            print("\nℹ️ No updates needed.")
            
    except Exception as e:
        print(f"Error in main loop: {e}")

if __name__ == "__main__":
    main()