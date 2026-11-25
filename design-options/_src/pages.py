"""Inner pages (Services, About, Contact, Resume, 404) for the two remaining design options.
Content comes from the live site's consulting/about/contact/resume/404 pages (11/25)."""
from options import header, footer, footer_cs, credits, CREDIT_CODE
from shared import e, EMAIL, LINKEDIN

BRAND = '<i>TG</i>Tim Gutowski'

# ------------------------------------------------------------------ content
SVC_INTRO = ("I take on a limited number of engagements at a time and work with clients who need what I deliver. "
             "You get the most experienced person, me, for the duration of your project, from scope to handoff. "
             "I don't outsource work, but I do collaborate with a small network of trusted professionals if your project "
             "needs to scale up. Here's what it usually looks like.")
SVC = [
    ("WordPress builds, migrations & rescues",
     "From new custom-theme builds to moving a decade of content out of a legacy CMS, or untangling a build another vendor left behind.",
     ["Custom themes and blocks (native and ACF), Gravity Forms, Kadence, WP All Import",
      "Migrations from proprietary or third-party CMS platforms with custom scripting",
      "Custom plugin development, like the multi-step planning tool behind silica-safe.org",
      "Performance, security, and hosting cleanup (WP Engine and self-hosted)"]),
    ("Advocacy & data tools",
     "Software that turns institutional data into member and public action: my specialty for union and nonprofit clients.",
     ["Legislative scorecards tracking House and Senate votes, with IP-based geolocation",
      "Interactive maps of spending, resources, or points of interest",
      "Calculators and comparison tools (union vs. non-union wage data, benefits)",
      "Organizing toolkits that generate customized flyers, posters, and mailers"]),
    ("Custom application development",
     "Rails and React applications built to client specification and documented so your team can maintain them.",
     ["Ruby on Rails back ends with React front ends, MySQL/Postgres, Docker",
      "Internal tools: project-request systems, tracking databases, admin dashboards",
      "E-learning and certification modules, including for federal agency compliance",
      "Enterprise experience: I designed a Rails CMS that has served 300+ sites and 1,500+ editors"]),
    ("AWS infrastructure & cost optimization",
     "More than a decade running production AWS for a portfolio of client sites. I can set yours up right or make it cheaper.",
     ["EC2, RDS, S3, CloudFront, ELB, Route 53, IAM, CloudWatch",
      "Architecture review and security hardening",
      "Cost optimization, including reserved-instance planning for compute and database",
      "SSL management and deployment pipelines"]),
    ("API integrations, automation & AI",
     "Connecting the tools you already use so staff stop doing machine work by hand.",
     ["eCRM sync: Action Network, EveryAction, Mailchimp, supporter data and campaign actions",
      "Workflow automation with the Asana and Harvest APIs; OAuth flows and webhooks",
      "Social media integrations and content syndication",
      "Well-scoped AI/LLM features: drafting, classification, and process automation"]),
]
TOOLS = [  # (group, [(tool, used_most_often)])
    ("Front end", [("JavaScript", 1), ("React", 1), ("HTML/CSS/SASS", 1), ("Tailwind", 1), ("TypeScript", 0), ("Bootstrap", 0), ("Shopify", 0)]),
    ("Back end", [("Ruby on Rails", 1), ("PHP", 1), ("REST APIs", 1), ("MySQL/SQL", 1), ("Node.js", 0), ("Firebase/NoSQL", 0)]),
    ("CMS", [("WordPress", 1), ("ACF", 1), ("Custom Rails CMS", 1)]),
    ("Cloud & DevOps", [("AWS (EC2, RDS, S3, CloudFront)", 1), ("WP Engine", 1), ("Unix/CLI", 1), ("Docker", 1), ("nginx", 1), ("Apache", 0), ("Azure", 0), ("Vercel", 0)]),
    ("CRM & outreach", [("Action Network", 1), ("Mailchimp", 1), ("EveryAction", 0), ("HubSpot", 1), ("Salesforce", 0)]),
    ("Tools & methods", [("Git/GitHub", 1), ("Agile/Scrum", 1), ("Asana", 1), ("Claude & AI tooling", 1), ("Trello", 0), ("Zapier", 0)]),
]
ENGAGE = [
    ("Project", "A discrete build with a written scope, typically 1–3 months. Best for a defined tool, site, or migration."),
    ("Ongoing", "A standing monthly engagement for organizations that need an experienced developer in their corner without a full-time hire."),
    ("Team extension", "Extra capacity for agencies: your brand, your PM process, my code. I do this today for several agency partners: scope it, hand it off, get it back."),
]
FIT = ("A good fit: small development and design teams (I can recommend trusted partners when you need more hands), clear stakeholders, "
       "and work in the WordPress, Rails/React, or AWS worlds. If your project isn't a fit, I'll say so and point you to someone better.")

