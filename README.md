# A2Q Services — redesign proposal

[![A2Q social preview: a section drawing of a Queens house draws itself, every room is tagged A to Y, a scan lights each room, Q for Queens lands last and the mobile tab bar rises in](og/og-preview.gif)](og/og-video.mp4)

<sub>Social preview video, 1200×630 at 60 fps. Click for the full-quality mp4.</sub>

A single-file concept homepage for **a2qservices.com**, the website of A2Q Services, a licensed and insured general contractor doing construction and remodeling in Queens, NY ((347) 292-9452, info@a2qservices.com).

## Concept

**Every room, from attic to Queens.** The live site lists fourteen kinds of work, Attic to Yard & Deck, and the name is already an alphabet range: A to Q. So the site is built around one architect's section drawing of a typical Queens house, with every room A2Q works on tagged by its letter. Sorted A to Y, the list has a gap at Q, and that's where Queens goes: the borough is the last "room."

- **Hero:** a drafting sheet with a title block (Contractor A2Q Services · Drawing Section A–Q · Location Queens, NY). On load the house draws itself line by line, the room tags pop in alphabetically, and Q lands last on the roof peak.
- **Remodels:** the site's three featured services (kitchen remodeling, bathroom renovations, whole-house makeover) as tabs, in A2Q's own words, each with the matching room cropped out of the drawing.
- **Every room, A to Q (set piece, near the end):** fifteen letter keys and the full drawing. Pick a room and it lights up in the house, with a readout and a link that preselects that room in the quote form. When the section scrolls into view it scans A → Y once and settles on Q.
- **Work order:** the quote form is styled as a job ticket dated today (New York time).

**Carried over from the live site:** the orange `#F25B3A` (the site's only brand color, from the Divi CTA and buttons), the dark brown `#210B00` of the hero gradient (here `#1E1410`), Open Sans 800 uppercase headlines (the site's own font and setting), and the copy itself: "Top-notch construction and remodeling", "Licensed and insured", "Serving Queens", "Ask any question or start a free quote", "Get in touch below."

**Type:** Open Sans 400–800 (display and body, carried from the live site), Zilla Slab 600 italic (accent words: a sturdy, low-contrast slab with a construction-lumber feel, legible at small italic sizes and on dark), IBM Plex Mono 400/500 (title block, labels, dimensions).

## Audit summary (live site, December 2026)

1. **The homepage is an unfinished Divi template, live.** The "projects" carousel is four slides of *Mauris blandit aliquet elit…* Lorem Ipsum with "See the Project" buttons. Visitors and Google both see placeholder text as A2Q's testimonials. → Removed; replaced with the room index and FAQ built only from real facts.
2. **Every call to action goes nowhere.** "Get in touch" and all three "Learn More" buttons link to `#`; the "Or Call: (347) 292-9452" button has no link at all, so it can't be tapped to call. → Every CTA scrolls to the quote form or dials `tel:+13472929452`.
3. **No meta description, no Open Graph, no structured data.** A shared link shows a bare title with no image; search results show whatever text Google pulls. → Full meta, OG video/image, Twitter card, and a `GeneralContractor` + `FAQPage` JSON-LD graph.
4. **15 `<h1>` tags.** The hero H1 plus each of the 14 service names ("Bathroom", "Kitchen", "Attic"…) is marked up as an H1. → One H1, a clean H2 → H3 → H4 outline.
5. **The header is hidden and there is no logo.** `#main-header` is `display:none`; the only logo reference is Divi's default `logo.png`. The menu that does render reads "Home / Front page." → Sticky header with an A2Q mark, real anchors and a working mobile menu.
6. **Typo in the first headline visitors read:** "Need a Licesnsed General Contractor?" → Fixed.
7. **Zoom is disabled** (`maximum-scale=1.0, user-scalable=0`), an accessibility failure for anyone who needs to enlarge text on a phone. → Standard viewport.
8. **All imagery is stock.** The hero is an Unsplash tool-bench photo; the media library is mostly Divi layout-pack leftovers (files named `attorney-*`, `handyman-*`, `construction-*`, `divi-logo.png`), and one upload (`1.jpeg`) is broken. There are no photos of A2Q's own work. → No stock used; the drawing carries the page until real job photos exist (see below).
9. **No owner name, address, license number or years in business anywhere.** "Licensed and insured" is stated but never backed up. → Kept the claim as stated; the license number should be added to the header strip once confirmed.
10. **Footer says "Designed by Elegant Themes | Powered by WordPress"** and nothing about the business. → A real footer with contact, services and a computed copyright year.
11. **Contact form posts back to the homepage** with three fields and a success message cut off mid-word in the settings ("Thank you for con"). → A short work-order form (name, phone, email, room, kind of job, message) with a demo handler.
12. **Hygiene:** the site runs WordPress 7.1.5 with the theme's default search form and attachment pages left public (each uploaded image has its own indexable page). → Worth a cleanup at launch; details on a call.

