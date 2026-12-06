# 1 Lombard Street — website redesign (test site)

Static redesign of the 1 Lombard Street website, by The Wonder Agency.
It is hosted on GitHub Pages for review only and set to `noindex`, so search engines ignore it. The live Wix site is untouched.

## Pages
- `index.html`: homepage, with the animated producers map
- `menus.html`: every menu on one page with sticky tabs (breakfast, à la carte, vegetarian, desserts, brunch, drinks)
- `whats-on.html`: events and offers
- `fridays.html`, `bottomless-brunch.html`, `christmas.html`, `burns-night.html`: individual experiences
- `private-dining.html`, `exclusive-hire.html`, `weddings.html`: events pages from the client's copy, with capacity tables and enquiry forms; forms open an email to the events team until the CRM or DesignMyNight link is added
- `our-story.html`: the history, Head Chef and the scrolling producers map journey
- `gift-cards.html`, `loyalty.html`
- `visit.html`: directions, hours, contact and careers
- `404.html`

## Shared files
- `assets/site.css`, `assets/site.js`, `assets/img/`: shared styles, script, logos and favicon
- `images/`: producers map artwork and animation sprites
- `images/photos/`: the venue's own photography, resized for the web (`-l` 2000px, `-m` 1000px)

## Older versions, kept for reference
- `v1.html`: the first design
- `producers-map.html`: the animated map on its own
- `producers-journey.html`: the scrolling map journey on its own

## Before launch
Most photos are now served from `images/photos/`. A few still load from the live Wix site: the hero video and its poster, the Christmas dining room, Head Chef James Holden, Goosebox, and the wedding and Fridays galleries. Download those into `images/` too.

## SEO and GEO
- Every page has its own title and description, a canonical URL, Open Graph and Twitter share tags, and local geo tags.
- Structured data (JSON-LD) on every page: Restaurant (address, coordinates, hours, phone, booking action, cuisine, founder, head chef), WebSite, WebPage and breadcrumbs. Page extras: the full Menu with sections, items and prices (menus); weekly Events (brunch, Fridays, Sunday lunch); the Christmas event; rooms and capacities (private dining); EventVenue (exclusive hire, weddings); People (our story).
- Visible FAQ sections, also marked up as FAQPage, on menus, Fridays, brunch, private dining, exclusive hire, weddings and visit, written as short factual answers that AI search tools can quote.
- `llms.txt`: a plain-text summary of the key facts and pages for AI assistants. `sitemap.xml` lists every page.

### At launch
1. Hosting contact changes the DNS: four A records (185.199.108.153, .109.153, .110.153, .111.153), optional AAAA records (2606:50c0:8000::153 to 8003::153), `www` CNAME to `thewondergroup.github.io`, plus GitHub's domain-verification TXT record. Email (MX) and other TXT records stay untouched.
2. Run `python3 scripts/launch.py`, commit and push. This opens the site to search engines, writes `robots.txt` with the sitemap, and adds the `CNAME` file.
3. In the repo's Settings → Pages, set the custom domain to `www.1lombardstreet.com` and tick "Enforce HTTPS" once the certificate is issued.
4. Submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools, and check the Google Business Profile links to the new pages.

### Old Wix addresses
GitHub Pages can't do server redirects, so old Wix paths are handled two ways:
- Pages that kept their name (`/fridays`, `/weddings`, `/bottomless-brunch`, `/whats-on`, `/gift-cards`, `/christmas`, `/private-dining`, `/loyalty`) resolve to the new `.html` page automatically.
- Likely old paths with new names (`/blog`, `/contact`, `/about-us`, `/events`, `/careers`, `/book` and so on) have small forwarding pages at the root, marked noindex with a canonical to the new page. `404.html` also forwards anything else it recognises, and sends any unknown `/post/...` link to the journal.
- Every page in the old Wix sitemap is covered (checked Nov 2026): `/1776`, `/lombard-club`, `/event-spaces`, `/events-private-hire` go to Private Dining; `/brasserie` to Exclusive Hire; `/downstairs` to Fridays; the old seasonal pages (Burns Night, St Patrick's, Mother's Day, whisky day) to What's On; the Lombard Hospitality pages (`/lombard-hospitality-2026`, `/lh-*`) to goosebox.co.uk. The Wix store pages (`/product-page/...`) were unused template placeholders and are left to 404.