ABOUT = [
    "Hey, I'm Tim. I'm solutions-oriented and don't dwell in process just for the sake of it. That keeps me nimble, focused on delivering your goals, and (I'm told) a generally good guy to work with.",
    "I came to online technology as a writer. As a journalism major at the University of Illinois, I started on the editorial side, running online coverage for sports properties, and kept gravitating toward the technical staff, helping figure out solutions alongside the developers. Eventually I made it official: while working full-time I earned a master's in computer science at the University of Chicago and switched careers for good.",
    "Since then I've built site features for cars.com, managed the University of Chicago's central web presence, and spent nearly two decades at a Chicago design and development agency, where I rose from web developer to Director of Development, overseeing planning, budgets, and production of websites and custom applications for political campaigns, unions, and nonprofits.",
    "Today I work independently, consulting for organizations directly and extending the teams of agencies I've partnered with for years. I still bring a writer's sensibility to technical work: I want to know why something works, not just how, and I can explain it to your board as clearly as to your developers.",
]
EDUCATION = [("M.S., Computer Science", "University of Chicago"), ("B.S., Journalism", "University of Illinois, Urbana-Champaign")]

CONTACT_INTRO = ("Tell me what you're trying to build, fix, or replace. I'll tell you honestly whether I'm the right person for it, "
                 "and if I'm not, I'll point you to someone in my network who is.")
NEXT = ["I reply within a business day or two, usually with a few questions.",
        "A short call to understand the problem, your current systems, and what success looks like.",
        "A written scope with real estimates."]
HELP = ["New website or redesign", "WordPress rescue or migration", "Custom application or data tool", "Integrations & automation",
        "AWS & infrastructure", "Ongoing support", "Extra capacity for my agency", "Something else"]
BUDGET = ["Not sure yet", "Under $5,000", "$5,000–$15,000", "$15,000–$50,000", "$50,000+"]
TIMELINE = ["As soon as possible", "Within 1–3 months", "3–6 months", "Just exploring"]

RESUME_SUMMARY = ("Experienced full-stack software engineer with strategic expertise leading and managing technical teams across industries "
                  "(education, sports, politics). I create custom SaaS applications using Ruby on Rails, React, AWS, SQL, WordPress, and more, "
                  "and I'm accomplished at cultivating client relationships, managing teams, and building online products.")
