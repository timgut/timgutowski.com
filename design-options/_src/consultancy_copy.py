"""ALL THE COPY for the Consultancy design option, page by page.

Edit the text here, then rebuild from the repo root:
    python3 design-options/_src/build.py .

Tips
- Write plain text. Apostrophes and quotes are fine; & < > are escaped for you.
- Keep the quotes around each piece of text, and the commas between list items.
- In RESULT on the home page, **double asterisks** mark the highlighted phrases.
- Bold Studio (option 2, on hold) reads some of the same lists, so it changes too.
"""

# =====================================================================
# SHARED: contact details, buttons, closing call to action, footer
# =====================================================================
EMAIL = "tim@tgsoftware.io"
LINKEDIN = "https://www.linkedin.com/in/timgutowski/"
GITHUB = "https://github.com/timgut"
GITHUB_LABEL = "github.com/timgut"
LINKEDIN_LABEL = "linkedin.com/in/timgutowski"
LOCATION = "Evanston, IL"
HEADER_BUTTON = "Start a project"
BUTTON = "Get started"
CTA_H = "Have a project in mind?"
CTA_P = ("Tell me what you're trying to build, fix, or replace. I'll tell you honestly whether I'm the right person "
         "for it, and if I'm not, I'll point you to someone in my network who is.")
FOOTER_BLURB = ("Technology solutions for organizations big and small — with deep roots in unions, "
                "nonprofits, government, and campaigns. Based in Evanston, IL, working everywhere.")
FOOTER_SITE_HEADING = "Site"
FOOTER_CONTACT_HEADING = "Contact"

# =====================================================================
# HOME (index.html), top to bottom
# =====================================================================
HOME_EYEBROW = "Software Development & Technology Consulting"
HOME_H1 = "Right-sized technology for organizations big and small."
LEDE = ("I start by understanding the challenge you're facing, the systems you already have, and what success "
        "looks like. Then I plan, build, and implement a solution that fits and grows with you.")

HOME_INTRO_H2 = "Built for the people who rely on it — and keep it running."
LEDE2 = ("I've done this for unions and nonprofits, pro sports leagues, presidential campaigns, and federal agencies, "
         "and I communicate clearly with technical and non-technical people alike.")
HOME_INTRO_P2 = ("Clients work with me directly, from the first call through launch and support. "
                 "When a project needs a designer or writer, I bring in partners I've worked with for years.")
HOME_INTRO_LINKS = ("Contact me", "See the work", "See the client list")

# Home "How it works" section: commented out of the page 11/25 (see consult() in options.py).
HOW_EYEBROW = "How it works"
HOW_H2 = "A clear path from first call to handoff."
PROCESS = [
    ("Scope", "A short call to understand the problem, your current systems, and what success looks like, then a written scope with real estimates."),
    ("Build", "Short projects of one to three months, ongoing engagements, or extra capacity for agencies that need to extend their team."),
    ("Hand off", "Documentation and tools your own staff can run. I explain the why, not just the how."),
]

SERVICES_EYEBROW = "What I do"
SERVICES_H2 = "Services"
# (title, description, icon key used by Bold Studio)
SERVICES = [
    ("WordPress builds & rescues", "New sites, migrations from legacy CMS platforms, custom themes and plugins, and rescues of builds that went sideways.", "wp"),
    ("Advocacy & data tools", "Interactive maps, wage calculators, planning tools, and dashboards: software that turns your data into action.", "data"),
    ("Custom applications", "Ruby on Rails and React applications, from internal tools to public products, built to be maintained by your team.", "app"),
    ("Accessibility", "WCAG 2.2 AA audits and remediation, and accessible design and code from the start, tested by hand.", "a11y"),
    ("Integrations & automation", "Action Network, EveryAction, Mailchimp, Asana, and custom REST integrations that remove manual work.", "api"),
    ("Hosting solutions", "Infrastructure setup, security, and reviews that cut cost, on AWS, managed WordPress hosts, and more.", "cloud"),
    ("AI support", "Helping you implement AI-based solutions to everyday problems with your business or project.", "api"),
    ("SEO & GEO", "Help people find you in search and in AI answers: clear page structure, schema markup, and fast, accessible pages.", "data"),
    ("Extra capacity", "Extra capacity to help with development, strategy or implementation within your agency, office, or upcoming project.", "app"),
]

