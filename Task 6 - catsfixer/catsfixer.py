#!/usr/bin/env python3
import re
import pywikibot
from pywikibot import pagegenerators

# Match either the localized (zgh) or the English category namespace prefix
CAT_NS = r'(?:ⴰⵙⵎⵉⵍ|Category)'

CAT_LINK_RE       = re.compile(r'\[\[' + CAT_NS + r'\s*:\s*([^\]]+)\]\]', re.IGNORECASE)
CAT_LINK_STRIP_RE = re.compile(r'\[\[' + CAT_NS + r'\s*:\s*[^\]]+\]\]\s*', re.IGNORECASE)
TEMPLATE_RE       = re.compile(r'\{\{ⴰⵙⵎⵉⵍ\|([^}]+)\}\}')
TEMPLATE_STRIP_RE = re.compile(r'\{\{ⴰⵙⵎⵉⵍ\|[^}]+\}\}\s*')


def extract_category_name(raw):
    """Take the part before the pipe (sort key) and strip whitespace."""
    return raw.split('|', 1)[0].strip()


def check_category(site, name):
    """
    Return the canonical category name to keep, or None to drop it.

    - non-existent page          -> None
    - redirect to non-existent   -> None
    - redirect to existing page  -> target name
    - existing, not a redirect   -> name unchanged
    """
    try:
        cat_page = pywikibot.Category(site, f"Category:{name}")
        if not cat_page.exists():
            pywikibot.output(f"  - drop (missing)      : {name}")
            return None

        if cat_page.isRedirectPage():
            target = cat_page.getRedirectTarget()
            target_name = target.title().split(':', 1)[-1].strip()

            # Re-check that the redirect's target actually exists
            if not pywikibot.Category(site, f"Category:{target_name}").exists():
                pywikibot.output(
                    f"  - drop (redir → missing): {name} → {target_name}"
                )
                return None

            pywikibot.output(f"  → resolve redirect     : {name} → {target_name}")
            return target_name

        return name

    except Exception as e:
        # On any API error, be conservative: keep the category rather than
        # silently deleting it due to a transient failure.
        pywikibot.output(f"  ! Error checking {name}: {e} (keeping)")
        return name


def process_page(page, site):
    if page.isRedirectPage() or page.protection():
        return

    text = page.text
    categories = set()

    # 1) Categories already present in {{ⴰⵙⵎⵉⵍ|A|B|C}}
    for params in TEMPLATE_RE.findall(text):
        for cat in params.split('|'):
            name = extract_category_name(cat)
            if name:
                categories.add(name)

    # 2) Categories from [[ⴰⵙⵎⵉⵍ:X]] AND [[Category:X]]
    for raw in CAT_LINK_RE.findall(text):
        name = extract_category_name(raw)
        if name:
            categories.add(name)

    if not categories:
        return

    # 3) Validate each category: resolve redirects, drop redlinks
    kept = set()
    for name in categories:
        result = check_category(site, name)
        if result:
            kept.add(result)

    # 4) Strip every [[ⴰⵙⵎⵉⵍ:...]] / [[Category:...]] link and every {{ⴰⵙⵎⵉⵍ|...}} template
    new_text = CAT_LINK_STRIP_RE.sub('', text)
    new_text = TEMPLATE_STRIP_RE.sub('', new_text)
    new_text = new_text.rstrip()

    # 5) Append the consolidated template — only if any categories survived
    if kept:
        if new_text:
            new_text += '\n'
        new_text += "{{ⴰⵙⵎⵉⵍ|" + "|".join(sorted(kept)) + "}}"

    # 6) Save if anything actually changed
    if new_text != page.text:
        page.text = new_text
        page.save(
            summary="ⴰⵙⵏⴰⵎ ⵏ ⵉⵙⵎⵉⵍⵏ."
        )

def main():
    print("Starting category consolidation (resolving redirects, dropping redlinks)...")

    site = pywikibot.Site("zgh", "wikipedia")
    site.login()

    gen = pagegenerators.AllpagesPageGenerator(namespace=0, site=site, content=True)
    gen = pagegenerators.PreloadingGenerator(gen)

    for page in gen:
        pywikibot.output(f"\nProcessing: [[{page.title()}]]")
        try:
            if not page.categories():
                continue
            process_page(page, site)
        except Exception as e:
            pywikibot.output(f"Error processing {page.title()}: {e}")

    print("Processing complete!")


if __name__ == "__main__":
    main()