JOBS = [
    ("Independent Consultant", "2025 – present", "Software & Technology Consulting · Chicago, IL · full-time since October 2026", [
        "Rebuilt AFSCME's legislative scorecard for the 2025–2026 edition (launched July 2026), and migrated and maintain the union's member organizing Toolkit on new AWS infrastructure.",
        "Technical partner to Crysp, a Chicago design studio: I lead development, hosting, and content migration on its WordPress projects for nonprofits, unions, research organizations, and public agencies.",
        "Built Silica-Safe.org for CPWR with Crysp: a WordPress site with user registration and a custom multi-step planning tool that generates job-specific safety plans users save, export to PDF, or email.",
        "Provide development, hosting, data, and migration support for agency partners including Trilogy Interactive and Mammen Group, from campaign site launches to quarterly data updates."]),
    ("Director of Digital Strategy", "Jan. – Oct. 2026", "Pathfinders · South Bend, IN (remote)", [
        "Led digital strategy, products, and client engagements for a mid-sized advertising and marketing agency serving B2B and B2C clients.",
        "Technical lead for the agency's AI implementation initiative, driving adoption of AI tools to improve operational efficiency, accelerate creative development, streamline engineering workflows, and strengthen quality assurance.",
        "Managed two engineers and oversaw freelance development resources."]),
    ("Director of Development", "2008 – 2025", "Trilogy Interactive · Chicago, IL", [
        "Oversaw planning, budgeting, and production of websites and custom applications for political campaigns and non-profits, working closely with stakeholders and internal teams to design, build, and maintain scalable solutions.",
        "Developed an enterprise Ruby on Rails CMS product hosting 125+ client websites serving 1MM+ pages monthly.",
        "Oversaw budgets up to $500K and coordinated resources to deliver SaaS applications using Rails, React, SQL, Node, AWS, Docker, and GitHub.",
        "Engineered RESTful API tools with Asana to boost design team efficiency and improve client delivery times.",
        "Managed security and technical standards to ensure uptime and protect client data.",
        "Created tools to migrate client websites to WordPress with industry-standard plugins and custom scripting.",
        "Served as a certified governmental subcontractor developing applications for federal agencies under strict compliance standards."]),
    ("Manager of Information Services", "2005 – 2008", "University of Chicago · Chicago, IL", [
        "Managed the web presence and related IT initiatives for the University's central communications unit.",
        "Designed and implemented LAMP-stack web applications (PHP, MySQL, Apache) and managed Mac OS servers.",
        "Collaborated with central administration, faculty, and staff to deliver web applications raising the University's public profile."]),
    ("Senior Producer", "2004 – 2005", "Classified Ventures · Chicago, IL", [
        "Defined and managed a portfolio of website products for cars.com, a major automotive consumer site.",
        "Developed and implemented channel and site branding solutions while managing freelance editorial staff."]),
    ("Managing Editor", "1999 – 2004", "Sportvision / Ignite Sports Media · Chicago, IL", [
        "Led a 10-person online editorial team, spearheading daily editorial and production budgets for breaking news coverage.",
        "Led production and maintenance of dozens of dynamic websites for NFL, MLB, NHL, and MLS teams.",
        "Spearheaded a syndicated sports portal for clients including the Washington Post, FOX Sports, and Britannica.com."]),
]
RESUME_EDU = [("Master's in Computer Science", "University of Chicago", "2007–2008"),
              ("B.S. in Journalism", "University of Illinois, Urbana-Champaign", "1990–1994")]

# ------------------------------------------------------------------ shared markup (styled per option)
def svc_items():
    return "".join(f'<article class="svc-item"><div><h3>{e(t)}</h3><p>{e(d)}</p></div><ul>{"".join(f"<li>{e(b)}</li>" for b in bl)}</ul></article>'
                   for t, d, bl in SVC)


