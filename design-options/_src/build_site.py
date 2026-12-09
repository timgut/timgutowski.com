"""Build the production site (repo root) from the Consultancy design.
Run from the repo root:  python3 design-options/_src/build_site.py .
Writes index/portfolio/consulting/about/contact/resume/tg-software/404.html, css/site.css and js/rail.js.
Old URLs are kept: Work = portfolio.html, Services = consulting.html."""
import os, re, sys
import shared
shared.PLACEHOLDER_SLOTS = 0          # no "Coming soon" slides in production
from shared import BASE_CSS, RAIL_JS, PALETTES, HEAD_FONTS, e
import pages
from options import consult
from consultancy_copy import HELP, BUDGET, TIMELINE, FORM_NOTE, EMAIL

root = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://timgutowski.com/"
GA = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZQFS0NEVZD"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());if(/(^|\\.)timgutowski\\.com$/.test(location.hostname))gtag('config','G-ZQFS0NEVZD');</script>'''
OG_ALT = "Tim Gutowski — software and technology consulting for organizations big and small"

# file -> (title, description, canonical path or None)
META = {
    "index": ("Tim Gutowski — Software & Technology Consulting",
              "Tim Gutowski plans, builds, and implements right-sized technology solutions for organizations big and small — unions and nonprofits, pro sports leagues, campaigns, and federal agencies. Custom applications, WordPress, integrations, and hosting. Based in Evanston, Illinois.", ""),
    "portfolio": ("Work — Tim Gutowski",
                  "Selected work by Tim Gutowski: custom applications, planning tools, and web platforms for unions, nonprofits, foundations, campaigns, and sports properties, including the Silica-Safe planning tool for CPWR, the Wendy’s Wonderful Kids database, and an enterprise Rails CMS serving 300+ sites.", "portfolio.html"),
    "consulting": ("Services — Tim Gutowski",
                   "Consulting services from Tim Gutowski: WordPress builds, migrations and rescues; advocacy and data tools; custom Rails/React applications; CMS and publishing help, including SEO, GEO and accessibility; integrations, automation and AI support; hosting and infrastructure. Project, ongoing, and extra-capacity engagements.", "consulting.html"),
    "about": ("About — Tim Gutowski",
              "Tim Gutowski is a software and technology consultant based in Evanston, Illinois, with a Masters in Computer Science from the University of Chicago and a writer’s sensibility for explaining why software works — not just how.", "about.html"),
    "contact": ("Contact — Tim Gutowski",
                "Tell Tim Gutowski what you’re working on: custom applications, WordPress builds and rescues, integrations, and hosting for organizations big and small. Based in Evanston, Illinois.", "contact.html"),
    "resume": ("Resume — Tim Gutowski",
               "Resume of Tim Gutowski: Director of Development at a Chicago agency, full-stack engineer (Ruby on Rails, React, AWS, WordPress), with prior roles at the University of Chicago, Classified Ventures (cars.com), and Ignite Sports Media.", "resume.html"),
    "tg-software": ("TG Software and Technology, LLC — Tim Gutowski",
                    "TG Software and Technology, LLC is the Evanston, Illinois company through which Tim Gutowski provides software development and technology consulting: custom applications, WordPress, accessibility, integrations, and hosting.", "tg-software.html"),
    "404": ("Page not found — Tim Gutowski", "That page isn’t here. Try the home page, services, or recent work.", None),
}


def head(name, base):
    title, desc, canon = META[name]
    t, d = e(title), e(desc)
    social = ""
    if canon is not None:
        url = SITE + canon
        social = f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tim Gutowski">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">'''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{GA}
<script src="{base}js/analytics.js" defer></script>
<title>{t}</title>
<meta name="description" content="{d}">
{social}
<meta name="theme-color" content="#3B5BA9">
<link rel="icon" href="{base}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{base}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
<link rel="stylesheet" href="{base}css/site.css">
<script src="{base}js/rail.js" defer></script>
'''


