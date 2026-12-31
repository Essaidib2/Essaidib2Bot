import pywikibot

def get_backlink_count(page):
    """Get the number of backlinks to a page."""
    return len(list(page.backlinks()))

def process_page(page):
    print(f"Processing {page.title()}")
    try:
        # Skip pages prefixed with ⴰⵡⵡⵓⵔ:
        if page.title().startswith('ⴰⵡⵡⵓⵔ:'):
            print(f"Skipped {page.title()} (portal page)")
            return

        # Skip redirects and protected pages
        if page.isRedirectPage() or page.protection():
            return

        current_text = page.text
        template = '{{ⴰⵎⵏⵏⵉ ⴰⴳⵓⵊⵉⵍ}}'
        backlink_count = get_backlink_count(page)
        has_template = template in current_text

        if backlink_count < 3:
            if not has_template:
                new_text = template + '\n' + current_text
                page.text = new_text
                page.save(summary='ⵔⵏⵉⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⴰⴳⵓⵊⵉⵍ]]}}')
                print(f"Added template to {page.title()} (backlinks: {backlink_count})")
        elif backlink_count >= 3 and has_template:
            new_text = current_text.replace(template, '').strip()
            page.text = new_text
            page.save(summary='ⴽⴽⵉⵙⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⴰⴳⵓⵊⵉⵍ]]}}')
            print(f"Removed template from {page.title()} (backlinks: {backlink_count})")

    except Exception as e:
        print(f"Error processing {page.title()}: {str(e)}")

def main():
    site = pywikibot.Site('zgh', 'wikipedia')
    all_pages = site.allpages(namespace=0)
    processed = 0
    for page in all_pages:
        process_page(page)
        processed += 1
    print(f"Finished processing {processed} pages")

if __name__ == '__main__':
    main()