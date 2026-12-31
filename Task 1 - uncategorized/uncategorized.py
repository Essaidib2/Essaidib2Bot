import pywikibot
import re

def has_category_markers(page_text):
    """
    Checks if the page's raw text contains category or 'asmil' template markers,
    allowing for extra whitespace using regex.
    """
    # This regex looks for:
    # 1. [[ followed by optional spaces, then "Category" or "ⴰⵙⵎⵉⵍ", optional spaces, and a colon.
    #    - \[\[       -> Literal [[
    #    - \s*        -> Zero or more whitespace characters
    #    - (?:...)    -> A non-capturing group for alternatives
    #    - :          -> A literal colon
    # 2. OR (|)
    # 3. {{ followed by optional spaces, then "ⴰⵙⵎⵉⵍ", optional spaces, and a pipe.
    #    - \{\{       -> Literal {{
    #    - \|         -> Literal | (pipe)
    # The 're.IGNORECASE' flag makes it case-insensitive for "Category".
    marker_regex = r'\[\[\s*(?:Category|ⴰⵙⵎⵉⵍ)\s*:|{{\s*ⴰⵙⵎⵉⵍ\s*\|'
    
    if re.search(marker_regex, page_text, re.IGNORECASE):
        return True
    return False

def process_page(page):
    """
    Adds or removes the 'uncategorized' template based on the presence of
    category markers, using robust regex for detection.
    """
    print(f"Processing {page.title()}...")
    try:
        # Skip redirects and protected pages to avoid errors
        if page.isRedirectPage():
            print(f"-> Skipping redirect page.")
            return
        if page.protection():
            print(f"-> Skipping protected page.")
            return

        # Get the current page text
        current_text = page.text
        
        # Define the template name once for consistency
        template_name = 'ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵎⵉⵍⵏ'
        template_to_add = f'{{{{{template_name}}}}}'
        
        # *** ENHANCED REGEX FOR TEMPLATE DETECTION ***
        # This regex will find the template even with extra spaces, like:
        # {{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵎⵉⵍⵏ}}
        # {{ ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵎⵉⵍⵏ }}
        # {{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⵎⵉⵍⵏ}}  \n
        template_regex = re.compile(r'\{\{\s*' + re.escape(template_name) + r'\s*\}\}\s*', re.IGNORECASE)
        
        # Check for category markers and the maintenance template
        page_has_markers = has_category_markers(current_text)
        has_template = template_regex.search(current_text)

        # Case 1: Page is missing markers and doesn't have the template yet.
        # ACTION: Add the template.
        if not page_has_markers and not has_template:
            new_text = f"{template_to_add}\n{current_text}"
            page.text = new_text
            summary = f'ⵔⵏⵉⵖ ⴰⵍⴱⵓⴹ {{{{[[ⴰⵍⴱⵓⴹ:{template_name}|{template_name}]]}}}}'
            page.save(summary=summary)
            print(f"-> Added template to {page.title()} (missing category markers).")

        # Case 2: Page has markers but also has the template.
        # ACTION: Remove the template.
        elif page_has_markers and has_template:
            # Remove the template using the robust regex
            new_text = template_regex.sub('', current_text).strip()
            page.text = new_text
            summary = f'ⴽⴽⵉⵙⵖ ⴰⵍⴱⵓⴹ {{{{[[ⴰⵍⴱⵓⴹ:{template_name}|{template_name}]]}}}}'
            page.save(summary=summary)
            print(f"-> Removed template from {page.title()} (page now has category markers).")
        
        # If the state is correct, do nothing.
        else:
            print(f"-> No action needed for {page.title()}.")

    except pywikibot.exceptions.NoPageError:
        print(f"Error: Page {page.title()} does not exist.")
    except Exception as e:
        print(f"An unexpected error occurred while processing {page.title()}: {e}")

def main():
    # Connect to the wiki (assumes you have a user-config.py set up)
    site = pywikibot.Site('zgh', 'wikipedia')
    # Process all pages in the main namespace (namespace 0)
    all_pages_generator = site.allpages(namespace=0)
    
    # Counter for processed pages
    count = 0
    
    for page in all_pages_generator:
        process_page(page)
        count += 1
    
    print(f"\nFinished processing. Looked at {count} pages.")

if __name__ == '__main__':
    main()