def form_html():
    o = lambda vals: '<option value="">Choose one</option>' + "".join(f"<option>{e(v)}</option>" for v in vals)
    return f'''<form class="form-card" id="contact-form" action="https://script.google.com/macros/s/AKfycbysSBIo3UI6KEdC-YHpZl_wJewvVX5D9zPyAp8HVhVDGC_uERWxh2wqOhWhP5R98hnB/exec" method="POST" novalidate>
<div class="f-row"><div><label for="name">Name <span aria-hidden="true">*</span></label><input id="name" name="name" type="text" autocomplete="name" required maxlength="120"></div>
<div><label for="email">Email <span aria-hidden="true">*</span></label><input id="email" name="email" type="email" autocomplete="email" required maxlength="200"></div></div>
<div><label for="organization">Organization</label><input id="organization" name="organization" type="text" autocomplete="organization" maxlength="200"></div>
<div class="f-row f-3"><div><label for="help">Help with</label><select id="help" name="help">{o(HELP)}</select></div>
<div><label for="budget">Budget</label><select id="budget" name="budget">{o(BUDGET)}</select></div>
<div><label for="timeline">Timeline</label><select id="timeline" name="timeline">{o(TIMELINE)}</select></div></div>
<div><label for="message">What are you working on? <span aria-hidden="true">*</span></label><textarea id="message" name="message" required maxlength="5000" placeholder="The problem, the systems you have now, and what a good outcome looks like."></textarea></div>
<div class="hidden" aria-hidden="true"><label for="website">Leave this empty</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="started" value=""><input type="hidden" name="page" value="">
<div class="f-send"><button type="submit" class="btn-send"><span>Send</span></button><p class="f-note">{e(FORM_NOTE)}</p></div>
<p id="form-status" class="f-status" role="status" aria-live="polite"></p>
</form>
<div id="form-thanks" class="form-card hidden" tabindex="-1"><h2>Thanks, message sent.</h2><p>I&rsquo;ll get back to you within a business day. In the meantime, here&rsquo;s some <a href="portfolio.html">recent work</a>.</p></div>
<script src="js/contact.js" defer></script>'''


pages.form_html = form_html  # consult_pages() looks this up at call time


def fix(html, base=""):
    html = html.replace("<blockquote>", '<p class="bq">').replace("</blockquote>", "</p>")
    html = html.replace("../../img/", base + "img/").replace(" data-keep", "")
    html = re.sub(r'href="work\.html(#[^"]*)?"', lambda m: f'href="portfolio.html{m.group(1) or ""}"', html)
    html = re.sub(r'href="services\.html"', 'href="consulting.html"', html)
    if base:  # 404 is served at any depth: make site links root-relative
        html = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)([^"]+)"', lambda m: f'{m.group(1)}="/{m.group(2)}"', html)
        html = html.replace('href="/index.html"', 'href="/"')
    return html


def page(name, body):
    base = "/" if name == "404" else ""
    return head(name, base) + '</head>\n<body>\n<a class="skip" href="#main">Skip to content</a>\n' + fix(body, base) + "\n</body>\n</html>\n"


def site_css(css, inner_css):
    pal = PALETTES["classic"]
    root_vars = ":root{" + ";".join(f"--{k}:{v}" for k, v in pal.items() if k != "label") + "}"
    k, label, fam, wt, tr = HEAD_FONTS[0]
    font_vars = f":root{{--font-head:{fam};--head-weight:{wt};--head-tracking:{tr}}}"
    base = re.sub(r"/\* Palette switcher.*?@media print\{\.pal\{display:none\}\}\n", "", BASE_CSS, flags=re.S)
    css = css.replace(".outcome blockquote", ".outcome .bq")
    extra = """
/* Production additions */
.hidden{display:none!important}
.f-status{margin:0;font-size:15px;color:var(--muted)}.f-status:empty{display:none}.f-status.err{color:#B42318}.f-status a{color:var(--primary);font-weight:600}
.form-card input:focus-visible,.form-card select:focus-visible,.form-card textarea:focus-visible{outline:3px solid var(--primary);outline-offset:1px;border-color:var(--primary)}
.btn-send:disabled{opacity:.6;cursor:wait}
#form-thanks h2{font-size:28px;margin:0}#form-thanks p{margin:0;color:var(--muted)}#form-thanks a{color:var(--primary);font-weight:600}
"""
    return ("/* timgutowski.com — generated by design-options/_src/build_site.py. Edit the generator, not this file. */\n"
            + root_vars + "\n" + font_vars + "\n" + base + "\n/* Consultancy */\n" + css.strip() + "\n/* Inner pages */\n" + inner_css.strip() + "\n" + extra)


def w(path, text):
    p = os.path.join(root, path)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w").write(text)
    print("wrote", path)


css, home, work = consult()
inner_css, inner = pages.consult_pages()
w("css/site.css", site_css(css, inner_css))
w("js/rail.js", RAIL_JS)
w("index.html", page("index", home))
w("portfolio.html", page("portfolio", work))
for src, dst in [("services", "consulting"), ("about", "about"), ("contact", "contact"), ("resume", "resume"), ("company", "tg-software"), ("404", "404")]:
    w(f"{dst}.html", page(dst, inner[src][1]))
