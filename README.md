# On The Lake RV and Cabin Resort: website

A plain static website. No database, no build step, no plugins. Upload everything in this folder to any web host (shared hosting, Netlify, Cloudflare Pages, GitHub Pages, Campspot site hosting, etc.) and `index.html` is the home page.

## Pages
| File | Menu item |
|---|---|
| index.html | Home (drone video, booking bar, highlights) |
| amenities.html | Amenities (restaurant, propane, marina, pool, beach, more) |
| restaurant.html | Amenities ▸ Pacific Yard House restaurant |
| ways-to-stay.html | Ways to Stay (rates, cabins, RV, glamping, tent, long term, policies) |
| gallery.html | Gallery (click a photo to enlarge) |
| things-to-do.html | Things to Do (filterable, all under 1 hour) |
| resort-map.html | Resort Map and Directions |
| 404.html | "Page not found" page (most hosts pick it up automatically) |

Shared look: `css/site.css`. Shared behavior and site settings: `js/site.js`. Photos and video: `assets/`.

## Before launch: fill these in
1. **Campspot booking link.** Open `js/site.js` and paste the park's Campspot URL into `campspotUrl`. Until then the "Stay with us" button shows "call the office". Confirm with Campspot how they want dates and guests passed in the link; the script currently adds `?checkin=YYYY-MM-DD&checkout=...&adults=..&children=..`.
2. **Branch Out Glamping link.** Done: set to the resort's Branch Out booking page (`branchOutUrl` in `js/site.js`, taken from the old website).
3. **Newsletter.** Paste the sign-up form action (Brevo or other) into `newsletterAction` in `js/site.js`.
4. **Social links.** Facebook, Instagram and Tripadvisor are set. YouTube is hidden until its address is added: replace href="#" on data-social="youtube" in every page footer.
5. **Policies.** policies.html has the printed guidelines sheet plus the full terms and conditions from the old website (text kept in site_terms.py). A few points disagree between the two (vehicles per site, visitor fee per day, pool access for day-pass holders, smoking, kids curfew 9 PM vs 9:30 PM); the owner should pick one wording for each.
6. **Special offer banner.** On index.html, find `SPECIAL OFFER`, remove the word `hidden`, and type the offer.
7. **Resort site map.** Done: the printed resort map is on the Resort Map page (click it for the full-size version).
8. **Restaurant.** Hours are confirmed (Mon-Thu 11 AM-9 PM, Fri-Sat 11 AM-10 PM, Sun 11 AM-8 PM). Still confirm with Pacific Yard House that we may use their name and menu items.
9. **Photos still wanted:** laundry, general store, fish cleaning station, propane, and a larger beach photo (the kayak and playground photos are small but usable).

## Editing
Each page is a normal HTML file you can edit in any text editor. Rates appear on index.html and ways-to-stay.html. If you regenerate pages from `site-build.py` (kept next to this folder in the project files), edits made directly to the HTML will be overwritten.

## Repository layout
- `site/` is the website itself. Point the host (for example Cloudflare Pages) at this folder, with no build command.
- `site-build.py` and `site_terms.py` regenerate the HTML pages with the shared header and footer. Run `python3 site-build.py` from this folder; it writes into `site/`.