def tools_html():
    return "".join(f'<div class="tool-g"><h3>{e(g)}</h3><ul class="chips">' +
                   "".join(f'<li{" class=on" if on else ""}>{e(t)}</li>' for t, on in items) + "</ul></div>" for g, items in TOOLS)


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
<div class="f-send"><button type="submit" class="btn-send">Send</button><p class="f-note" id="f-status" role="status">Goes straight to my inbox. No mailing lists.</p></div>
</form>
<script>document.getElementById('preview-form').addEventListener('submit',function(ev){{ev.preventDefault();document.getElementById('f-status').innerHTML='Design preview only: nothing was sent. Use the <a href="../../contact.html">live contact form</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.'}});</script>'''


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
<aside class="side" aria-label="Quick facts"><div class="avatar"><img src="../../img/headshot.jpeg" alt="Tim Gutowski" width="76" height="82"><div><b>Tim Gutowski</b><p>Chicago, IL</p></div></div>
<div><h2>Education</h2><ul>{"".join(f"<li><b>{e(d)}</b>{e(s)}</li>" for d, s in EDUCATION)}</ul></div>
<div><h2>The formal version</h2><p>Full work history, skills, and qualifications, in resume form.</p><p style="margin-top:14px"><a class="more" href="resume.html">View resume</a></p></div></aside></div></section>
{cta("Get in touch.", "ab2")}</main>''' + F
    contact = H("") + f'''
<main id="main">{head("Start a project.", e(CONTACT_INTRO))}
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
.tools{display:grid;grid-template-columns:repeat(3,1fr);gap:36px 56px;margin-top:8px}
.tool-g h3{font-size:22px;margin-bottom:12px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chips li,.chip-demo{font-size:14px;font-weight:600;padding:5px 12px;border-radius:999px;border:1px solid var(--ink);color:var(--ink)}
.chips li.on,.chip-demo.on{background:var(--primary);border-color:var(--primary);color:var(--onprimary)}
.key{color:var(--muted);margin:12px 0 40px;line-height:2.2}
.fit{margin:48px 0 0;color:var(--muted);max-width:48em}
.about-g{display:grid;grid-template-columns:1.45fr 1fr;gap:80px;align-items:start;padding:104px 0}
.about-g .tx p{margin:0 0 20px;color:var(--muted)}.about-g .tx p:first-child{font:400 30px/1.3 'DM Serif Display',serif;color:var(--ink)}
.side{background:var(--surface);border:1px solid var(--line);border-radius:28px;padding:36px;display:grid;gap:28px}
.side h2{font-size:24px;margin:0 0 10px}.side ul{list-style:none;margin:0;padding:0}.side li{padding:10px 0;border-bottom:1px solid var(--line);color:var(--muted)}
.side li b{display:block;color:var(--ink)}.side p{margin:0;color:var(--muted)}
.avatar{display:flex;align-items:center;gap:16px}.avatar img{width:76px;height:76px;border-radius:50%;object-fit:cover}.avatar b{color:var(--ink)}
.contact-g{display:grid;grid-template-columns:1fr 1.25fr;gap:80px;align-items:start;padding:104px 0}
.next{list-style:none;margin:0 0 32px;padding:0;counter-reset:n}
.next li{counter-increment:n;padding:20px 0;border-top:1px solid var(--ink);color:var(--muted)}
.next li::before{content:"0" counter(n);display:block;font:700 14px 'Plus Jakarta Sans',sans-serif;letter-spacing:.12em;color:var(--primary);margin-bottom:6px}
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
.edu li{background:var(--surface);border:1px solid var(--line);border-radius:24px;padding:28px}.edu b{display:block;font:400 26px 'DM Serif Display',serif;margin-bottom:6px}.edu span{color:var(--muted)}
.nf{min-height:100vh;display:flex;align-items:center;background:var(--deep);color:var(--ondeep);position:relative;overflow:hidden}
.nf img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.18;filter:grayscale(1)}
.nf .wrap{position:relative;z-index:2;padding-top:140px;padding-bottom:80px}
.nf .eb{color:var(--accent)}.nf h1{color:var(--ondeep);font-size:clamp(44px,6vw,80px);margin-bottom:20px}.nf p{color:var(--deepmuted);max-width:34em}
.nf-links{display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center;margin-top:28px}.nf-links .tl{color:var(--ondeep)}
@media (max-width:860px){.svc-item,.tools,.about-g,.contact-g,.f-row,.f-3,.job,.edu{grid-template-columns:1fr}.svc-item,.job{gap:12px}.about-g,.contact-g{gap:40px;padding:72px 0}.sec2{padding:72px 0}.form-card{padding:24px}}
"""


def consult_pages():
    H = lambda active: header("cs", active, BRAND)
    F = footer_cs(credits(CREDIT_CODE))
    def head(eb, h1, p, img="code-editor.jpg", w=2000, h=1333):
        return f'<section class="pagehead on-deep"><img src="../../img/{img}" alt="" width="{w}" height="{h}"><div class="wrap"><p class="eb">{eb}</p><h1>{h1}</h1><p>{p}</p></div></section>'
    def final(h2, id_):
        return f'<section class="final on-deep" aria-labelledby="{id_}"><div class="wrap"><h2 id="{id_}">{h2}</h2><p>{e(CTA_P)}</p><a class="btn" href="contact.html">Get started</a></div></section>'
    services = H("Services") + f'''
