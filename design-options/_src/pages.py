"""Inner pages (Services, About, Contact, Resume, 404) for the two remaining design options.
Content comes from the live site's consulting/about/contact/resume/404 pages (11/25)."""
from options import header, footer, footer_cs, credits, CREDIT_CODE, CREDIT_MKE, CREDIT_TYPE
from shared import e, EMAIL, LINKEDIN, subnav

BRAND = '<i>TG</i>Tim Gutowski'

from consultancy_copy import *  # noqa: F401,F403  (all page copy)

# ------------------------------------------------------------------ shared markup (styled per option)
def svc_items():
    return "".join(f'<article class="svc-item"><div><h3>{e(t)}</h3><p>{e(d)}</p></div><ul>{"".join(f"<li>{e(b)}</li>" for b in bl)}</ul></article>'
                   for t, d, bl in SVC)


def tools_html():
    return "".join(f'<div class="tool-g"><h3>{e(g)}</h3><ul class="chips">' +
                   "".join(f'<li{" class=on" if on else ""}>{e(t)}</li>' for t, on in items) + "</ul></div>" for g, items in TOOLS)


def tools_rows():
    """Plain spec-sheet rows: group name, then the tools as text, most-used first."""
    rows = ""
    for g, items in TOOLS:
        ordered = [t for t, on in items if on] + [t for t, on in items if not on]
        rows += f'<div class="spec-row"><dt>{e(g)}</dt><dd>{e(", ".join(ordered))}</dd></div>'
    return f'<dl class="spec">{rows}</dl>'


def chip_key():
    return '<p class="key"><span class="chip-demo on">Filled</span> tools I work with most often; <span class="chip-demo">outlined</span> ones I know well enough to ship with.</p>'


def opts(name, values):
    return f'<option value="">Choose one</option>' + "".join(f'<option>{e(v)}</option>' for v in values)


def form_html():
    return f'''<form class="form-card" id="preview-form" novalidate>
<div class="f-row"><div><label for="f-name">Name <span aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-email">Email <span aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div></div>
<div><label for="f-org">Organization</label><input id="f-org" name="organization" autocomplete="organization"></div>
<div class="f-row f-3"><div><label for="f-help">Help with</label><select id="f-help" name="help">{opts("help", HELP)}</select></div>
<div><label for="f-budget">Budget</label><select id="f-budget" name="budget">{opts("budget", BUDGET)}</select></div>
<div><label for="f-time">Timeline</label><select id="f-time" name="timeline">{opts("timeline", TIMELINE)}</select></div></div>
<div><label for="f-msg">What are you working on? <span aria-hidden="true">*</span></label><textarea id="f-msg" name="message" required></textarea></div>
<div class="f-send"><button type="submit" class="btn-send">Send</button><p class="f-note" id="f-status" role="status">{e(FORM_NOTE)}</p></div>
</form>
<script>document.getElementById('preview-form').addEventListener('submit',function(ev){{ev.preventDefault();document.getElementById('f-status').innerHTML='Design preview only: nothing was sent. Use the <a href="../../contact.html">live contact form</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.'}});</script>'''


def offsite(text):
    """Escape text, then turn [label](https://...) into offsite links that open in a new tab."""
    import re as _r
    from shared import ext_link
    return _r.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", lambda m: ext_link(m.group(2), m.group(1)), e(text))


def direct_html():
    out = ""
    for label, text, href in CONTACT_DIRECT:
        val = f'<a href="{e(href)}">{e(text)}</a>' if href else e(text)
        out += f"<div><dt>{e(label)}</dt><dd>{val}</dd></div>"
    return out


def company_details_html():
    out = ""
    for label, text, href in COMPANY_DETAILS:
        val = f'<a href="{e(href)}">{e(text)}</a>' if href else e(text)
        out += f'<div class="spec-row"><dt>{e(label)}</dt><dd>{val}</dd></div>'
    return out


def jobs_html():
    return "".join(f'<article class="job"><p class="when">{e(w)}</p><div><h3>{e(t)}</h3><p class="where">{e(where)}</p><ul>{"".join(f"<li>{e(b)}</li>" for b in bl)}</ul></div></article>'
                   for t, w, where, bl in JOBS)