RESULT_EYEBROW = "The result"
RESULT = ("Technology that helps you **reach the people you serve**, **save time**, and "
          "**make better decisions**, without paying for more than you need.")

CASE_EYEBROW = "Case study"  # Bold Studio only
HOME_CASES_LABEL = "Recent case studies"
CASE_LINK = "See more work"
HOME_FINAL_H2 = "Ready to build something that fits?"

# Bold Studio's home page only
EYEBROW = "Evanston, IL · independent consultant · software, web & data"
H1 = "Right-sized technology solutions for organizations big and small."
BUILT_FOR = ["AFSCME", "CPWR", "Robert Wood Johnson Foundation", "NFL, MLB & NHL properties",
             "Presidential campaigns", "Federal agencies"]
STATS = [("300+", "websites hosted on a CMS I designed and built"),
         ("1MM+", "pages a month served by that platform"),
         ("2", "decades leading development at a Chicago agency")]

# =====================================================================
# WORK (work.html), top to bottom
# =====================================================================
WORK_EYEBROW = "Case studies"
WORK_H1 = "Work"
WORK_INTRO = ("I've built software and technology for scores of clients: tools that keep workers safe, systems that help "
              "kids in foster care find families, and platforms that let organizations run their own websites.")

FEATURED_EYEBROW = "Featured projects"
FEATURED_H2 = "Recent case studies"
# Featured projects, in carousel order. "short" is used on the home page, "long" on Work.
PROJECTS = [
    dict(client="CPWR", url="silica-safe.org", title="Silica-Safe planning tool",
         img="silica-safe-org-thumbnail.png",
         alt="Silica-Safe.org homepage, with a call to build a silica safety plan",
         short="A WordPress site built around a custom multi-step planning tool that generates job-specific safety plans contractors can save, export to PDF, or email.",
         long="Built from the ground up: a WordPress site that helps contractors plan for working safely with silica-producing materials. Its centerpiece is a fully custom planning tool that walks users through a multi-step form and generates a detailed safety plan for their specific circumstances, with links to official guidance. Users can save plans to an account, export them to PDF, or email them.",
         tags="WordPress · custom plugin · PHP · JavaScript · MySQL"),
    dict(client="AFSCME", url="", title="Organizing toolkit",
         img="afscme-organizing-toolkit.png", w=1631, h=1162,
         alt="AFSCME organizing toolkit editor: a flyer preview with numbered sections beside fields for choosing branding, a headline, and member testimonials",
         short="A members' organizing toolkit where approved union users customize more than three dozen print and digital templates.",
         long="Built and maintain a labor union members' organizing toolkit for AFSCME. Approved union users have the ability to customize more than three dozen templates to create print materials (flyers, posters, newsletters, share graphics, surveys, etc.) using personalized imagery and text (or selecting from default options).",
         tags="Rails · Docker · AWS · JavaScript · PDF generation (Grover)"),
    dict(client="AFSCME", url="scorecard.afscme.org", title="Legislative scorecard",
         img="scorecard-afscme-org-thumbnail.png",
         alt="AFSCME legislative scorecard, showing a state delegation with grades",
         short="Tracks every U.S. House and Senate vote that matters to one of the nation's largest public-service unions, and lands visitors on their own state's delegation.",
         long="A scorecard that tracks the voting record of every member of the U.S. House and Senate and grades each legislator on alignment with the union's priorities, backed by a legislator data feed, with IP geolocation landing visitors on their own state's delegation. Rebuilt for the 2025–2026 edition, launched July 2026.",
         tags="JavaScript · HTML/CSS · REST APIs · geolocation"),
    dict(client="Violence Policy Center", url="gunindustryaccountability.org/map", title="Gun dealer map",
         img="vpc-gun-dealer-map.jpg",
         alt="Gun dealer map searched by a Wisconsin ZIP code, with one manufacturer's pin open to show its license name, license type, and address",
         short="An interactive map of more than 65,000 federally licensed gun dealers and manufacturers, searchable by address, ZIP code, or state.",
         long="An interactive map of more than 65,000 federally licensed gun dealers and manufacturers in the U.S., built from the ATF's public license files and refreshed every quarter. Visitors search by address, ZIP code, or state, click any pin for the license holder's details, and can open the location in Google Street View.",
         tags="Interactive mapping · geocoding · search by address · quarterly ATF data imports"),
    dict(client="Dave Thomas Foundation for Adoption · Child Trends", url="", title="Wendy's Wonderful Kids database",
         img="", alt="",
         short="The secure database behind a national program that finds permanent families for children in foster care.",
         long="As lead developer, I built and supported the secure web application and database behind Wendy's Wonderful Kids. Recruiters around the country used it to track their work with each child, and evaluators at Child Trends relied on its reporting to measure what worked.",
         tags="Custom web application · database · reporting · role-based access"),
    dict(client="Trilogy Interactive", url="", title="Multi-site Rails CMS",
         img="amps-cms.png", w=1118, h=710,
         alt="The AMPS editor for AFSCME.org: a sidebar of pages, content types, assets, and categories beside a form for editing blog category tags",
         short="The content management system I designed at Trilogy Interactive, which ran more than 300 websites for campaigns, unions, and nonprofits.",
         long="As Director of Development at Trilogy Interactive, I designed and led development of AMPS, the Ruby on Rails content management system behind more than 300 websites for campaigns, unions, and nonprofits. It gave 1,500+ editors one place to publish pages, news, and calls to action, held roughly 250,000 pieces of content, and ran on AWS for more than a decade.",
         tags="Ruby on Rails · MySQL · AWS · multi-site CMS"),
]

