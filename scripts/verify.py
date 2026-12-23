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
         "hero-mini-6.jpg", "hero-mini-7.jpg", "hero-mini-shape.jpg"] + [img for _, img in PROJECTS.values()]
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
check("portfolio thumbnails ratio 1720x800", all(
    os.path.exists(ms(img)) and abs(img_size(ms(img))[0] / img_size(ms(img))[1] - 1720 / 800) < 0.01
    for _, img in PROJECTS.values()))
check("stats banner ratio 4:3", os.path.exists(ms("banner.jpg")) and abs(img_size(ms("banner.jpg"))[0] / img_size(ms("banner.jpg"))[1] - 4 / 3) < 0.01)

js = open(os.path.join(ROOT, "assets/js/main.js"), encoding="utf-8").read()
check("main.js background selector", '$("[data-background]").each' in js and '$("[data-background").each' not in js)
check("hover-reveal move handler", "setInterval(moveImage" not in js and "moveImage(e, item);" in js)

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
