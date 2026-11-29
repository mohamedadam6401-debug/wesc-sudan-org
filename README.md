# wesc-sudan.org

Website of the Water & Environment Scientific Club (النادي العلمي للمياه والبيئة),
Khartoum North, Sudan.

## What is here

The repository root **is** the website. Plesk pulls this repo straight into
`httpdocs`, so every file at the top level is served publicly.

    index.html, about.html, focus.html, work.html,
    partners.html, governance.html, contact.html
    work/            one page per activity
    assets/css       stylesheet
    assets/js        language toggle, mobile nav, filters
    assets/brand     logo, emblem, favicons
    assets/img       photographs
    build/           the generator (not served — see build/.htaccess)

## Changing the site

Do not hand-edit the HTML. Every page is generated from the content model in
`build/build.py` — the `ACTIVITIES` list and the page functions below it.

    python3 build/build.py

That rewrites all pages from one source, so an activity added once appears on
its own page, in the archive, in its focus area and on the home page.

`DRAFT_NOTES` at the top of the file controls the visible "‹ to be added ›"
placeholders: `True` while drafting, `False` for anything public.

## Deployment

Plesk → Websites & Domains → Git. Pulling this repo updates the live site.