# Empty "Project 4, 5, 6" slots in the carousel until more projects are added above.
# Lower this by one for each project you add; 0 hides them.
PLACEHOLDER_SLOTS = 0

CAPABILITIES_EYEBROW = "Capabilities"
CAPABILITIES_H2 = "More of what I build"
# (title, description, tools). Consultancy shows the first six.
CAPABILITIES = [
    ("Enterprise CMS", "A Rails CMS I designed and built that hosted 300+ websites, with asset management, templating, taxonomies, and permissions.", "Ruby on Rails · React · MySQL · AWS"),
    ("AWS platform management", "Load-balanced EC2 with managed RDS, S3 and CloudFront delivery, monitoring, and long-term cost optimization.", "EC2 · RDS · CloudFront · S3"),
    ("Front-end advocacy tools", "A map of weapons dealers near users' homes, a union wage calculator, and other portable tools hostable anywhere.", "JavaScript · React · REST APIs"),
    ("WordPress development", "Custom themes and blocks, migrations from third-party CMS tools, and custom plugin work.", "WordPress · PHP · ACF · Gravity Forms"),
    ("API integrations", "Asana and Harvest tooling, and eCRM connections to Action Network, Mailchimp, and EveryAction.", "REST · OAuth · webhooks"),
    ("Federal subcontracting", "Site production and e-learning modules for the U.S. Office of Adolescent Health, under federal compliance standards.", "Section 508 · e-learning"),
    ("High-profile site builds", "High-availability sites for presidential candidates, the NFL, MLB, and NHL, and national nonprofits.", "CloudFront · Fastly · Cloudflare"),
    ("Custom applications", "An organizing toolkit that generates custom materials, a memorial wall of 1,500+ firefighter bios, and more.", "React · Rails · Docker"),
]

UNION_EYEBROW = "Who I build for"
UNION_H2 = "Built for the people who do the work."
UNION_P = ("Labor unions, worker-safety researchers, advocacy groups, and public agencies: most of my clients exist "
           "to serve working people, and their websites have to work for them.")

CLIENTS_EYEBROW = "Client roster"
CLIENTS_H2 = "Organizations I've built for"
CLIENTS = [
    ("Labor", ["AFSCME", "Amalgamated Transit Union", "California Professional Firefighters", "Chicago Federation of Labor",
               "Chicago Teachers Union", "CPWR", "Illinois AFL-CIO", "National Association of Letter Carriers",
               "National Postal Mail Handlers Union", "SEIU Local 221", "UNITE HERE", "United Steelworkers"]),
    ("Nonprofits & foundations", ["Center for the Study of Social Policy", "Child Trends", "CLASP", "Community Catalyst",
               "Dave Thomas Foundation for Adoption", "Evergreen Action", "League of Conservation Voters", "Malala Fund",
               "National Skills Coalition", "NO MORE", "Robert Wood Johnson Foundation", "Trust for Public Land", "Violence Policy Center"]),
    ("Campaigns & political", ["Elizabeth Warren for President", "Jay Inslee for President", "DCCC",
               "Democratic Governors Association", "Senate Majority PAC", "Emily Sirota for Colorado"]),
    ("Sports, arts & media", ["NFL, MLB, NHL & MLS team sites", "Madison Square Garden Network", "Atlanta Falcons",
               "Writers Theatre", "The Washington Post", "cars.com"]),
    ("Government & education", ["U.S. Office of Adolescent Health (HHS)", "University of Chicago"]),
]