def edu_html():
    return "".join(f'<li><b>{e(d)}</b><span>{e(s)} · {e(y)}</span></li>' for d, s, y in RESUME_EDU)


# ------------------------------------------------------------------ Bold Studio
STUDIO_CSS = """
.pagehead p a{color:inherit}
.lede{font-size:21px;max-width:42em;margin:0 0 48px}
.svc-items{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.svc-item{background:var(--surface);border:2px solid var(--ink);border-radius:24px;padding:32px;transition:transform .2s,box-shadow .2s}
.svc-item:hover{transform:translate(-4px,-4px);box-shadow:8px 8px 0 var(--ink)}
.svc-item:last-child:nth-child(odd){grid-column:1/-1}
.svc-item h3{font-size:30px;margin-bottom:10px}.svc-item p{color:var(--muted);margin:0 0 16px}
.svc-item ul{margin:0;padding-left:20px}.svc-item li{margin:6px 0}
.tools{display:grid;grid-template-columns:repeat(3,1fr);gap:32px 40px}
.tool-g h3{font-size:24px;margin-bottom:12px}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chips li,.chip-demo{font-size:14px;font-weight:700;padding:6px 13px;border-radius:999px;border:2px solid var(--primary);color:var(--primary);background:var(--surface)}
.chips li.on,.chip-demo.on{background:var(--primary);color:var(--onprimary)}
.key{color:var(--muted);margin:-24px 0 40px;line-height:2.2}
.fit{margin:48px 0 0;color:var(--deepmuted);max-width:48em;font-size:19px}
.about-g{display:grid;grid-template-columns:1.5fr 1fr;gap:64px;align-items:start}
.about-g .tx p{font-size:20px;margin:0 0 22px}.about-g .tx p:first-child{font:800 30px/1.2 Archivo,sans-serif;letter-spacing:-.01em}
.side{background:var(--tint);border-radius:24px;padding:32px;display:grid;gap:24px}
.side h2{font-size:28px;margin:0 0 10px}.side ul{list-style:none;margin:0;padding:0}.side li{padding:8px 0;border-bottom:1px solid var(--line)}
.side li b{display:block}.side p{margin:0}
.avatar{display:flex;align-items:center;gap:16px}.avatar img{width:76px;height:76px;border-radius:50%;object-fit:cover;border:3px solid var(--accent)}
.contact-g{display:grid;grid-template-columns:1fr 1.25fr;gap:64px;align-items:start}
.next{list-style:none;margin:0 0 32px;padding:0;counter-reset:n}
.next li{counter-increment:n;display:grid;grid-template-columns:72px 1fr;gap:16px;align-items:start;padding:18px 0;border-bottom:2px solid var(--ink);font-size:19px}
.next li::before{content:"0" counter(n);font:900 44px/.9 Archivo,sans-serif;color:var(--primary)}
.form-card{background:var(--surface);border:2px solid var(--ink);border-radius:24px;padding:32px;display:grid;gap:20px;box-shadow:8px 8px 0 var(--ink)}
.f-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}.f-3{grid-template-columns:repeat(3,1fr)}
.form-card label{display:block;font-weight:700;font-size:15px;margin-bottom:6px}.form-card label span{color:var(--primary)}
.form-card input,.form-card select,.form-card textarea{width:100%;font:inherit;font-size:17px;padding:12px 14px;border:2px solid var(--ink);border-radius:14px;background:var(--bg);color:var(--ink)}
.form-card textarea{min-height:170px;resize:vertical}
.f-send{display:flex;align-items:center;gap:20px;flex-wrap:wrap}.f-note{margin:0;color:var(--muted);font-size:15px}
.btn-send{background:var(--accent);color:var(--onaccent);border:0;border-radius:999px;padding:16px 34px;font:700 17px Inter,sans-serif;cursor:pointer}
.jobs{display:grid;gap:20px}
.job{display:grid;grid-template-columns:200px 1fr;gap:32px;background:var(--surface);border:2px solid var(--ink);border-radius:24px;padding:32px}
.job .when{margin:0;font:800 20px/1.2 Archivo,sans-serif;color:var(--primary)}
.job h3{font-size:32px}.job .where{color:var(--muted);margin:6px 0 14px}.job ul{margin:0;padding-left:20px}.job li{margin:6px 0}
.edu{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.edu li{background:var(--tint);border-radius:24px;padding:28px}.edu b{display:block;font:800 24px Archivo,sans-serif;margin-bottom:6px}.edu span{color:var(--muted)}
.nf{min-height:100vh;display:flex;align-items:center}
.nf .code{font:900 clamp(120px,22vw,280px)/.8 Archivo,sans-serif;color:var(--accent);margin:0 0 24px}
.nf-links{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
@media (max-width:860px){.svc-items,.tools,.about-g,.contact-g,.f-row,.f-3,.job,.edu{grid-template-columns:1fr}.svc-item:last-child:nth-child(odd){grid-column:auto}.job{gap:8px;padding:24px}.about-g,.contact-g{gap:40px}.form-card{padding:24px;box-shadow:6px 6px 0 var(--ink)}.key{margin-top:-12px}}
"""


