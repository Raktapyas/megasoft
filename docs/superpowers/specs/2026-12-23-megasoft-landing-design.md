# MegaSoft Landing Page — Design (2026-12-23)

## Intent

MegaSoft Pvt. Ltd. (Kathmandu, since 2010) lost the source of its old WordPress site (`megasoft.net.np`, still live as a reference). We are creating the new site in the empty project folder `/Users/raktapyas/Desktop/projects/megasoft`. This first step is a single landing page that keeps the design, section order and interactions of the demo the owner provided: `/Users/raktapyas/Desktop/work/megasoft/megasoft/index-design-studio-dark.html` (MegaSoft "Design Studio dark" home). Every piece of real MegaSoft content from the old site goes on this page. Inner pages follow in later rounds.

## Goals

- Visually and behaviourally identical to the demo: magic cursor, preloader, offcanvas menu, scroll/parallax, stacked hero images, moving text bands, hover-reveal project cards, counters, marquees, back-to-top.
- Replace all template copy, branding and placeholder images with real MegaSoft content (see mapping).
- All 12 real projects, with their real screenshots and live URLs.
- Plain static HTML/CSS/JS, no build step. Openable from `index.html` or any static host.
- Menu links already point at the planned inner pages so next rounds only add files.

## Non-goals (this round)

- About Us, Our Services, Our Work, Contact Us pages and the quote form (next rounds).
- No CMS, backend, analytics, or e-commerce.
- No redesign of the demo's layout or animations.

## Anti-goals

- A redesigned/reimagined home page.
- Losing any demo section or interaction.
- Leaving visible template placeholders (MegaSoft, ThemePure, "Logan Dang", London, +4 numbers, lorem-ish copy).

## Constraints

- Demo uses local `assets/` (CSS/JS/images/fonts, ~28 MB) and several file references inside `main.js` (e.g. it clones `.tp-mobile-menu-active > ul` into the offcanvas nav). So the template's own JS must be kept and its expected DOM hooks preserved.
- Real MegaSoft assets (logo, project screenshots, section images) are fetched once from `megasoft.net.np` and stored locally under `assets/img/megasoft/` — the new site must not hotlink the old WordPress site.
- Pexels MCP is available for stock photos where MegaSoft has no usable image; Context7/Motion/Fetch MCPs available if needed.

## Approach (owner picked)

**Option 1 — keep the template's own files.** Copy `index-design-studio-dark.html` → `index.html` and copy the demo's `assets/` into the project; edit text, images and links in place. Rejected: rebuilding on Next.js/Astro + Motion (option 2) — slower, risks drifting from the demo.

Why the others don't fit: option 2 trades exactness and speed for maintainability we don't need yet for one static page.

## Content mapping