WORK_FINAL_H2 = "Want something like this?"

# =====================================================================
# SERVICES (services.html), top to bottom
# =====================================================================
SVC_PAGE_EYEBROW = "Services"
SVC_PAGE_H1 = "How I can help"
SVC_INTRO = ("I take on a limited number of engagements at a time and work with clients who need what I deliver. "
             "You get the most experienced person, me, for the duration of your project, from scope to handoff. "
             "I don't outsource work, but I do collaborate with a small network of trusted professionals if your project "
             "needs to scale up. Here's what it usually looks like.")

SVC_LIST_EYEBROW = "What I build"
SVC_LIST_H2 = "Solutions for your business or project"
# (title, description, [bullets])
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
      "E-learning and certification modules, including for federal agency compliance"]),
    ("CMS & publishing help",
     "Whatever you publish with, I can help you choose it, set it up, and make it easier to keep current.",
     ["Enterprise experience: I designed a Rails CMS that has served 300+ sites and 1,500+ editors",
      "Platform selection and optimization: WordPress, Shopify, Drupal, a static site, or a custom CMS, matched to your needs and budget",
      "SEO & GEO: clear page structure, schema markup, redirects, and fast pages, so people find you in search and in AI answers",
      "Accessibility: WCAG 2.2 AA audits and remediation",
      "Editorial roles, workflows, and page templates so your team can publish without a developer"]),
    ("Integrations, automation & AI support",
     "Connecting the tools you already use so your team stops doing machine work by hand, and putting AI to work on everyday problems.",
     ["eCRM sync: HubSpot, Action Network, EveryAction, Mailchimp, supporter data and campaign actions",
      "Workflow automation with the Asana and Harvest APIs; OAuth flows and webhooks",
      "Social media integrations and content syndication",
      "AI-based solutions to everyday problems: drafting, sorting, and summarizing, with people checking the results"]),
    ("Hosting & infrastructure",
     "More than a decade running production AWS for a portfolio of client sites. I can set yours up right, move it, or make it cheaper.",
     ["AWS: EC2, RDS, S3, CloudFront, ELB, Route 53, IAM, CloudWatch",
      "Managed WordPress hosting and moves between hosts",
      "Architecture review and security hardening",
      "Cost optimization, including reserved-instance planning for compute and database",
      "SSL management and deployment pipelines"]),
]

TOOLS_EYEBROW = "Tech stack"
TOOLS_H2 = "Tools I work with"
TOOLS_KEY = ("Filled", "tools I work with most often;", "outlined", "ones I know well enough to ship with.")  # Bold Studio only
# (group, [(tool, 1 = use most often, 0 = know well)]). The Services page lists each group as plain text, most-used first.
TOOLS = [  # (group, [(tool, used_most_often)])
    ("Front end", [("JavaScript", 1), ("React", 1), ("HTML/CSS/SASS", 1), ("Tailwind", 1), ("TypeScript", 0), ("Bootstrap", 0), ("Shopify", 0)]),
    ("Back end", [("Ruby on Rails", 1), ("PHP", 1), ("REST APIs", 1), ("MySQL/SQL", 1), ("Node.js", 0), ("Firebase/NoSQL", 0)]),
    ("CMS", [("WordPress", 1), ("ACF", 1), ("Custom Rails CMS", 1)]),
    ("Cloud & DevOps", [("AWS (EC2, RDS, S3, CloudFront)", 1), ("WP Engine", 1), ("Unix/CLI", 1), ("Docker", 1), ("nginx", 1), ("Apache", 0), ("Azure", 0), ("Vercel", 0)]),
    ("CRM & outreach", [("Action Network", 1), ("Mailchimp", 1), ("EveryAction", 0), ("HubSpot", 1), ("Salesforce", 0)]),
    ("Tools & methods", [("Git/GitHub", 1), ("Agile/Scrum", 1), ("Asana", 1), ("Claude & AI tooling", 1), ("Trello", 0), ("Zapier", 0)]),
]

