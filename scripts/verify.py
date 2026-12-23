#!/usr/bin/env python3
"""Static checks for the MegaSoft landing page."""
import os, re, struct, sys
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
PLANNED_PAGES = {"about.html", "services.html", "portfolio.html", "contact.html"}
local = [r for r in p.refs if not re.match(r"^(https?:|mailto:|tel:|#|javascript:)", r) and r not in PLANNED_PAGES]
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
check("hero", has_all(["<h1 class=\"tp-hero-2-title tp_fade_anim\" data-delay=\".5\">Web Design</h1>", "Web Design Company in Nepal", "since 2010", "425+", "Completed Projects", "Explore Our Work"]))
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

MEDIA = ["logo-light.png", "favicon.png", "avatar-mini.png", "banner.jpg", "hero-1.jpg", "hero-2.jpg", "hero-3.jpg",
         "hero-4.jpg", "hero-5.jpg", "hero-6.png", "hero-7.jpg",
         "hero-mini-1.jpg", "hero-mini-2.jpg", "hero-mini-4.jpg", "hero-mini-5.jpg",
         "hero-mini-6.jpg", "hero-mini-7.jpg", "hero-mini-shape.jpg",
         "about-tile-2.jpg", "about-tile-3.jpg", "about-tile-4.jpg", "about-big.jpg",
         "service-tile-2.jpg", "service-tile-3.jpg", "service-tile-4.jpg", "service-big.jpg",
         "contact-card-1.jpg", "contact-card-2.jpg", "contact-card-3.jpg",
         "project-pahi-investment.jpg", "project-rima-sewa-samaj.jpg", "project-ritika-bags.jpg",
         "project-sagarmatha-pratisthan.jpg", "project-royal-home-decoration.jpg",
         ] + [img for _, img in PROJECTS.values()]
check("megasoft media files", all(
    os.path.exists(os.path.join(ROOT, "assets/img/megasoft", f))
    and os.path.getsize(os.path.join(ROOT, "assets/img/megasoft", f)) > 1000 for f in MEDIA))

wrap = html[html.index('<div class="tp-hero-2-img-wrap'):html.index('<!-- hero area end -->')]
hero_imgs = re.findall(r'src="assets/img/megasoft/(hero-[^"]+)"', wrap)
check("hero image order", hero_imgs == ["hero-mini-1.jpg", "hero-mini-2.jpg", "hero-mini-shape.jpg",
                                         "hero-mini-4.jpg", "hero-mini-5.jpg", "hero-mini-shape.jpg",
                                         "hero-mini-6.jpg", "hero-mini-7.jpg"])

def img_size(path):
    with open(path, "rb") as f:
        head = f.read(26)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", head[16:24]); return (w, h)
        if head[:2] == b"\xff\xd8":
            f.seek(2)
            while True:
                b = f.read(1)
                while b == b"\xff":
                    b = f.read(1)
                if not b:
                    break
                m = b[0]
                if m in (0xC0, 0xC1, 0xC2):
                    f.read(3); h, w = struct.unpack(">HH", f.read(4)); return (w, h)
                seg = struct.unpack(">H", f.read(2))[0]
                f.seek(seg - 2, 1)
    return None

def ms(name):
    return os.path.join(ROOT, "assets/img/megasoft", name)

DEMO_HERO_SIZES = {"hero-mini-1.jpg": (200, 230), "hero-mini-2.jpg": (200, 230),
                   "hero-mini-4.jpg": (200, 230), "hero-mini-5.jpg": (200, 230),
                   "hero-mini-6.jpg": (200, 230), "hero-mini-7.jpg": (200, 230),
                   "hero-mini-shape.jpg": (301, 301)}
check("hero image sizes match demo", all(os.path.exists(ms(f)) and img_size(ms(f)) == sz
                                         for f, sz in DEMO_HERO_SIZES.items()))
check("avatar size matches demo", os.path.exists(ms("avatar-mini.png")) and img_size(ms("avatar-mini.png")) == (152, 62))
check("portfolio images exact 1720x800", all(
    os.path.exists(ms(img)) and img_size(ms(img)) == (1720, 800)
    for _, img in PROJECTS.values()))
check("stats banner exact 1920x1440", os.path.exists(ms("banner.jpg")) and img_size(ms("banner.jpg")) == (1920, 1440))