| Demo section | MegaSoft content |
|---|---|
| `<title>` / meta / favicon | "MegaSoft Pvt. Ltd. — Web Design & Development Company in Nepal"; old-site favicon |
| Header logo, offcanvas logo, footer logo | MegaSoft logo (from old site, light version) |
| Offcanvas menu + right "Get In Touch" | Menu: Home, About Us → `about.html`, Our Services → `services.html`, Our Work → `portfolio.html`, Contact Us → `contact.html`. Phone +977 9851054917 / +977 9803520347, email info@megasoft.net.np / kiranpahadi@gmail.com, address Thapagaun, New-Baneshwor, Kathmandu, Nepal (Google Maps link), social: Facebook (megasoft) |
| Hero subtitle / title | "Web Design Company in Nepal since 2010" / "Web Design & Development" |
| Hero avatar box | 425+ Completed Projects |
| Hero button | "Explore Our Work" → `portfolio.html` |
| Hero stacked images | MegaSoft's own images from old site (slider\_\_seo-3, about.jpg, s1–s3, right\_banner) + Pexels fills if a slot has no fit |
| Moving text band | Web Design · Development · SEO · Video Ads · Digital Marketing |
| About blurb + button | Old-site intro: leading web design company in Nepal based in Kathmandu; modern, responsive, SEO-friendly sites; 14+ years; registered govt. No. 80228/067/068. Button "More About Us" → `about.html` |
| Portfolio cards (4 in demo → 12) | All 12 live projects, same card style, with real screenshot, title, category tag, and link to the live site. `data-cursor="View<br>Site"` |
| Services marquee ("We can help you with") | Website Design & Development, SEO, Video Ads, Video Animation, Social Media Marketing, eCommerce Website, Custom CMS Website, Web Hosting — hover-reveal images use old-site service images (s1/s2/s3 etc.) |
| "Numbers that Speak Volumes" stats | 14+ Years of Experience, 425+ Completed Projects, 415+ Satisfied Clients, 75+ Video ADs (4 counters, same counter markup) |
| Collaborators marquee | Client names as text/wordmark chips (Classic Cleaners, Amity Carpet, Karnali Mart, Heaven Interior, Green Light, Ugratara Organics, Skyline Overseas, Niko Lab, HH Treks, Roiels, Obelb, Study Affairs) |
| Team list rows | Working Process in the same row style: 01 Discovery Phase, 02 Design & Development, 03 Testing & Quality Assurance, 04 Deployment & Maintenance (with `[ Since 2010 ]` style labels replaced by step numbers) |
| Footer | Left "Web Design Company in Nepal" / logo / right "Based in Kathmandu"; middle "Contact us and let's bring your vision to life" + "Contact Us" → `contact.html`; bottom: "MegaSoft Pvt. Ltd." · Facebook · "© 2010–2026 MegaSoft Pvt. Ltd." |

### The 12 projects (screenshots from old site `wp-content/uploads/…`, links live)

1. Classic Cleaners — Corporate — https://classiccleaners.com.au/
2. Amity Carpet — Corporate — https://amitycarpet.com/
3. Karnali Mart — e-Commerce — https://karnalimart.com/
4. Heaven Interior — Corporate — https://heavengroup.com.np/
5. Green Light — Corporate — https://greenlight.com.np/
6. Ugratara Organics — Corporate — https://ugrataraorganics.com/
7. Skyline Overseas — Corporate — https://skylineoverseas.com.np/
8. Niko Lab — Corporate — https://nikolab.com.np/
9. HH Treks — Tourism — https://heavenlyholidaytrek.com/
10. Roiels — Corporate — https://roiels.com/
11. Obelb — e-Commerce — https://obelb.com/
12. Study Affairs — Educational — https://studyaffairs.com.np/

## Decisions made by the builder (owner can override)

- **Copy whole template `assets/` (all 28 MB)** rather than cherry-picking files, so no referenced CSS/JS/font/image is missing. Trimming can happen later.
- **Team → Working Process rows**, because MegaSoft's old site lists no staff. Testimonials (Maya Sherpa, Gokarna Pd. Neupane, Rishant Kumar) are left for the About page unless the owner wants them on home.
- **4 stat counters** instead of the demo's 3, keeping the same markup/column style, so no old-site number is dropped.
- **Menu hrefs target planned filenames** (`about.html`, `services.html`, `portfolio.html`, `contact.html`). They will 404 until the next rounds; no fake placeholder pages now.
- **Project card metadata:** category tag from old site + "View Website" live link; year is dropped (old site has none).
- **Portfolio grid:** keep demo's layout/CSS, extend the wrap to hold 12 items; tune spacing only if the layout visibly breaks.
- **Old-site-only items not in the demo** (newsletter form, YouTube promo video, Google reviews badge) are omitted from this page; they can live on later pages.
- **`lang="en"`** instead of `zxx`; `assets/mail.php` kept but unused.

## Files to produce

```
megasoft/
  index.html                      (edited copy of demo)
  assets/                         (copied template css/js/fonts/img)
  assets/img/megasoft/            (downloaded old-site logo + screenshots + images)
  docs/superpowers/specs/2026-12-23-megasoft-landing-design.md
```

Verification: open `index.html` in a browser (or `python3 -m http.server`), confirm every demo section and animation renders, no console errors, all images load locally, all 12 project links go to the right live sites, no template placeholder text remains.