def studio_pages():
    H = lambda active: header("st", active, BRAND)
    F = footer("st", credits(CREDIT_CODE))
    def head(h1, p, img="code-editor.jpg", w=2000, h=1333):
        return f'<section class="pagehead on-primary"><div class="bg"><img src="../../img/{img}" alt="" width="{w}" height="{h}"></div><div class="wrap"><h1>{h1}</h1><p>{p}</p></div></section>'
    def cta(h2, id_):
        return f'<section class="cta" aria-labelledby="{id_}"><div class="wrap"><div class="cta-box"><h2 id="{id_}">{h2}</h2><div><p>{e(CTA_P)}</p><div class="btns" style="justify-content:flex-start"><a class="btn p" href="contact.html">Start a project</a><a class="btn o" href="mailto:{EMAIL}">Email me</a></div></div></div></div></section>'
    services = H("Services") + f'''
<main id="main">{head("Services.", e(SVC_INTRO))}
<section class="sec" aria-labelledby="sv1"><div class="wrap"><div class="sec-h"><h2 id="sv1">What I build</h2></div><div class="svc-items">{svc_items()}</div></div></section>
<section class="sec" style="padding-top:0" aria-labelledby="sv2"><div class="wrap"><div class="sec-h"><h2 id="sv2">The toolbox</h2></div>{chip_key()}<div class="tools">{tools_html()}</div></div></section>
<section class="sec deep on-deep" aria-labelledby="sv3"><div class="wrap"><div class="sec-h"><h2 id="sv3">Ways to engage</h2></div>
<ol class="steps">{"".join(f"<li><b>0{i+1}</b><h3>{e(t)}</h3><p>{e(d)}</p></li>" for i, (t, d) in enumerate(ENGAGE))}</ol><p class="fit">{e(FIT)}</p></div></section>
{cta("Tell me about your project.", "sv4")}</main>''' + F
    about = H("About") + f'''
<main id="main">{head("About Tim.", "Developer, former editor, and the person you'll actually work with.", "portfolio-hero.jpg", 1788, 775)}
<section class="sec"><div class="wrap about-g"><div class="tx">{"".join(f"<p>{e(p)}</p>" for p in ABOUT)}</div>
<aside class="side" aria-label="Quick facts"><div class="avatar"><img src="../../img/headshot.jpeg" alt="Tim Gutowski" width="76" height="82"><div><b>Tim Gutowski</b><p>{e(LOCATION)}</p></div></div>
<div><h2>Education</h2><ul>{"".join(f"<li><b>{e(d)}</b>{e(s)}</li>" for d, s in EDUCATION)}</ul></div>
<div><h2>The formal version</h2><p>Full work history, skills, and qualifications, in resume form.</p><p style="margin-top:14px"><a class="more" href="resume.html">View resume</a></p></div></aside></div></section>
{cta("Get in touch.", "ab2")}</main>''' + F
    contact = H("") + f'''
<main id="main">{head("Start a project.", e(STUDIO_CONTACT_INTRO))}
<section class="sec"><div class="wrap contact-g"><div><h2 style="font-size:40px;margin-bottom:12px">What happens next</h2><ol class="next">{"".join(f"<li><span>{e(s)}</span></li>" for s in NEXT)}</ol>
<p>Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}">LinkedIn</a></p></div>
<div><h2 class="sr-only">Project form</h2>{form_html()}</div></div></section></main>''' + F
    resume = H("") + f'''
<main id="main">{head("Resume.", e(RESUME_SUMMARY), "portfolio-hero.jpg", 1788, 775)}
<section class="sec" aria-labelledby="rs1"><div class="wrap"><div class="sec-h"><h2 id="rs1">Experience</h2></div><div class="jobs">{jobs_html()}</div></div></section>
<section class="sec" style="padding-top:0" aria-labelledby="rs2"><div class="wrap"><div class="sec-h"><h2 id="rs2">Education</h2></div><ul class="edu">{edu_html()}</ul></div></section></main>''' + F
    notfound = H("") + f'''
<main id="main"><section class="pagehead nf on-primary"><div class="bg"><img src="../../img/code-editor.jpg" alt="" width="2000" height="1333"></div><div class="wrap">
<p class="code" aria-hidden="true">404</p><h1 style="font-size:clamp(44px,7vw,96px)">That page doesn&rsquo;t exist (anymore).</h1>
<p>The site was recently reorganized, so an old link may have brought you here. Try one of these instead:</p>
<div class="nf-links"><a class="btn y" href="index.html">Home</a><a class="btn o" href="services.html">Services</a><a class="btn o" href="work.html">Work</a><a class="btn o" href="mailto:{EMAIL}">Email Tim</a></div></div></section></main>'''
    return STUDIO_CSS, {"services": ("Services", services), "about": ("About", about), "contact": ("Start a project", contact),
                        "resume": ("Resume", resume), "404": ("Page not found", notfound)}