js = open(os.path.join(ROOT, "assets/js/main.js"), encoding="utf-8").read()
check("main.js background selector", '$("[data-background]").each' in js and '$("[data-background").each' not in js)
check("hover-reveal move handler", "setInterval(moveImage" not in js and "moveImage(e, item);" in js)

# ---------------------------------------------------------------- inner pages
PAGES = ["about.html", "services.html", "portfolio.html", "contact.html"]
ALL_PROJECTS = dict(PROJECTS)
ALL_PROJECTS.update({
    "Pahi Investment": ("https://pahiinvestment.com/", "project-pahi-investment.jpg"),
    "Rima Sewa Samaj": ("https://rimasewasamaj.org.np/", "project-rima-sewa-samaj.jpg"),
    "Ritika Bags": ("https://ritikabag.com/", "project-ritika-bags.jpg"),
    "Sagarmatha Pratisthan Nepal": ("https://spn.org.np/", "project-sagarmatha-pratisthan.jpg"),
    "Royal Home Decoration": ("https://royalhomedecorations.com", "project-royal-home-decoration.jpg"),
})
BAD = [
    "MegaSoft", "ThemePure", "Logan Dang", "hello@gmail.com", "+4 (234)", "Elgin St",
    "Electro Hub", "Creative Vision", "Design Essence", "Innovative Works", "Based in London",
    "Best-in-class local", "assets/img/logo/logo-white.png", "Creative Design Agency",
    "mdsalim400", "lorem ipsum",
]

page_html = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in PAGES}

check("all inner pages exist", all(os.path.exists(os.path.join(ROOT, f)) and os.path.getsize(os.path.join(ROOT, f)) > 5000 for f in PAGES))

missing_refs = {}
for f, h in page_html.items():
    p = Refs(); p.feed(h)
    local = [r for r in p.refs
             if not re.match(r"^(https?:|mailto:|tel:|#|javascript:)", r)
             and r not in PLANNED_PAGES and r != "index.html"]
    miss = [r for r in local if not os.path.exists(os.path.join(ROOT, r.split("?")[0].split("#")[0]))]
    if miss:
        missing_refs[f] = miss
check("inner page local refs exist", not missing_refs)
if missing_refs:
    print("   missing:", missing_refs)

bad_hits = {f: [b for b in BAD if b.lower() in h.lower()] for f, h in page_html.items()}
bad_hits = {f: v for f, v in bad_hits.items() if v}
check("inner pages no template placeholders", not bad_hits)
if bad_hits:
    print("   found:", bad_hits)

# shared chrome on every inner page
chrome_ok = {}
for f, h in page_html.items():
    chrome_ok[f] = all(s in h for s in [
        'class="tp-offcanvas-2-area', 'class="tp-offcanvas-2-right', 'class="tp-header-2-area',
        'class="des-footer-area', 'id="smooth-wrapper"',
    ]) and re.search(r'<body[^>]*class="tp-magic-cursor', h) is not None
check("inner pages shared chrome", all(chrome_ok.values()))
if not all(chrome_ok.values()):
    print("   chrome issues:", [f for f, ok in chrome_ok.items() if not ok])

# menu + title + description + header/footer on every page
menu_ok = {}
title_ok = {}
for f, h in page_html.items():
    m = re.search(r'<nav class="tp-mobile-menu-active[^>]*>.*?</nav>', h, re.S)
    menu_ok[f] = bool(m) and all(f'href="{x}"' in m.group(0) for x in
                                 ["index.html", "about.html", "services.html", "portfolio.html", "contact.html"])
    title_ok[f] = bool(re.search(r"<title>[^<]*MegaSoft[^<]*</title>", h)) and \
                   'name="description" content="' in h and "MegaSoft" in re.search(r'name="description" content="([^"]*)"', h).group(1)
check("inner pages menu items", all(menu_ok.values()))
check("inner pages title + description", all(title_ok.values()))

# no duplicate ids / balanced divs
dup_ids = {}
unbalanced = []
for f, h in page_html.items():
    ids = re.findall(r'\bid="([^"]+)"', h)
    d = sorted({i for i in ids if ids.count(i) > 1})
    if d:
        dup_ids[f] = d
    depth = 0
    for m in re.finditer(r"<div\b|</div>", h):
        depth += 1 if m.group(0).startswith("<div") else -1
    if depth != 0:
        unbalanced.append((f, depth))
