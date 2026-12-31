import pywikibot

def get_linked_pages_count(page):
    """Get the number of linked pages from a page."""
    # Count unique wiki links to other pages
    return len(set(link for link in page.linkedPages() if link.namespace() == 0))

def process_page(page):
    print(f"Processing {page.title()}")
    try:
        # Skip redirects and protected pages
        if page.isRedirectPage() or page.protection():
            return

        # Get the current page text
        current_text = page.text
        template = '{{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵖⵓⵏⵏ ⵉⴳⵏⵙⴰⵏⵏ}}'
        
        # Count linked pages
        linked_count = get_linked_pages_count(page)
        
        # Check if template exists
        has_template = template in current_text
        
        # Case 1: Fewer than 3 linked pages
        if linked_count < 3:
            if not has_template:
                # Add template at the top
                new_text = template + '\n' + current_text
                page.text = new_text
                page.save(summary='ⵔⵏⵉⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵖⵓⵏⵏ ⵉⴳⵏⵙⴰⵏⵏ]]}}.')
                print(f"Added template to {page.title()} (linked pages: {linked_count})")
        
        # Case 2: 3 or more linked pages
        elif linked_count >= 3 and has_template:
            # Remove template
            new_text = current_text.replace(template, '').strip()
            page.text = new_text
            page.save(summary='ⴽⴽⵉⵙⵖ  {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵖⵓⵏⵏ ⵉⴳⵏⵙⴰⵏⵏ]]}}')
            print(f"Removed template from {page.title()} (linked pages: {linked_count})")

    except Exception as e:
        print(f"Error processing {page.title()}: {str(e)}")

def main():
    # Connect to the wiki (assumes you have a user-config.py set up)
    site = pywikibot.Site('zgh', 'wikipedia')
    # Process all pages in main namespace (0)
    all_pages = site.allpages(namespace=0)
    
    # Counter for processed pages
    processed = 0
    
    for page in all_pages:
        process_page(page)
        processed += 1
    print(f"Finished processing {processed} pages")

if __name__ == '__main__':
    main()