# ------------------------------------------------------------------ Consultancy
CONSULT_CSS = """
.lede{font-size:20px;color:var(--muted);max-width:42em;margin:0}
.sec2{padding:104px 0}.sec2 h2{font-size:clamp(34px,4vw,52px)}
.svc-items{border-top:1px solid var(--line);margin-top:40px}
.svc-item{display:grid;grid-template-columns:1fr 1.25fr;gap:56px;padding:40px 0;border-bottom:1px solid var(--line)}
.svc-item h3{font-size:30px;margin-bottom:10px}.svc-item p{color:var(--muted);margin:0}
.svc-item ul{margin:0;padding-left:20px}.svc-item li{margin:6px 0}
.spec{margin:40px 0 0;border-top:1px solid var(--line)}
.spec-row{display:grid;grid-template-columns:240px 1fr;gap:40px;padding:22px 0;border-bottom:1px solid var(--line)}
.spec dt{font:var(--head-weight) 19px/1.4 var(--font-head);letter-spacing:var(--head-tracking);color:var(--ink)}
.spec dd{margin:0;color:var(--muted);font-size:18px}
.tools{display:grid;grid-template-columns:repeat(3,1fr);gap:36px 56px;margin-top:8px}
.tool-g h3{font-size:22px;margin-bottom:12px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chips li,.chip-demo{font-size:14px;font-weight:600;padding:5px 12px;border-radius:999px;border:1px solid var(--ink);color:var(--ink)}
.chips li.on,.chip-demo.on{background:var(--primary);border-color:var(--primary);color:var(--onprimary)}
.key{color:var(--muted);margin:12px 0 40px;line-height:2.2}
.fit{margin:48px 0 0;color:var(--muted);max-width:48em}
.about-g{display:grid;grid-template-columns:1.45fr 1fr;gap:80px;align-items:start;padding:104px 0}
.about-g .tx p{margin:0 0 20px;color:var(--muted)}.about-g .tx p:first-child{font:var(--head-weight) 30px/1.3 var(--font-head);letter-spacing:var(--head-tracking);color:var(--ink)}
.side{background:var(--surface);border:1px solid var(--line);border-radius:28px;padding:36px;display:grid;gap:28px}
.side h2{font-size:24px;margin:0 0 10px}.side ul{list-style:none;margin:0;padding:0}.side li{padding:10px 0;border-bottom:1px solid var(--line);color:var(--muted)}
.side li b{display:block;color:var(--ink)}.side p{margin:0;color:var(--muted)}.side p a{color:var(--primary)}
.avatar{display:flex;align-items:center;gap:16px}.avatar img{width:76px;height:76px;border-radius:50%;object-fit:cover}.avatar b{color:var(--ink)}
.contact-g{display:grid;grid-template-columns:1fr 1.25fr;gap:80px;align-items:start;padding:104px 0}
.who{margin:8px 0 28px}.who b{font:var(--head-weight) 22px var(--font-head);letter-spacing:var(--head-tracking)}.who p{margin:2px 0 0;color:var(--muted)}
.direct{margin:0;border-top:1px solid var(--line)}.direct div{padding:22px 0;border-bottom:1px solid var(--line)}
.direct dt{font:700 13px/1.4 'Plus Jakarta Sans',sans-serif;text-transform:uppercase;letter-spacing:.14em;color:var(--muted);margin-bottom:4px}
.direct dd{margin:0;font-size:19px;color:var(--ink);overflow-wrap:anywhere}.direct a{color:var(--primary)}
.form-card{background:var(--surface);border:1px solid var(--line);border-radius:28px;padding:40px;display:grid;gap:20px;box-shadow:0 30px 60px -40px rgba(0,0,0,.35)}
.f-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}.f-3{grid-template-columns:repeat(3,1fr)}
.form-card label{display:block;font-weight:600;font-size:15px;margin-bottom:6px;color:var(--ink)}.form-card label span{color:var(--primary)}
.form-card input,.form-card select,.form-card textarea{width:100%;font:inherit;font-size:17px;padding:12px 14px;border:1px solid var(--muted);border-radius:12px;background:var(--bg);color:var(--ink)}
.form-card textarea{min-height:170px;resize:vertical}
.f-send{display:flex;align-items:center;gap:20px;flex-wrap:wrap}.f-note{margin:0;color:var(--muted);font-size:15px}
.btn-send{background:var(--primary);color:var(--onprimary);border:0;border-radius:999px;padding:15px 32px;font:700 16px 'Plus Jakarta Sans',sans-serif;cursor:pointer}
.jobs{border-top:1px solid var(--line);margin-top:40px}
.job{display:grid;grid-template-columns:200px 1fr;gap:48px;padding:40px 0;border-bottom:1px solid var(--line)}
.job .when{margin:6px 0 0;font:700 13px/1.4 'Plus Jakarta Sans',sans-serif;text-transform:uppercase;letter-spacing:.14em;color:var(--primary)}
.job h3{font-size:30px}.job .where{color:var(--muted);margin:6px 0 14px}.job ul{margin:0;padding-left:20px}.job li{margin:6px 0}
.edu{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.edu li{background:var(--surface);border:1px solid var(--line);border-radius:24px;padding:28px}.edu b{display:block;font:var(--head-weight) 26px var(--font-head);letter-spacing:var(--head-tracking);margin-bottom:6px}.edu span{color:var(--muted)}
.subnav{margin-top:32px}.subnav ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px 28px}
.subnav a{color:var(--ondeep);font-weight:600;font-size:17px;text-decoration:underline;text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:5px}
.subnav a:hover{color:var(--accent)}
.spec dd a{color:var(--primary)}
.co-g>div>h2{font-size:clamp(30px,3vw,40px);margin-bottom:0}.co-g .side h2{margin-bottom:12px}.co-g .spec{margin-top:24px}.co-g .partner{margin:28px 0 0;color:var(--muted)}.co-g .partner a{color:var(--primary);font-weight:600}
.side .co-list li{color:var(--ink)}.side .more{margin-top:14px}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
.ph-light img{opacity:.55}.ph-light::after{opacity:1;background:linear-gradient(90deg,rgba(30,46,87,.94) 0%,rgba(30,46,87,.86) 50%,rgba(30,46,87,.2) 85%),linear-gradient(180deg,transparent 55%,var(--deep) 100%)}
@media (max-width:860px){.ph-light::after{background:rgba(30,46,87,.86)}}
.nf{min-height:100vh;display:flex;align-items:center;background:var(--deep);color:var(--ondeep);position:relative;overflow:hidden}
.nf img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.18;filter:grayscale(1)}
.nf .wrap{position:relative;z-index:2;padding-top:140px;padding-bottom:80px}
.nf .eb{color:var(--accent)}.nf h1{color:var(--ondeep);font-size:clamp(44px,6vw,80px);margin-bottom:20px}.nf p{color:var(--deepmuted);max-width:34em}
.nf-links{display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center;margin-top:28px}.nf-links .tl{color:var(--ondeep)}
@media (max-width:860px){.svc-item,.tools,.spec-row,.about-g,.contact-g,.f-row,.f-3,.job,.edu{grid-template-columns:1fr}.svc-item,.job{gap:12px}.spec-row{gap:4px;padding:18px 0}.about-g,.contact-g{gap:40px;padding:72px 0}.sec2{padding:72px 0}.form-card{padding:24px}}
"""