<main id="main">{head("Services", "How I can help", e(SVC_INTRO))}
<section class="sec2" aria-labelledby="sv1"><div class="wrap"><p class="eb">What I build</p><h2 id="sv1">Five kinds of work</h2><div class="svc-items">{svc_items()}</div></div></section>
<section class="how" aria-labelledby="sv2"><div class="wrap"><p class="eb">The toolbox</p><h2 id="sv2" style="margin-bottom:0">Tools I work with</h2>{chip_key()}<div class="tools">{tools_html()}</div></div></section>
<section class="sec2" aria-labelledby="sv3"><div class="wrap"><p class="eb">Ways to engage</p><h2 id="sv3" style="margin-bottom:48px">Three ways to work together</h2>
<div class="how" style="background:none;border:0;padding:0"><ol>{"".join(f"<li><span class='n'>0{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>" for i, (t, d) in enumerate(ENGAGE))}</ol></div><p class="fit">{e(FIT)}</p></div></section>
{final("Tell me about your project.", "sv4")}</main>''' + F
    about = H("About") + f'''
<main id="main">{head("About", "About Tim", "Developer, former editor, and the person you'll actually work with.", "portfolio-hero.jpg", 1788, 775)}
<div class="wrap"><section class="about-g" aria-label="About Tim"><div class="tx">{"".join(f"<p>{e(p)}</p>" for p in ABOUT)}</div>
<aside class="side" aria-label="Quick facts"><div class="avatar"><img src="../../img/headshot.jpeg" alt="Tim Gutowski" width="76" height="82"><div><b>Tim Gutowski</b><p>Chicago, IL</p></div></div>
<div><h2>Education</h2><ul>{"".join(f"<li><b>{e(d)}</b>{e(s)}</li>" for d, s in EDUCATION)}</ul></div>
<div><h2>The formal version</h2><p>Full work history, skills, and qualifications, in resume form.</p><p style="margin-top:14px"><a class="tl" href="resume.html">View resume</a></p></div></aside></section></div>
{final("Get in touch.", "ab2")}</main>''' + F
    contact = H("") + f'''
<main id="main">{head("Contact", "Start a project", e(CONTACT_INTRO))}
<div class="wrap"><section class="contact-g" aria-label="Contact"><div><p class="eb">What happens next</p><h2 style="font-size:clamp(30px,3.4vw,42px);margin-bottom:24px">From first note to a written scope</h2><ol class="next">{"".join(f"<li>{e(s)}</li>" for s in NEXT)}</ol>
<p style="color:var(--muted)">Prefer email? <a class="tl" href="mailto:{EMAIL}">{EMAIL}</a> · <a class="tl" href="{LINKEDIN}">LinkedIn</a></p></div>
<div><h2 class="sr-only">Project form</h2>{form_html()}</div></section></div></main>''' + F
    resume = H("") + f'''
<main id="main">{head("Resume", "Tim Gutowski", e(RESUME_SUMMARY), "portfolio-hero.jpg", 1788, 775)}
<section class="sec2" aria-labelledby="rs1"><div class="wrap"><p class="eb">Experience</p><h2 id="rs1">Work history</h2><div class="jobs">{jobs_html()}</div></div></section>
<section class="how" aria-labelledby="rs2"><div class="wrap"><p class="eb">Education</p><h2 id="rs2" style="margin-bottom:0">Degrees</h2><ul class="edu">{edu_html()}</ul></div></section></main>''' + F
    notfound = H("") + f'''
<main id="main"><section class="nf on-deep"><img src="../../img/code-editor.jpg" alt="" width="2000" height="1333"><div class="wrap"><p class="eb">404 · Page not found</p>
<h1>That page doesn&rsquo;t exist (anymore).</h1><p>The site was recently reorganized, so an old link may have brought you here. Try one of these instead:</p>
<div class="nf-links"><a class="btn" href="index.html">Home</a><a class="tl" href="services.html">Services</a><a class="tl" href="work.html">Work</a><a class="tl" href="mailto:{EMAIL}">Email Tim</a></div></div></section></main>'''
    return CONSULT_CSS, {"services": ("Services", services), "about": ("About", about), "contact": ("Start a project", contact),
                         "resume": ("Resume", resume), "404": ("Page not found", notfound)}


from content import CTA_P  # noqa: E402
PAGES = {"studio": studio_pages, "consult": consult_pages}
