# Moxie website embed generators

Python scripts that generate the Lofty Custom Code embeds in `website/embeds/`.

## Setup (fresh workspace)
```bash
git clone https://github.com/rlucido15/moxie-email-assets /home/claude/moxie-email-assets
mkdir -p /home/claude/build/out /home/claude/work
cp /home/claude/moxie-email-assets/build/*.py /home/claude/build/
cp /home/claude/moxie-email-assets/build/work/* /home/claude/work/
npm i --prefix /tmp/jsmin terser        # optimize.py minifies JS with terser
```
Scripts use absolute paths (`/home/claude/build/out`, `/home/claude/work`), so keep this layout.

## Build
`cd /home/claude/build && python3 <page>.py`, output goes to `out/`. Pages: buy, refi, products, faqs, footer,
home, about, calc (hub + 3 calculator pages), cs (client success), ad (Area Director; reads the canvas design `AreaDirector.dc.html`, snapshot in `work/`).

## Client success stories
Data: `work/stories.py` (`STORIES` list + `FEATURED`). Add a tuple per new story:
`(slug, title, who, where, one-line summary, [tags], outcome chip)`. Tags: first, refi, va, special, invest, move, hawaii, credit.
Rebuild with `python3 cs.py`, then copy `out/moxie-client-success-embed.html` to `website/embeds/` and commit.
After building, copy changed `work/*` files back into `build/work/` here and commit so the next run starts current.

## Shared engine (restored Dec 6, 2026)
`common.py` is the shared page engine (CSS, ENGINE with MX.track/MX.region/MX.fullBleed, ORG, wrap, webpage, faq_schema, stack_tables).
On Nov 18 it was overwritten by the Spanish strings file; it was restored from commit b7a1453 plus the GA4 `send_to` fix, and the
Spanish strings now live only in `es/common.py`. Rebuilding /loanoptions from it reproduced the committed embed byte for byte.

## Physician loans in Hawaii (/physician-loans-hawaii)
`python3 physician.py` writes `out/moxie-physician-hawaii-embed.html`. Spanish: edit `es/mx-physician.py`, then
`python3 es_page.py mx-physician moxie-physician-hawaii-embed.html` writes `es/mx-physician.json` (copy to `website/es/`, push, put the
commit in `es/_cdn.txt`, rebuild). Visible `[CONFIRM: …]` notes are switched off with `SHOW_CONFIRM = False` in physician.py.
`python3 check.py <embed> <root id> --shots` renders the page in a Lofty-like shell at 390 and 1280 px, EN and ES, and reports
sideways scroll, clipped text, orphan words and untranslated text.

Note: /loanoptions and the Non-QM pages were also edited outside this repo. products.py was brought back in line with the live page
on Dec 6, 2026 (Non-Warrantable Condo card, "Learn more" links). Compare with the live page before rebuilding other embeds.

## Physician loans, national (/physician-loans)
`python3 physician_us.py` writes `out/moxie-physician-loans-embed.html`. Shared styles and icons live in `phys_shared.py`.
The "Check your area" card picks the visitor's state from MX.region's geo lookup (or `?state=XX`) and shows the county's
conforming limit from `cll2027.json` (high-cost counties only; built from the 2027 tab of "Database: Conforming Loan Limits
By County"). Rebuild that file each December. Phones switch to 808.818.5618 when the state is Hawaii. Spanish: `es/mx-physician-us.py`.

## State HELOC pages (/<state>-heloc)
`heloc_state.py` (template, first states, limits) + `heloc_states_data.py` (other states, exec'd). Limits come from the Aven At-A-Glance dated 08/04/2026:
offered everywhere except NY, NV, MA, HI, MO; $400K cap in ID, NM, OK, SD, WY, AR, LA; Texas has its own rules. `ZHVI` holds typical home values (Nov 2026).
/hawaii-heloc is drafted in the same file but not published. Lofty metadata: `lofty_heloc_pages.json`.
Publishing note: publishing from an editor session that was already open resets SEO fields saved through the SEO API, so publish all pages first, then save SEO
(`sitemapSetting: true` in /api-cms/seo/page-tab/save turns the sitemap switch on). /heloc carries `moxie-heloc-states-section.html` just above "REQUEST A TIME".