check("inner pages no duplicate ids", not dup_ids)
if dup_ids:
    print("   dup:", dup_ids)
check("inner pages balanced divs", not unbalanced)

# about page
ab = page_html["about.html"]
check("about page content", all(s in ab for s in [
    "About Us", "80228/067/068", "14", "425", "415", "75", "Experience Years",
    "Satisfied Clients", "Video ADs", "Who We Are", "leading web design company in Nepal",
    "Maya Sherpa", "Gokarna Pd. Neupane", "Rishant Kumar",
    "Outware Expedition", "Study Affairs", "Royal Home Decoration",
]) and ab.count('class="design-testimonial-item"') == 3
      and ab.count('class="mobile_menu"') >= 0)
check("about page images", all(f"assets/img/megasoft/{x}" in ab for x in
      ["about-tile-2.jpg", "about-tile-3.jpg", "about-tile-4.jpg", "about-big.jpg", "banner.jpg"]))

# services page
sv = page_html["services.html"]
check("services page content", all(s in sv for s in [
    "Our Services", "Website Design &amp; Development", "SEO", "Video Ads", "Video Animation",
    "Social Media Marketing", "eCommerce Website", "Custom CMS Website", "Web Hosting",
    "Frequently asked questions", "How long does it take to build a website?",
    "What is your typical working process?", "Do you provide support after launch?",
    "+977 9851054917", "info@megasoft.net.np",
]) and sv.count("accordion-items") == 5 and sv.count("des-text-moving-top") >= 8)
check("services page images", all(f"assets/img/megasoft/{x}" in sv for x in
      ["service-tile-2.jpg", "service-tile-3.jpg", "service-tile-4.jpg", "service-big.jpg", "banner.jpg"]))

# portfolio page
pf = page_html["portfolio.html"]
check("portfolio 17 projects", pf.count('class="des-portfolio-item') == 17 and all(
    name in pf and url in pf and f"assets/img/megasoft/{img}" in pf
    for name, (url, img) in ALL_PROJECTS.items()) and pf.count('data-cursor="View<br>Site"') == 17)
cat_ok = all(c in pf for c in ["Corporate", "e-Commerce", "Tourism", "Educational", "NGO"])
check("portfolio categories", cat_ok)
check("all 17 portfolio images exact 1720x800", all(
    os.path.exists(ms(img)) and img_size(ms(img)) == (1720, 800)
    for _, img in ALL_PROJECTS.values()))
check("portfolio page hero", all(s in pf for s in ["Portfolio", "425+", "Completed Projects"]))

# contact page
ct = page_html["contact.html"]
check("contact page content", all(s in ct for s in [
    "contact us", "Let’s start your", "Send a Message", 'action="assets/mail.php"',
    "name=\"name\"", "name=\"email\"", "name=\"phone\"", "name=\"message\"",
    "map-icon.svg", "iframe", "Thapagaun", "New-Baneshwor", "Kathmandu",
    "+977 9851054917", "+977 9803520347", "info@megasoft.net.np", "kiranpahadi@gmail.com",
    "Call Us", "Email Us", "Visit Us", "tp-contact-us-form-wrapper",
]) and ct.count("tp-contact-us-content") >= 3)
check("contact page cards", all(f"assets/img/megasoft/contact-card-{i}.jpg" in ct for i in (1, 2, 3)))
check("contact page google maps", "google.com/maps" in ct and "output=embed" in ct)

# mail handler
mp = os.path.join(ROOT, "assets/mail.php")
mail_php = open(mp, encoding="utf-8").read() if os.path.exists(mp) else ""
check("mail.php handler", 'info@megasoft.net.np' in mail_php and "mdsalim" not in mail_php
      and '$_SERVER["REQUEST_METHOD"] == "POST"' in mail_php and "mail(" in mail_php)

# nav links: every page cross-links properly
link_ok = all(
    all(f'href="{t}"' in page_html[f] for t in ["about.html", "services.html", "portfolio.html", "contact.html", "index.html"])
    for f in PAGES
)
check("inner pages cross-links", link_ok)

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