ENGAGE_EYEBROW = "Ways to engage"
ENGAGE_H2 = "Three ways to work together"
# In-page links under the hero: (label, section id)
WORK_SUBNAV = [("Case studies", "case-studies"), ("Capabilities", "capabilities"), ("Client roster", "clients")]
SVC_SUBNAV = [("Solutions", "solutions"), ("Tech stack", "tech-stack"), ("Ways to work together", "ways-to-work")]
ENGAGE = [
    ("Project", "A discrete build with a written scope, typically 1–3 months. Best for a defined tool, site, or migration."),
    ("Ongoing", "A standing monthly engagement for organizations that need an experienced developer in their corner without a full-time hire."),
    ("Extra capacity", "Development, strategy, or implementation help inside your agency, office, or project, working in your process. I do this today for several agency partners."),
]
FIT = ("A good fit: small development and design teams (I can recommend trusted partners when you need more hands), clear stakeholders, "
       "and work in the WordPress, Rails/React, or AWS worlds. If your project isn't a fit, I'll say so and point you to someone better.")
SVC_FINAL_H2 = "Tell me about your project."

# =====================================================================
# ABOUT (about.html)
# =====================================================================
ABOUT_EYEBROW = "About"
ABOUT_H1 = "About Tim"
ABOUT_SUBHEAD = "Developer, former editor, and the person you'll actually work with."
# Paragraphs; the first one is shown large.
ABOUT = [
    "Hey, I'm Tim. I'm solutions-oriented and don't dwell in process just for the sake of it. That keeps me nimble, focused on delivering your goals, and (I'm told) a generally good guy to work with.",
    "I came to online technology as a writer. As a journalism major at the University of Illinois, I started on the editorial side, running online coverage for sports properties, and kept gravitating toward the technical staff, helping figure out solutions alongside the developers. Eventually I made it official: while working full-time I earned a master's in computer science at the University of Chicago and switched careers for good.",
    "Since then I've built site features for cars.com, managed the University of Chicago's central web presence, and spent nearly two decades at a Chicago design and development agency, where I rose from web developer to Director of Development, overseeing planning, budgets, and production of websites and custom applications for political campaigns, unions, and nonprofits.",
    "Today I work independently, consulting for organizations directly and extending the teams of agencies I've partnered with for years. I still bring a writer's sensibility to technical work: I want to know why something works, not just how, and I can explain it to your board as clearly as to your developers.",
]
ABOUT_EDUCATION_H2 = "Education"
EDUCATION = [("M.S., Computer Science", "University of Chicago"), ("B.S., Journalism", "University of Illinois, Urbana-Champaign")]
ABOUT_RESUME_H2 = "The formal version"  # Bold Studio only
ABOUT_RESUME_P = "Full work history, skills, and qualifications, in resume form."  # Bold Studio only
ABOUT_RESUME_LINK = "View Resume"
ABOUT_PERSONAL_H2 = "Personal"
# [text](url) makes an offsite link (opens in a new tab, with an icon).
ABOUT_PERSONAL = ("Born and (partially) raised in Wisconsin; long-time resident of Chicago and now Evanston, IL. "
                  "Father and husband. Sports and (exultant) [Brewers](https://www.brewers.com) fan. "
                  "Avid history reader. Follow me on [Goodreads](https://www.goodreads.com/timgut).")
ABOUT_FINAL_H2 = "Get in touch."

# =====================================================================
# CONTACT (contact.html)
# =====================================================================
CONTACT_EYEBROW = ""  # none: the H1 says it
CONTACT_H1 = "Get in touch"
CONTACT_INTRO = "Tell me what you're working on. I'll get back to you within a business day."
CONTACT_DIRECT_H2 = "Contact details"  # screen readers only
CONTACT_WHO = "Independent consultant, " + LOCATION
# (label, text shown, link or None)
CONTACT_DIRECT = [
    ("Email", EMAIL, "mailto:" + EMAIL),
    ("LinkedIn", LINKEDIN_LABEL, LINKEDIN),
]
# Bold Studio only (its contact page still has the numbered steps)
NEXT = ["I reply within a business day or two, usually with a few questions.",
        "A short call to understand the problem, your current systems, and what success looks like.",
        "A written scope with real estimates."]
