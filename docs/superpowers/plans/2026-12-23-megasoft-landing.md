# MegaSoft Landing Page Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Recreate the MegaSoft "Design Studio dark" demo page as MegaSoft Pvt. Ltd.'s single landing page with all real MegaSoft content, exact same design and interactions.

**Architecture:** Static HTML site. `index.html` is an edited copy of `/Users/raktapyas/Desktop/work/megasoft/megasoft/index-design-studio-dark.html`; the demo's whole `assets/` folder is copied unchanged; real MegaSoft media is downloaded once from `megasoft.net.np` into `assets/img/megasoft/`. One small extra stylesheet `assets/css/megasoft.css` for client wordmarks. `scripts/verify.py` checks the finished HTML against this plan.

**Tech Stack:** Plain HTML/CSS/JS (template's jQuery/plugins kept), Python 3 stdlib for verification, curl for downloads.

**Spec:** `docs/superpowers/specs/2026-12-23-megasoft-landing-design.md`

## Global Constraints

- Project root: `/Users/raktapyas/Desktop/projects/megasoft` (not a git repo yet).
- Demo source dir: `/Users/raktapyas/Desktop/work/megasoft/megasoft`.
- Keep every demo section, class hook and animation; edit content in place. Never hotlink `megasoft.net.np` — all images local.
- Menu hrefs: `index.html`, `about.html`, `services.html`, `portfolio.html`, `contact.html` (inner pages don't exist yet).
- Contact values (verbatim): `+977 9851054917`, `+977 9803520347`, `info@megasoft.net.np`, `kiranpahadi@gmail.com`, `Thapagaun, New-Baneshwor, Kathmandu, Nepal`, `https://www.facebook.com/wwwmegasoft`.
- Copyright line verbatim: `© 2010–2026 MegaSoft Pvt. Ltd.` (en dash).
- Text with `&` in HTML must be `&amp;`.

## Review Focus

- Offcanvas menu is cloned by `main.js` from `.tp-mobile-menu-active > ul`; flat `<li><a>` items with no dropdown classes must still render and close the panel properly.
- Portfolio wrap must still lay out correctly with 12 cards instead of 4.
- The 4th stat row must not break the stats section alignment.
- Every local `src`/`href`/`data-background` must resolve to an existing file (no leftover template paths or old-site URLs).
- No visible template placeholder copy or branding remains in `index.html`.

## Media map (old site → `assets/img/megasoft/`)

Theme base: `https://megasoft.net.np/wp-content/themes/megasoft/assets/img/`
Uploads base: `https://megasoft.net.np/wp-content/uploads/`

| Local file | Source URL |
|---|---|
| `logo-light.png` | themes/.../logo-light.png |
| `favicon.png` | uploads/2024/02/cropped-logo-180x180.png |
| `avatar.png` | themes/.../author-group.png |
| `hero-1.jpg` | themes/.../about.jpg |
| `hero-2.jpg` | themes/.../s2.jpg |
| `hero-3.jpg` | themes/.../right_banner.jpg |
| `hero-4.jpg` | themes/.../s1.jpg |
| `hero-5.jpg` | themes/.../s3.jpg |
| `hero-6.png` | themes/.../contact-img.png |
| `hero-7.jpg` | uploads/2024/02/slider__seo-3.jpg |
| `project-classic-cleaners.jpg` | uploads/2025/01/classic__cleaners__pf.jpg |
| `project-amity-carpet.jpg` | uploads/2025/01/amity__carpet__pf.jpg |
| `project-karnali-mart.jpg` | uploads/2025/01/karnali__mart__pf.jpg |
| `project-heaven-interior.jpg` | uploads/2024/04/heaven__pf.jpg |
| `project-green-light.jpg` | uploads/2024/04/green__light.jpg |
| `project-ugratara-organics.jpg` | uploads/2024/04/ugratara__pf.jpg |
| `project-skyline-overseas.jpg` | uploads/2024/04/skyline__pf.jpg |
| `project-niko-lab.jpg` | uploads/2024/04/niko__pf.jpg |
| `project-hh-treks.jpg` | uploads/2024/02/hht__pf.jpg |
| `project-roiels.jpg` | uploads/2024/02/roiels__pf.jpg |
| `project-obelb.jpg` | uploads/2024/02/obleb__pf.jpg |
| `project-study-affairs.jpg` | uploads/2024/02/study__afairs__pf.jpg |

Projects (name — category — live URL — local image):

| Name | Category | URL | Image |
|---|---|---|---|
| Classic Cleaners | Corporate | https://classiccleaners.com.au/ | project-classic-cleaners.jpg |
| Amity Carpet | Corporate | https://amitycarpet.com/ | project-amity-carpet.jpg |
| Karnali Mart | e-Commerce | https://karnalimart.com/ | project-karnali-mart.jpg |
| Heaven Interior | Corporate | https://heavengroup.com.np/ | project-heaven-interior.jpg |
| Green Light | Corporate | https://greenlight.com.np/ | project-green-light.jpg |
| Ugratara Organics | Corporate | https://ugrataraorganics.com/ | project-ugratara-organics.jpg |
| Skyline Overseas | Corporate | https://skylineoverseas.com.np/ | project-skyline-overseas.jpg |
| Niko Lab | Corporate | https://nikolab.com.np/ | project-niko-lab.jpg |
| HH Treks | Tourism | https://heavenlyholidaytrek.com/ | project-hh-treks.jpg |
| Roiels | Corporate | https://roiels.com/ | project-roiels.jpg |
| Obelb | e-Commerce | https://obelb.com/ | project-obelb.jpg |
| Study Affairs | Educational | https://studyaffairs.com.np/ | project-study-affairs.jpg |

---

### Task 1: Scaffold project, copy demo, create verify script

**Files:**
- Create: `index.html` (copy of demo), `assets/` (copy of demo assets), `.gitignore`, `scripts/verify.py`

**Interfaces:**
- Produces: `scripts/verify.py` — run `python3 scripts/verify.py`, prints `PASS/FAIL <check>` lines, exits non-zero if any fail. Checks used by later tasks: `local refs exist`, `html lang en`, `title`, `no template placeholders`, `menu items`, `contact info`, `logo refs`, `hero`, `about`, `12 projects`, `services`, `stats`, `clients`, `process`, `footer`, `megasoft media files`.

- [ ] **Step 1: Init repo and copy the demo**

```bash
cd /Users/raktapyas/Desktop/projects/megasoft
git init
printf '.DS_Store\n' > .gitignore
cp /Users/raktapyas/Desktop/work/megasoft/megasoft/index-design-studio-dark.html index.html
cp -R /Users/raktapyas/Desktop/work/megasoft/megasoft/assets ./assets
mkdir -p assets/img/megasoft scripts
```

- [ ] **Step 2: Write `scripts/verify.py`**

```python
#!/usr/bin/env python3
"""Static checks for the MegaSoft landing page."""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
results = []

def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)

def has_all(strings):
    return all(s in html for s in strings)

def lacks(strings):
    return not any(s in html for s in strings)

class Refs(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("src", "href", "data-background") and v:
                self.refs.append(v)

p = Refs(); p.feed(html)
local = [r for r in p.refs.refs if not re.match(r"^(https?:|mailto:|tel:|#|javascript:)", r)]
missing = [r for r in local if not os.path.exists(os.path.join(ROOT, r.split("?")[0].split("#")[0]))]
check("local refs exist", not missing)
if missing:
    print("   missing:", missing)

check("html lang en", bool(re.search(r'<html[^>]*\blang="en"', html)) and 'lang="zxx"' not in html)
check("title", has_all(["<title>MegaSoft Pvt. Ltd.", "meta name=\"description\" content=\"MegaSoft"]))
check("no template placeholders", lacks([
    "MegaSoft", "ThemePure", "Logan Dang", "hello@gmail.com", "+4 (234)", "Elgin St",
    "Electro Hub", "Creative Vision", "Design Essence", "Innovative Works", "Based in London",
    "Best-in-class local", "assets/img/logo/logo-white.png", "Creative Design Agency",
]))

m = re.search(r'<nav class="tp-mobile-menu-active[^>]*>.*?</nav>', html, re.S)
check("menu items", bool(m)
      and all(f'href="{h}"' in m.group(0) for h in ["index.html", "about.html", "services.html", "portfolio.html", "contact.html"])
      and all(t in m.group(0) for t in ["Home", "About Us", "Our Services", "Our Work", "Contact Us"]))

check("contact info", has_all([
    "+977 9851054917", "+977 9803520347", "info@megasoft.net.np", "kiranpahadi@gmail.com",
    "Thapagaun", "New-Baneshwor", "Kathmandu", "https://www.facebook.com/wwwmegasoft",
]))
check("logo refs", "assets/img/megasoft/logo-light.png" in html and "assets/img/logo/logo-white.png" not in html)
check("hero", has_all(["Web Design &amp; Development", "Web Design Company in Nepal since 2010", "425+", "Completed Projects", "Explore Our Work"]))
check("about", has_all(["leading web design company in Nepal", "80228/067/068", "More About Us"]))

PROJECTS = {
    "Classic Cleaners": ("https://classiccleaners.com.au/", "project-classic-cleaners.jpg"),
    "Amity Carpet": ("https://amitycarpet.com/", "project-amity-carpet.jpg"),
    "Karnali Mart": ("https://karnalimart.com/", "project-karnali-mart.jpg"),
    "Heaven Interior": ("https://heavengroup.com.np/", "project-heaven-interior.jpg"),
    "Green Light": ("https://greenlight.com.np/", "project-green-light.jpg"),
    "Ugratara Organics": ("https://ugrataraorganics.com/", "project-ugratara-organics.jpg"),
    "Skyline Overseas": ("https://skylineoverseas.com.np/", "project-skyline-overseas.jpg"),
    "Niko Lab": ("https://nikolab.com.np/", "project-niko-lab.jpg"),
    "HH Treks": ("https://heavenlyholidaytrek.com/", "project-hh-treks.jpg"),
    "Roiels": ("https://roiels.com/", "project-roiels.jpg"),
    "Obelb": ("https://obelb.com/", "project-obelb.jpg"),
    "Study Affairs": ("https://studyaffairs.com.np/", "project-study-affairs.jpg"),
}
check("12 projects", html.count('class="des-portfolio-item') == 12 and all(
    name in html and url in html and "assets/img/megasoft/" + img in html
    for name, (url, img) in PROJECTS.items()))

check("services", has_all([
    "Website Design &amp; Development", "SEO", "Video Ads", "Video Animation",
    "Social Media Marketing", "eCommerce Website", "Custom CMS Website", "Web Hosting",
]))
check("stats", all(f'data-purecounter-end="{n}"' in html for n in (14, 425, 415, 75))
      and has_all(["Experience Years", "Satisfied Clients", "Video ADs"]))
check("clients", has_all(list(PROJECTS.keys())))
check("process", has_all(["Discovery Phase", "Design and Development", "Testing &amp; Quality Assurance", "Deployment and Maintenance"]))
check("footer", has_all([
    "Web Design Company in Nepal", "Based in Kathmandu",
    "© 2010–2026 MegaSoft Pvt. Ltd.", 'href="contact.html"',
]))

MEDIA = ["logo-light.png", "favicon.png", "avatar.png", "hero-1.jpg", "hero-2.jpg", "hero-3.jpg",
         "hero-4.jpg", "hero-5.jpg", "hero-6.png", "hero-7.jpg"] + [img for _, img in PROJECTS.values()]
check("megasoft media files", all(
    os.path.exists(os.path.join(ROOT, "assets/img/megasoft", f))
    and os.path.getsize(os.path.join(ROOT, "assets/img/megasoft", f)) > 1000 for f in MEDIA))

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
```

- [ ] **Step 3: Run the verifier — expect scaffold checks only**

Run: `python3 scripts/verify.py`
Expected: `local refs exist` PASS; `title`, `html lang en`, `12 projects`, `megasoft media files`, etc. FAIL (content not edited yet). Exit code 1.

- [ ] **Step 4: Commit**

```bash
git add -A && git commit -m "chore: scaffold MegaSoft site from MegaSoft design-studio demo + verify script"
```

---

### Task 2: Download MegaSoft media

**Files:**
- Create: `assets/img/megasoft/*` (22 files from the Media map)

**Interfaces:**
- Consumes: nothing.
- Produces: the local image files referenced by Tasks 3–7 and checked by `megasoft media files`.

- [ ] **Step 1: Download all files from the Media map**

Run in project root (one `curl -fL --retry 2 -o <local> "<url>"` per row; `-f` so HTTP errors fail loudly):

```bash
T=https://megasoft.net.np/wp-content/themes/megasoft/assets/img
U=https://megasoft.net.np/wp-content/uploads
D=assets/img/megasoft
curl -fL --retry 2 -o $D/logo-light.png "$T/logo-light.png"
curl -fL --retry 2 -o $D/favicon.png "$U/2024/02/cropped-logo-180x180.png"
curl -fL --retry 2 -o $D/avatar.png "$T/author-group.png"
curl -fL --retry 2 -o $D/hero-1.jpg "$T/about.jpg"
curl -fL --retry 2 -o $D/hero-2.jpg "$T/s2.jpg"
curl -fL --retry 2 -o $D/hero-3.jpg "$T/right_banner.jpg"
curl -fL --retry 2 -o $D/hero-4.jpg "$T/s1.jpg"
curl -fL --retry 2 -o $D/hero-5.jpg "$T/s3.jpg"
curl -fL --retry 2 -o $D/hero-6.png "$T/contact-img.png"
curl -fL --retry 2 -o $D/hero-7.jpg "$U/2024/02/slider__seo-3.jpg"
curl -fL --retry 2 -o $D/project-classic-cleaners.jpg "$U/2025/01/classic__cleaners__pf.jpg"
curl -fL --retry 2 -o $D/project-amity-carpet.jpg "$U/2025/01/amity__carpet__pf.jpg"
curl -fL --retry 2 -o $D/project-karnali-mart.jpg "$U/2025/01/karnali__mart__pf.jpg"
curl -fL --retry 2 -o $D/project-heaven-interior.jpg "$U/2024/04/heaven__pf.jpg"
curl -fL --retry 2 -o $D/project-green-light.jpg "$U/2024/04/green__light.jpg"
curl -fL --retry 2 -o $D/project-ugratara-organics.jpg "$U/2024/04/ugratara__pf.jpg"
curl -fL --retry 2 -o $D/project-skyline-overseas.jpg "$U/2024/04/skyline__pf.jpg"
curl -fL --retry 2 -o $D/project-niko-lab.jpg "$U/2024/04/niko__pf.jpg"
curl -fL --retry 2 -o $D/project-hh-treks.jpg "$U/2024/02/hht__pf.jpg"
curl -fL --retry 2 -o $D/project-roiels.jpg "$U/2024/02/roiels__pf.jpg"
curl -fL --retry 2 -o $D/project-obelb.jpg "$U/2024/02/obleb__pf.jpg"
curl -fL --retry 2 -o $D/project-study-affairs.jpg "$U/2024/02/study__afairs__pf.jpg"
```

- [ ] **Step 2: Verify files**

Run: `python3 scripts/verify.py`
Expected: `megasoft media files` PASS.
Run: `file assets/img/megasoft/* | grep -v -E "PNG|JPEG|image"` → no output (every file is a real image, not HTML).

- [ ] **Step 3: Commit**

```bash
git add assets/img/megasoft && git commit -m "feat: add MegaSoft logo, section images and 12 project screenshots"
```

---

### Task 3: Head, header, offcanvas menu and contact block

**Files:**
- Modify: `index.html` (head lines 1–28, preloader untouched, offcanvas lines 64–150, header 152–256)

**Interfaces:**
- Produces: menu `<ul>` inside `nav.tp-mobile-menu-active > ul` (flat, cloned by `main.js`), MegaSoft logo refs, contact details. Later tasks rely on these existing and on the template's `assets/img/logo/logo-white.png` refs being gone.

- [ ] **Step 1: Head**

- `<html class="no-js" lang="en">`
- `<title>MegaSoft Pvt. Ltd. — Web Design & Development Company in Nepal</title>`
- `<meta name="description" content="MegaSoft is a leading web design and development company in Nepal based in Kathmandu, offering website design, SEO, video ads and digital marketing since 2010.">`
- favicon → `assets/img/megasoft/favicon.png`

- [ ] **Step 2: Header + offcanvas logos + menu**

- Every `assets/img/logo/logo-white.png` (header, offcanvas `.logo-1`, footer handled in Task 7) → `assets/img/megasoft/logo-light.png`; drop the `logo-black.png` img.
- Replace the hidden `<nav class="tp-mobile-menu-active d-none">…</nav>` body with:

```html
<nav class="tp-mobile-menu-active d-none">
    <ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="about.html">About Us</a></li>
        <li><a href="services.html">Our Services</a></li>
        <li><a href="portfolio.html">Our Work</a></li>
        <li><a href="contact.html">Contact Us</a></li>
    </ul>
</nav>
```

- Offcanvas right box: title stays `Get In Touch`; Phone → two links `tel:+9779851054917` (`+977 9851054917`) and `tel:+9779803520347` (`+977 9803520347`); Email → `mailto:info@megasoft.net.np` and `mailto:kiranpahadi@gmail.com`; Address → link to `https://www.google.com/maps/place/Megasoft+Pvt.+Ltd./@27.6918072,85.3295501,17z` with text `Thapagaun, New-Baneshwor,<br>Kathmandu, Nepal`; Follow us → keep only the first social anchor with `href="https://www.facebook.com/wwwmegasoft" target="_blank" rel="noopener"`, delete the other two.

- [ ] **Step 3: Verify**

Run: `python3 scripts/verify.py`
Expected: `local refs exist`, `html lang en`, `title`, `menu items`, `contact info`, `logo refs` PASS; `no template placeholders` may still FAIL until Tasks 4–7 (footer still has ThemePure/logo-white).

- [ ] **Step 4: Commit**

```bash
git add index.html && git commit -m "feat: MegaSoft head, logo, menu and contact details"
```

---

### Task 4: Hero, moving text band, about section

**Files:**
- Modify: `index.html` (hero 264–361, text moving 363–378, about 380–405)

**Interfaces:**
- Consumes: `assets/img/megasoft/hero-1..7`, `avatar.png`.
- Produces: hero markup checked by `hero`; about copy checked by `about`.

- [ ] **Step 1: Hero**

- `.tp-hero-2-area` `data-background`: keep template `hero-bg.jpg` (dark texture).
- subtitle: `Web Design Company in Nepal<br>since 2010`
- title: `Web Design&amp; Development`
- avatar box: img `assets/img/megasoft/avatar.png`, alt `MegaSoft clients`; content `<h4>425+</h4><span>Completed Projects</span>`
- button: `href="portfolio.html"`, text `Explore Our Work`
- stacked images, in order:
  `hero-1.jpg`, `hero-2.jpg`, `hero-3.jpg` (first box); `hero-4.jpg`, `hero-5.jpg`, `hero-6.png` (second box); `hero-7.jpg` and `hero-2.jpg` (third/last box, replacing its two img slots; drop the third slot if it has no replacement). All under `assets/img/megasoft/` with descriptive alt text.

- [ ] **Step 2: Moving text band**

- Top row spans: `Web Design`, `Development`; bottom row spans: `SEO`, `Video Ads`. Keep `.moving-text`/`.wrapper-text` structure.

- [ ] **Step 3: About**

- Paragraph: `MegaSoft is a leading web design company in Nepal based in Kathmandu, providing professional website development services for businesses of all sizes. We create modern, responsive and SEO-friendly websites that help your business grow online. Serving the digital realm for over 14 years with a specialization in web design and comprehensive IT solutions. Registered under government No. 80228/067/068.`
- Button text `More About Us`, `href="about.html"`.

- [ ] **Step 4: Verify**

Run: `python3 scripts/verify.py`
Expected: `hero` and `about` PASS; no new failures.

- [ ] **Step 5: Commit**

```bash
git add index.html && git commit -m "feat: MegaSoft hero, moving text and about sections"
```

---

### Task 5: Portfolio — all 12 real projects

**Files:**
- Modify: `index.html` (portfolio area 407–486)

**Interfaces:**
- Consumes: 12 `assets/img/megasoft/project-*.jpg` and the Projects table above.
- Produces: exactly 12 `.des-portfolio-item` blocks, checked by `12 projects`.

- [ ] **Step 1: Replace the 4-card `.des-portfolio-wrap` content with 12 cards**

Each card, with `{NAME}`, `{URL}`, `{CATEGORY}`, `{IMG}` from the Projects table:

```html
<div class="des-portfolio-item des-portfolio-panel p-relative not-hide-cursor mb-30" data-cursor="View<br>Site">
    <a class="cursor-hide" href="{URL}" target="_blank" rel="noopener">
        <div class="des-portfolio-thumb p-relative">
            <img src="assets/img/megasoft/{IMG}" alt="{NAME} website">
        </div>
        <div class="des-portfolio-category">
            <span>{CATEGORY}</span>
        </div>
    </a>
    <div class="des-portfolio-content">
        <h2 class="des-portfolio-title"><a href="{URL}" target="_blank" rel="noopener">{NAME}</a></h2>
    </div>
</div>
```

- [ ] **Step 2: Verify**

Run: `python3 scripts/verify.py`
Expected: `12 projects` PASS; `local refs exist` still PASS.

- [ ] **Step 3: Commit**

```bash
git add index.html && git commit -m "feat: portfolio with 12 live MegaSoft projects"
```

---

### Task 6: Services marquee, stats, clients, working process

**Files:**
- Modify: `index.html` (services text-moving-2 area 488–565, stats/project area 567–633, brand area 635–699, team area 701–762)
- Create: `assets/css/megasoft.css`; link it in `index.html` head right after `assets/css/main.css`

**Interfaces:**
- Consumes: `hero-1..7` images for reveal backgrounds, `assets/css/megasoft.css`.
- Produces: checks `services`, `stats`, `clients`, `process`.

- [ ] **Step 1: Services marquee**

- Subtitle line: `Explore our services by area of expertise` (replaces the "Check out some of my projects…" line). Heading `We can help you with` and the repeated `Click to view Services` boxes stay.
- 8 bands, one per service in this order: `Website Design &amp; Development`, `SEO`, `Video Ads`, `Video Animation`, `Social Media Marketing`, `eCommerce Website`, `Custom CMS Website`, `Web Hosting`. Each band keeps the demo's `.des-text-item.hover-reveal-item ... wrapper-text` structure with 4 repeated `<span>` of its service name, rotating bullet class `gradient-bulet`, `paste-bulet`, `yellow-bulet`, `pink-bulet`.
- Reveal images `.des-text-reveal-img img` in order: `hero-2.jpg`, `hero-4.jpg`, `hero-1.jpg`, `hero-6.png`, `hero-5.jpg`, `hero-3.jpg`, `hero-7.jpg`, `hero-2.jpg` (all `assets/img/megasoft/`).
- Each `Click to view Services` box: wrap the `h4.des-text-title` text in an `<a href="services.html">` keeping the existing classes on the `h4`; remove the plain text.

- [ ] **Step 2: Stats section**

- Big banner image `project/project-1.jpg` → `assets/img/megasoft/hero-7.jpg`.
- Heading block: subtitle `Fun Facts`; title `Numbers that Speak Volumes` (unchanged).
- Right paragraph: `We are a team of passionate and creative individuals dedicated to bringing your ideas to life. With a keen eye for aesthetics, attention to detail and a deep understanding of design principles, we deliver digital solutions that help your business grow.`
- 4 counter rows, same markup as the demo rows, in order:
  1. `data-purecounter-end="14"` suffix `+`, label tag `[ Experience ]`, title `Experience Years`
  2. `data-purecounter-end="425"` suffix `+`, tag `[ Delivered ]`, title `Completed Projects`
  3. `data-purecounter-end="415"` suffix `+`, tag `[ Trusted ]`, title `Satisfied Clients`
  4. `data-purecounter-end="75"` suffix `+`, tag `[ Creative ]`, title `Video ADs`

- [ ] **Step 3: Clients marquee**

- Heading `Our Clients` (replaces `Collaborators`).
- In both brand marquee rows, replace the 7 `.des-brand-item-inner` images with text wordmarks for the 12 clients (Classic Cleaners … Study Affairs), each `<div class="des-brand-item-inner"><span class="ms-client-name">{Client}</span></div>` (the 7th item may repeat the first so the loop stays even).
- `assets/css/megasoft.css`:

```css
.ms-client-name {
    display: inline-block;
    padding: 0 20px;
    font-size: 30px;
    line-height: 1.2;
    font-weight: 500;
    letter-spacing: 0.03em;
    text-transform: uppercase;
    white-space: nowrap;
    color: #fff;
    opacity: 0.7;
}
```

- [ ] **Step 4: Working process rows (replaces team rows)**

- Keep `.des-team-wrap` and `.des-team-item-box` row structure; each row's link `href="services.html"`. Rows:
  1. left `Step 01`, title `Discovery Phase`, right `Research &amp; Requirements`, reveal img `hero-4.jpg`
  2. left `Step 02`, title `Design and Development`, right `Creative &amp; Functional`, reveal img `hero-2.jpg`
  3. left `Step 03`, title `Testing &amp; Quality Assurance`, right `Performance &amp; Compatibility`, reveal img `hero-5.jpg`
  4. left `Step 04`, title `Deployment and Maintenance`, right `Launch &amp; Support`, reveal img `hero-1.jpg`
- Reveal images are `data-background="assets/img/megasoft/…"`. No `team-details-dark.html` links remain.

- [ ] **Step 5: Verify**

Run: `python3 scripts/verify.py`
Expected: `services`, `stats`, `clients`, `process` PASS.

- [ ] **Step 6: Commit**

```bash
git add index.html assets/css/megasoft.css && git commit -m "feat: MegaSoft services marquee, stats, clients and working process"
```

---

### Task 7: Footer + final checks

**Files:**
- Modify: `index.html` (footer 766–798)

**Interfaces:**
- Consumes: `assets/img/megasoft/logo-light.png`, `contact.html`.
- Produces: `footer` check; all checks green.

- [ ] **Step 1: Footer**

- Top row: left `Web Design Company in Nepal`; center logo → `assets/img/megasoft/logo-light.png`; right `Based in Kathmandu`.
- Middle: `Contact us and let’s bring your vision to life`; `Contact Us` link → `contact.html` (keep `.des-footer-title a` classes).
- Bottom: left `MegaSoft Pvt. Ltd.`; socials → single `Facebook` link to `https://www.facebook.com/wwwmegasoft` (`target="_blank" rel="noopener"`); right `© 2010–2026 MegaSoft Pvt. Ltd.`.

- [ ] **Step 2: Full verification**

Run: `python3 scripts/verify.py`
Expected: **16/16 checks passed**, exit code 0.

- [ ] **Step 3: Serve and spot-check locally**

Run: `python3 -m http.server 8090` in project root, then `curl -sI http://localhost:8090/index.html` → `200`, and `curl -s http://localhost:8090/index.html | grep -c "des-portfolio-item"` → `12`. Open `http://localhost:8090` in a browser and confirm: preloader ends, magic cursor and marquees move, offcanvas menu opens and lists the 5 items, hero/portfolio/stats/clients/process/footer all render, 12 project links open live sites, no console errors.

- [ ] **Step 4: Commit**

```bash
git add index.html && git commit -m "feat: MegaSoft footer and final content verification"
```