def consult_pages():
    H = lambda active: header("cs", active, BRAND)
    F = footer_cs(credits(CREDIT_CODE))
    def head(eb, h1, p, img="code-editor.jpg", w=2000, h=1333, nav=""):
        ebh = f'<p class="eb">{eb}</p>' if eb else ""
        return f'<section class="pagehead on-deep"><img src="../../img/{img}" alt="" width="{w}" height="{h}"><div class="wrap">{ebh}<h1>{h1}</h1><p>{p}</p>{nav}</div></section>'
    def final(h2, id_):
        return f'<section class="final on-deep" aria-labelledby="{id_}"><div class="wrap"><h2 id="{id_}">{h2}</h2><p>{e(CTA_P)}</p><a class="btn" href="contact.html">{e(BUTTON)}</a></div></section>'
    services = H("Services") + f'''
<main id="main">{head(e(SVC_PAGE_EYEBROW), e(SVC_PAGE_H1), e(SVC_INTRO), nav=subnav(SVC_SUBNAV)).replace('class="pagehead on-deep"', 'class="pagehead on-deep ph-light"', 1)}
<section class="sec2" id="solutions" aria-labelledby="sv1"><div class="wrap"><p class="eb">{e(SVC_LIST_EYEBROW)}</p><h2 id="sv1">{e(SVC_LIST_H2)}</h2><div class="svc-items">{svc_items()}</div></div></section>
<section class="how" id="tech-stack" aria-labelledby="sv2"><div class="wrap"><p class="eb">{e(TOOLS_EYEBROW)}</p><h2 id="sv2" style="margin-bottom:0">{e(TOOLS_H2)}</h2>{tools_rows()}</div></section>
<section class="sec2" id="ways-to-work" aria-labelledby="sv3"><div class="wrap"><p class="eb">{e(ENGAGE_EYEBROW)}</p><h2 id="sv3" style="margin-bottom:48px">{e(ENGAGE_H2)}</h2>
<div class="how" style="background:none;border:0;padding:0"><ol>{"".join(f"<li><span class='n'>0{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>" for i, (t, d) in enumerate(ENGAGE))}</ol></div><p class="fit">{e(FIT)}</p></div></section>
{final(e(SVC_FINAL_H2), "sv4")}</main>''' + F
    about = H("About") + f'''
<main id="main">{head(e(ABOUT_EYEBROW), e(ABOUT_H1), e(ABOUT_SUBHEAD), "milwaukee-skyline.jpg", 2000, 925)}
<div class="wrap"><section class="about-g" aria-label="About Tim"><div class="tx">{"".join(f"<p>{e(p)}</p>" for p in ABOUT)}</div>
<aside class="side" aria-label="Quick facts"><div class="avatar"><img src="../../img/headshot.jpeg" alt="Tim Gutowski" width="76" height="82"><div><b>Tim Gutowski</b><p>{e(LOCATION)}</p></div></div>
<div><h2>{e(ABOUT_EDUCATION_H2)}</h2><ul>{"".join(f"<li><b>{e(d)}</b>{e(s)}</li>" for d, s in EDUCATION)}</ul></div>
<div><h2>{e(ABOUT_PERSONAL_H2)}</h2><p>{offsite(ABOUT_PERSONAL)}</p></div>
<p class="resume-link"><a class="tl" href="resume.html">{e(ABOUT_RESUME_LINK)}</a></p></aside></section></div>
{final(e(ABOUT_FINAL_H2), "ab2")}</main>''' + footer_cs(credits(CREDIT_MKE))
    contact = H("") + f'''
<main id="main">{head(e(CONTACT_EYEBROW), e(CONTACT_H1), e(CONTACT_INTRO))}
<div class="wrap"><section class="contact-g" aria-label="Contact"><div><h2 class="sr-only">{e(CONTACT_DIRECT_H2)}</h2><div class="avatar who"><img src="../../img/headshot.jpeg" alt="" width="76" height="82"><div><b>Tim Gutowski</b><p>{e(CONTACT_WHO)}</p></div></div><dl class="direct">{direct_html()}</dl></div>
<div><h2 class="sr-only">Contact form</h2>{form_html()}</div></section></div></main>''' + F
    resume = H("") + f'''
<main id="main">{head(e(RESUME_EYEBROW), e(RESUME_H1), e(RESUME_SUMMARY), "portfolio-hero.jpg", 1788, 775)}
<section class="sec2" aria-labelledby="rs1"><div class="wrap"><p class="eb">{e(RESUME_JOBS_EYEBROW)}</p><h2 id="rs1">{e(RESUME_JOBS_H2)}</h2><div class="jobs">{jobs_html()}</div></div></section>
<section class="how" aria-labelledby="rs2"><div class="wrap"><p class="eb">{e(RESUME_EDU_EYEBROW)}</p><h2 id="rs2" style="margin-bottom:0">{e(RESUME_EDU_H2)}</h2><ul class="edu">{edu_html()}</ul></div></section></main>''' + F
    notfound = H("") + f'''
<main id="main"><section class="nf on-deep"><img src="../../img/code-editor.jpg" alt="" width="2000" height="1333"><div class="wrap"><p class="eb">{e(NOT_FOUND_EYEBROW)}</p>
<h1>{e(NOT_FOUND_H1)}</h1><p>{e(NOT_FOUND_P)}</p>
<div class="nf-links"><a class="btn" href="index.html">Home</a><a class="tl" href="services.html">Services</a><a class="tl" href="work.html">Work</a><a class="tl" href="mailto:{EMAIL}">Email Tim</a></div></div></section></main>'''
    company = H("") + f'''
<main id="main">{head(e(COMPANY_EYEBROW), e(COMPANY_H1), e(COMPANY_INTRO), "letterpress-type.jpg", 2000, 1333).replace('class="pagehead on-deep"', 'class="pagehead on-deep ph-light"', 1)}
<div class="wrap"><section class="about-g co-g" aria-labelledby="co1"><div><h2 id="co1">{e(COMPANY_DETAILS_H2)}</h2>
<dl class="spec">{company_details_html()}</dl>
<p class="partner">{offsite(COMPANY_PARTNER)}</p></div>
<aside class="side" aria-label="Services and work"><div><h2>{e(COMPANY_SERVICES_H2)}</h2><ul class="co-list">{"".join(f"<li>{e(x)}</li>" for x in COMPANY_SERVICES)}</ul><p class="more"><a class="tl" href="services.html">{e(COMPANY_SERVICES_LINK)}</a></p></div>
<div><h2>{e(COMPANY_WORK_H2)}</h2><p>{e(COMPANY_WORK)}</p><p class="more"><a class="tl" href="work.html#case-studies">{e(COMPANY_WORK_LINK)}</a></p></div></aside></section></div>
{final(e(COMPANY_FINAL_H2), "co2")}</main>''' + footer_cs(credits(CREDIT_TYPE))
    return CONSULT_CSS, {"services": ("Services", services), "about": ("About", about), "contact": ("Contact", contact),
                         "resume": ("Resume", resume), "404": ("Page not found", notfound),
                         "company": ("TG Software and Technology, LLC", company)}


from content import CTA_P  # noqa: E402
PAGES = {"studio": studio_pages, "consult": consult_pages}
