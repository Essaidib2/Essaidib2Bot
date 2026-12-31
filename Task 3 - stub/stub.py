import pywikibot
import re

def count_tifinagh_words(text):
    tifinagh_pattern = r'[\u2D30-\u2D7F]+'
    words = re.findall(r'\b\w+\b', text)
    tifinagh_words = [word for word in words if re.search(tifinagh_pattern, word)]
    return len(tifinagh_words)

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
        template = '{{ⴰⵎⵏⵏⵉ ⴰⵎⵓⴷ}}'
        tifinagh_word_count = count_tifinagh_words(current_text)
        has_template = template in current_text

        if tifinagh_word_count < 250:
            if not has_template:
                new_text = template + '\n' + current_text
                page.text = new_text
                page.save(summary='ⵔⵏⵉⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⴰⵎⵓⴷ]]}}')
                print(f"Added template to {page.title()}")
        elif tifinagh_word_count >= 250 and has_template:
            new_text = current_text.replace(template, '').strip()
            page.text = new_text
            page.save(summary='ⴽⴽⵉⵙⵖ {{[[ⴰⵍⴱⵓⴹ:ⴰⵎⵏⵏⵉ ⴰⵎⵓⴷ]]}}')
            print(f"Removed template from {page.title()}")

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