### Brought across from Wix (Nov 2026)
- The 20 blog posts are in the journal at their old `/post/<slug>` addresses, with their images in `images/journal/`. They're marked `"source": "wix"` in `data/journal.json` and stay live alongside posts added through the Google Sheet.
- PDFs now in `files/`: tipping policy, wine list, breakfast, Saturday brunch and Christmas menus.
- Pages: `modern-slavery-policy.html` and `terms-conditions.html` (same addresses as before).
- Images that loaded from Wix are in `images/site/`.

### Still served by Wix's CDN
These use Wix's domain-independent addresses, so they keep working after the DNS move, but stop if the Wix account is deleted. Replace them with compressed copies before that:
- Events brochure PDF (11 MB) and festive packages PDF (5 MB): `static.wixstatic.com/ugd/...`
- Homepage hero video: `video.wixstatic.com/...`

## Search and AI search
- **Addresses** have no `.html` (`/menus`, `/fridays`, `/post/...`), the same as the old Wix site, so existing Google results and links carry straight over. The files are still `menus.html` etc.; GitHub Pages serves them at the clean address. Link to pages without `.html`.
- **Structured data** (JSON-LD in each page's `<head>`): the restaurant (hours, address, rooms and capacities, profiles), menus with prices and vegetarian/vegan flags, events, FAQs, breadcrumbs, and each journal post. If a price, time or capacity changes on the page, change it in the JSON-LD and in `llms.txt` too.
- **AI assistants**: `llms.txt` is a short fact sheet; `llms-full.txt` is the full text of every page and is rebuilt by `python3 scripts/llms_full.py` (the journal workflow runs it every hour). `scripts/launch.py` writes a `robots.txt` that names the AI crawlers as welcome.
- **IndexNow**: after launch, `.github/workflows/indexnow.yml` tells Bing (which also feeds ChatGPT search and Copilot) about every changed page. The key is the `e3d7…txt` file at the root; leave it in place.
- **Images**: photos are WebP in two sizes (`-m` 1000px, `-l` 2000px) with `srcset`, so phones get the small one. The `.jpg` copies stay for social sharing previews. New photo: save both sizes as `.jpg` and `.webp`.
- **Journal posts** link on to the relevant pages automatically ("Read next"), chosen from the post title. The rules are at the top of `scripts/journal.py`.

## Journal (blog)
Posts are written in Google Docs and listed in a Google Sheet. Every hour a GitHub Action (`.github/workflows/journal.yml`) reads the sheet, pulls each Doc and builds static pages at `/post/<slug>`, which is the same address pattern as the old Wix blog, so existing post links keep working. It also builds `journal.html`, and adds the posts to `sitemap.xml` and `llms.txt` with BlogPosting structured data.

**Setup (once):** create a Google Sheet with the columns in `scripts/journal-sheet-template.csv`, share it as "Anyone with the link can view", and paste its link into `sheet_csv` in `scripts/journal-config.json`.

**For writers:**
1. Write the post in a Google Doc. Use Heading 1/2 for subheadings, normal bold, italics, links, bullet lists and images. Share the Doc as "Anyone with the link can view".
2. Add a row to the sheet: Title, Date (YYYY-MM-DD), Author, a one-line Summary, a Hero image link (Google Drive or any image URL) and the Doc link. Category and Slug are optional.
3. Set Status to `Publish`. The post goes live within the hour, or straight away if someone presses "Run workflow" in the Actions tab. Change Status back to `Draft` to take a post down. Edits to the Doc or sheet are picked up on the next run.

## Sunday lunch (paused December 2026)

Sunday lunch has stopped for now, so it is off the site: the menu section, the What's On entry, the hours (Sunday shows as closed), the structured data, `llms.txt` and the sitemap. `sunday-lunch.html`, `sunday.html` and `sunday-roast.html` forward to What's On. To bring it back, restore the page, the menu section and `files/sunday-lunch-menu.pdf` from the commit before this change (`git log -- sunday-lunch.html`), then put Sunday back in the hours in `assets/site.js` and the footer.

## Burns Night

`burns-night.html` is a register-interest page until the client confirms the 2027 date, menu, price and booking link. When they do: add the date to the hero label and FAQ, add a menu and price block (the `offer-poster` section on `fridays.html` is the pattern), point the buttons at the SevenRooms link, and add an `Event` entry to the structured data.
