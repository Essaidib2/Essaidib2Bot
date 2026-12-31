import pywikibot
import re

def count_references(text):
    """Count the number of opening <ref> tags, excluding self-closing <ref/> tags."""
    ref_pattern = r'<\s*ref(?:\s+[^>]*)?\s*>(?!/)'
    return len(re.findall(ref_pattern, text))

def is_in_explanation_category(page):
    """Check if the page is in Category:Explanation."""
    categories = [cat.title(with_ns=False) for cat in page.categories()]
    return 'ⵜⴰⵙⵏⴰ ⵏ ⵓⵙⵙⵉⵙⴼⵉⵡ' in categories

def process_page(page):
    print(f"Processing {page.title()}")
    try:
        # Skip pages prefixed with ⴰⵡⵡⵓⵔ:
        if page.title().startswith('ⴰⵡⵡⵓⵔ:'):
            print(f"Skipped {page.title()} (portal page)")
            return

        # Skip redirects, protected pages, and pages in Category:Explanation
        if page.isRedirectPage() or page.protection() or is_in_explanation_category(page):
            if is_in_explanation_category(page):
                print(f"Skipped {page.title()} (in Category:ⵜⴰⵙⵏⴰ ⵏ ⵓⵙⵙⵉⵙⴼⵉⵡ)")
            return

        current_text = page.text
        template = '{{ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⴰⵖⵓⵍⵏ}}'
        ref_count = count_references(current_text)
        has_template = template in current_text

        if ref_count < 5:
            if not has_template:
                new_text = template + '\n' + current_text
                page.text = new_text
                page.save(summary='ⵔⵏⵉⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⴰⵖⵓⵍⵏ]]}}')
                print(f"Added template to {page.title()} (references: {ref_count})")
        elif ref_count >= 3 and has_template:
            new_text = current_text.replace(template, '').strip()
            page.text = new_text
            page.save(summary='ⴽⴽⵉⵙⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⵡⴰⵔ ⵉⵙⴰⵖⵓⵍⵏ]]}}')
            print(f"Removed template from {page.title()} (references: {ref_count})")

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