CONTACT_EMAIL_LEAD = "Prefer email?"
STUDIO_CONTACT_INTRO = ("Tell me what you're trying to build, fix, or replace. I'll tell you honestly whether I'm the right person for it, "
                        "and if I'm not, I'll point you to someone in my network who is.")
# Form dropdowns
HELP = ["New website or redesign", "WordPress rescue or migration", "Custom application or data tool", "Integrations & automation",
        "AWS & infrastructure", "Ongoing support", "Extra capacity for my agency", "Something else"]
BUDGET = ["Not sure yet", "Under $5,000", "$5,000–$15,000", "$15,000–$50,000", "$50,000+"]
TIMELINE = ["As soon as possible", "Within 1–3 months", "3–6 months", "Just exploring"]
FORM_NOTE = "Goes straight to my inbox. No mailing lists."

# =====================================================================
# RESUME (resume.html)
# =====================================================================
RESUME_EYEBROW = "Resume"
RESUME_H1 = "Tim Gutowski"
RESUME_SUMMARY = ("Experienced full-stack software engineer with strategic expertise leading and managing technical teams across industries "
                  "(education, sports, politics). I create custom SaaS applications using Ruby on Rails, React, AWS, SQL, WordPress, and more, "
                  "and I'm accomplished at cultivating client relationships, managing teams, and building online products.")
RESUME_JOBS_EYEBROW = "Experience"
RESUME_JOBS_H2 = "Work history"
# (title, dates, where, [bullets]), newest first
JOBS = [
    ("Independent Consultant", "2025 – present", "Software & Technology Consulting · Evanston, IL · full-time since October 2026", [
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
RESUME_EDU_EYEBROW = "Education"
RESUME_EDU_H2 = "Degrees"
RESUME_EDU = [("Master's in Computer Science", "University of Chicago", "2007–2008"),
              ("B.S. in Journalism", "University of Illinois, Urbana-Champaign", "1990–1994")]

# =====================================================================
# 404 (404.html)
# =====================================================================
NOT_FOUND_EYEBROW = "404 · Page not found"
NOT_FOUND_H1 = "That page doesn't exist (anymore)."
NOT_FOUND_P = "The site was recently reorganized, so an old link may have brought you here. Try one of these instead:"


# =====================================================================
# COMPANY (tg-software.html): unlisted page for the LLC; tgsoftware.io redirects here
# =====================================================================
COMPANY_EYEBROW = ""  # none: the H1 says it
COMPANY_H1 = "TG Software and Technology, LLC"
COMPANY_INTRO = "The company through which Tim Gutowski provides software development and technology consulting."
COMPANY_DETAILS_H2 = "Company details"
COMPANY_PHONE = "773.547.3102"
# (label, text shown, link or None)
COMPANY_DETAILS = [
    ("Legal name", "TG Software and Technology, LLC", None),
    ("Entity", "Illinois limited liability company, formed in 2026", None),
    ("Principal", "Tim Gutowski", None),
    ("Location", "Evanston, Illinois", None),
    ("Email", EMAIL, "mailto:" + EMAIL),
    ("Phone", COMPANY_PHONE, "tel:+17735473102"),
    ("Paperwork", "W-9 available on request", None),
]
COMPANY_PARTNER = ("Larger projects are delivered in partnership with [Crysp Labs, LLC](https://crysp.io), "
                   "a Chicago design studio.")
COMPANY_SERVICES_H2 = "Services"
COMPANY_SERVICES = [
    "Custom applications and advocacy and data tools",
    "WordPress builds, migrations, and rescues",
    "Accessibility, SEO, and integrations",
    "Hosting, security, and ongoing support",
]
COMPANY_SERVICES_LINK = "All services"
COMPANY_WORK_H2 = "Selected work"
COMPANY_WORK = ("Clients include AFSCME, CPWR, California Professional Firefighters, the Violence Policy Center, "
                "the Robert Wood Johnson Foundation, and the University of Chicago.")
COMPANY_WORK_LINK = "Case studies"
COMPANY_FINAL_H2 = CTA_H