## What's in the redesign

- Utility strip (labeled `aside`) with license line, email and tap-to-call; sticky header (A2Q mark, Remodels / Every room / FAQ / Contact, phone, Free quote); mobile menu (`aria-expanded`, focus moves in, Escape returns focus).
- Hero: headline lines rise from padded masks, lede, CTAs, "What are we working on?" chips that open the matching remodel tab, trust row; the drafting sheet springs in and draws itself.
- Proof band (Licensed · Insured · Free quotes · Serving Queens), remodel tabs (`role=tablist`, arrows/Home/End, vertical on desktop, a swipe row on phones with `aria-orientation` switched), the room index (aria-pressed keys, `aria-live` readout), five-question FAQ (mirrored exactly in `FAQPage` JSON-LD), quote form, footer.
- **Mobile tab bar** (≤980px): A2Q tile · Remodels · Rooms · Call · **Free quote** pill ("Quote" under 430px), scroll-spy on Remodels and Rooms. It springs in after the hero's tags land, stays visible through the footer, and the footer is padded so it never covers content.

## Spacing, accessibility & performance

- Spacing tokens 8/12/16/24/32/48/64px, section padding `clamp(64px,9vw,112px)`; `--lh-body:1.65`, `--lh-tight:1.06`, `--track-label:.12em`; `text-wrap: balance/pretty`.
- Color: orange `#F25B3A` is a fill only (ink text on it, 5.5:1); orange text on light uses `#A8351A` (5.1:1 on the darkest paper); on dark, `#FF7A59` (7:1). Focus rings are ink on light sections and orange on dark ones.
- **axe-core (WCAG 2.2 AA + best practice): 0 violations at 1440, 390 and 360px.** No targets under 24px; buttons and inputs ≥44px; `fieldset`/`legend` for the job-type chips.
- The readout and the remodel panels reserve the height of their tallest state, so switching rooms or tabs never moves the page (verified at 1440, 390 and 360px).
- One `backdrop-filter` (header), one rAF-throttled scroll handler using `getBoundingClientRect()` (header state, scroll-spy, the index scan trigger), a pre-tinted SVG grain, no blend modes, only the font weights used.
- Load sequence: header slides down → headline lines rise → lede, CTAs, chips → sheet springs in → the house draws → tags pop A to Y → Q lands → tab bar rises. Gated on `load` + `document.fonts.ready` + 250ms with a 4s fallback; reduced motion shows the finished drawing; without JS everything is visible.

## Notes before launch

- **Logo is a placeholder.** The live site has no logo, so the A2Q mark (A and Q in Open Sans 800 with an orange "2" tile) is an original identity proposal, outlined to paths. Replace with the client's mark if one exists (`#a2q-mark` symbol, `logo.svg`, `favicon.svg`, icons).
- **No photos.** Every image on the live site is stock. The most valuable next step is a shoot of finished kitchens and baths, which would slot into the remodel panels beside (or instead of) the drawing crops.
- **No invented claims.** Every fact comes from the live homepage: services, phone, email, "licensed and insured," "serving Queens," "free quote," and the three service descriptions (kept verbatim). The short room blurbs in the index are written from the site's service list and should be confirmed.
- **Confirm before launch:** NYC home improvement contractor license number (for the header strip and JSON-LD), business address and hours, owner name, the neighborhoods served, and whether email is monitored for quotes.
- **Form:** demo submit handler; wire it to the office inbox or a form service.

## Files

- `index.html` — the page (inline CSS/JS; Google Fonts is the only external request)
- `logo.svg`, `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest`
- `og/og-video.html` — 1200×630 composition with a deterministic `render(t)`; `og/og-video.mp4` (8 s, 60 fps H.264); `og/og-image.jpg` (final frame); `og/og-preview.gif`
- `build/` — `template.html` + `house.py` (the section drawing) + `build.py` (logo, rooms, FAQ, JSON-LD → `index.html`), `og-template.html`, `og_build.py`, `render.py`, `harness.py`, `tests.py`

## Social preview & metadata

Beats: the sheet springs in and the house draws itself → logo, eyebrow and the three headline lines land → phone pill → tags pop A to Y with Q last on the peak → a scan lights each room in turn → the whole house glows and Q turns orange → the mobile tab bar rises. A ticker (licensed & insured, Serving Queens, phone, services) runs underneath at exactly 1px per frame.

Live preview: **https://a2qservices.vercel.app**. `og:url` and the canonical point at this deploy so Facebook and LinkedIn show the video rather than re-scraping the old site. **At launch, find-and-replace `https://a2qservices.vercel.app` with `https://a2qservices.com` across `index.html`.**
