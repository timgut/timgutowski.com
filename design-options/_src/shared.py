"""Shared pieces: palette CSS, base accessibility CSS, palette switcher, page shell."""
from palettes import PALETTES
from content import *
import html as H

FONTS = {
    "editorial": "family=Lora:ital,wght@0,500;0,600;0,700;1,500&family=Inter:wght@400;500;600&family=Fira+Code:wght@400;500",
    "studio": "family=Archivo:wght@400;500;600;800;900&family=Inter:wght@400;500;600",
    "swiss": "family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500",
    "warm": "family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Source+Sans+3:wght@400;600",
    "consult": "family=DM+Serif+Display&family=Plus+Jakarta+Sans:wght@400;500;600;700",
}


def palettes_css():
    out = []
    for i, (k, p) in enumerate(PALETTES.items()):
        sel = f':root[data-palette="{k}"]' if i else f':root, :root[data-palette="{k}"]'
        out.append(sel + "{" + ";".join(f"--{n}:{v}" for n, v in p.items() if n != "label") + "}")
    return "\n".join(out) + "\n"


BASE_CSS = """/* Shared accessibility and reset rules for every design option. */
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.skip{position:absolute;left:12px;top:-60px;z-index:100;background:var(--ink);color:var(--bg);padding:10px 14px;border-radius:6px;text-decoration:none;font-weight:600}
.skip:focus{top:12px}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
:focus-visible{outline:3px solid var(--primary);outline-offset:3px;border-radius:4px}
.on-deep :focus-visible,.on-primary :focus-visible{outline-color:var(--accent)}
a,button{min-height:24px}
.wwk,.wwk p{color:var(--ondeep)!important}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
/* Palette switcher (review only) */
.pal{position:fixed;left:12px;bottom:12px;z-index:90;background:#111;color:#fff;border-radius:12px;padding:10px 12px;font:500 13px/1.3 system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.25);max-width:calc(100vw - 24px)}
.pal p{margin:0 0 8px;display:flex;justify-content:space-between;gap:12px;align-items:center}
.pal a{color:#fff}
.pal .sw{display:flex;gap:8px;flex-wrap:wrap}
.pal button{width:32px;height:32px;border-radius:50%;border:2px solid #fff;cursor:pointer;padding:0;background:linear-gradient(135deg,var(--a) 0 50%,var(--b) 50% 100%)}
.pal button[aria-pressed=true]{box-shadow:0 0 0 3px #111,0 0 0 5px #fff}
.pal button:focus-visible{outline:3px solid #FFD95A;outline-offset:3px}
.pal .fh{margin:12px 0 6px!important}.pal .fname{color:#bbb}
.pal .fsw{display:flex;gap:6px;flex-wrap:wrap}
.pal .fsw button{width:auto;height:34px;border-radius:8px;padding:0 9px;background:#2a2a2a;border:2px solid #666;color:#fff;font-size:17px;line-height:1}
.pal .fsw button[aria-pressed=true]{border-color:#fff;box-shadow:0 0 0 2px #111,0 0 0 4px #FFD95A}
.pal .hide{background:none;border:0;color:#bbb;width:auto;height:auto;font:inherit;text-decoration:underline;cursor:pointer}
@media print{.pal{display:none}}

/* Project rail: a native scroll-snap carousel. Swipe/trackpad/keyboard work without JS; rail.js adds buttons, count, progress and mouse drag. */
.rail{--rail-w:min(86vw,560px);--rail-gap:24px;--rail-pad:20px}
.rail-ctl{display:flex;align-items:center;gap:10px;margin:0 0 20px;padding-inline:var(--rail-pad)}
.rail-ctl[hidden]{display:none}
.rail .rail-ctl .rail-count{margin:0 auto 0 0;font-weight:700;font-variant-numeric:tabular-nums;letter-spacing:.04em}
.rail-btn{width:48px;height:48px;border-radius:50%;border:2px solid currentColor;background:transparent;color:inherit;display:grid;place-items:center;cursor:pointer;transition:background .15s,color .15s}
.rail-btn:hover:not(:disabled){background:var(--ink);color:var(--bg);border-color:var(--ink)}
.rail-btn:disabled{opacity:.3;cursor:default}
.rail-track{list-style:none;margin:0;padding:4px var(--rail-pad) 28px;display:grid;grid-auto-flow:column;grid-auto-columns:var(--rail-w);gap:var(--rail-gap);overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;scroll-padding-inline:var(--rail-pad);scrollbar-width:none}
.rail-track::-webkit-scrollbar{display:none}
.rail-track.dragging{scroll-snap-type:none;cursor:grabbing;user-select:none}
.rail-track.dragging *{pointer-events:none}
.rail.is-ready .rail-track{cursor:grab}
.rail-item{scroll-snap-align:start;display:flex;min-width:0}
.rail-item>*{flex:1;min-width:0}
.rail-progress{margin:0 var(--rail-pad);height:4px;border-radius:2px;background:var(--line);overflow:hidden}
.rail-progress span{display:block;height:100%;width:0;background:var(--primary);transition:width .2s}
@media (prefers-reduced-motion:no-preference){.rail-track{scroll-behavior:smooth}}
.ph{border:2px dashed var(--line);background:var(--tint);color:var(--muted);aspect-ratio:4/3;display:grid;place-items:center;text-align:center;padding:24px;font-weight:600}
.ph b{display:block;font-size:44px;line-height:1;color:var(--primary);margin-bottom:8px}
"""


# Heading-font choices for the Consultancy option (key, label, CSS family, weight, letter-spacing)
HEAD_FONTS = [
    ("jakarta", "Plus Jakarta Sans (chosen 11/25)", "'Plus Jakarta Sans',system-ui,sans-serif", 700, "-.025em"),
    ("dmserif", "DM Serif Display", "'DM Serif Display',Georgia,serif", 400, "-.005em"),
    ("newsreader", "Newsreader", "'Newsreader',Georgia,serif", 600, "-.015em"),
    ("intertight", "Inter Tight", "'Inter Tight',system-ui,sans-serif", 700, "-.025em"),
    ("manrope", "Manrope", "'Manrope',system-ui,sans-serif", 700, "-.025em"),
    ("grotesk", "Space Grotesk", "'Space Grotesk',system-ui,sans-serif", 600, "-.03em"),
]
HEAD_FONTS_GOOGLE = ("family=DM+Serif+Display&family=Newsreader:opsz,wght@6..72,600&family=Inter+Tight:wght@700"
                     "&family=Manrope:wght@700&family=Space+Grotesk:wght@600")


def fonts_css():
    out = []
    for n, (k, label, fam, wt, tr) in enumerate(HEAD_FONTS):
        sel = f':root, :root[data-font="{k}"]' if n == 0 else f':root[data-font="{k}"]'
        out.append(f"{sel}{{--font-head:{fam};--head-weight:{wt};--head-tracking:{tr}}}")
    return "/* Heading-font choices for the design review (Consultancy). */\n" + "\n".join(out) + "\n"


def switcher_js():
    items = ",".join(f'["{k}","{p["label"]}","{p["primary"]}","{p["accent"]}"]' for k, p in PALETTES.items())
    fonts = ",".join(f'["{k}","{label}",{fam!r},{wt}]'.replace("'\\''", "") for k, label, fam, wt, tr in HEAD_FONTS)
    return """/* Palette (and heading-font) switcher for the design review pages. Not for production. */
(function(){
  var P=[%s];
  var F=[%s];
  var root=document.documentElement, q=new URLSearchParams(location.search);
  function stored(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function keep(){var p=root.getAttribute('data-palette'),f=root.getAttribute('data-font');
    document.querySelectorAll('a[data-keep]').forEach(function(a){var u=new URL(a.href,location.href);u.searchParams.set('palette',p);if(f)u.searchParams.set('font',f);a.href=u.pathname+u.search+u.hash})}
  function set(k){root.setAttribute('data-palette',k);try{localStorage.setItem('tg-palette',k)}catch(e){}
    document.querySelectorAll('.pal .sw button[data-k]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k)});keep()}
  function setFont(k){root.setAttribute('data-font',k);try{localStorage.setItem('tg-font',k)}catch(e){}
    document.querySelectorAll('.pal .fsw button[data-f]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===k)});
    var n=document.querySelector('.pal .fname');if(n)n.textContent=(F.filter(function(x){return x[0]===k})[0]||F[0])[1];keep()}
  var cur=q.get('palette')||stored('tg-palette')||'classic';root.setAttribute('data-palette',cur);
  var fonts=root.hasAttribute('data-fonts'), curF=q.get('font')||stored('tg-font')||F[0][0];
  if(fonts)root.setAttribute('data-font',curF);
  document.addEventListener('DOMContentLoaded',function(){
    if(window.self!==window.top && !/[?&]panel=1/.test(location.search)){set(cur);if(fonts)setFont(curF);return}
    var d=document.createElement('div');d.className='pal';d.setAttribute('role','region');d.setAttribute('aria-label','Design review controls');
    var home=root.getAttribute('data-home')||'../index.html';
    d.innerHTML='<p><span>Color palette</span><a href="'+home+'" data-keep>All options</a></p><div class="sw" role="group" aria-label="Color palette"></div>'+
      (fonts?'<p class="fh"><span>Heading font</span><span class="fname"></span></p><div class="fsw" role="group" aria-label="Heading font"></div>':'')+
      '<p style="margin:8px 0 0"><button type="button" class="hide">Hide controls</button></p>';
    var g=d.querySelector('.sw');
    P.forEach(function(p){var b=document.createElement('button');b.type='button';b.dataset.k=p[0];b.title=p[1];b.setAttribute('aria-label',p[1]);b.style.setProperty('--a',p[2]);b.style.setProperty('--b',p[3]);b.addEventListener('click',function(){set(p[0])});g.appendChild(b)});
    if(fonts){var fg=d.querySelector('.fsw');F.forEach(function(f){var b=document.createElement('button');b.type='button';b.dataset.f=f[0];b.textContent='Aa';b.title=f[1];b.setAttribute('aria-label',f[1]);b.style.fontFamily=f[2];b.style.fontWeight=f[3];b.addEventListener('click',function(){setFont(f[0])});fg.appendChild(b)})}
    d.querySelector('.hide').addEventListener('click',function(){d.remove()});
    var slot=document.getElementById('pal-slot');(slot||document.body).appendChild(d);if(slot)d.querySelector('.hide').parentNode.remove();set(cur);if(fonts)setFont(curF);
  });
})();
""" % (items, fonts)


def page(opt, title, body, css, depth="../", desc=""):
    return f"""<!doctype html>
<html lang="en" data-palette="classic"{' data-fonts' if opt == "consult" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{H.escape(title)}</title>
<meta name="description" content="{H.escape(desc or H1)}">
<link rel="icon" href="{depth}../img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[opt]}&display=swap">
{f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{HEAD_FONTS_GOOGLE}&display=swap"><link rel="stylesheet" href="{depth}assets/fonts.css">' if opt == "consult" else ""}
{'<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">' if opt == "consult" else ""}
<link rel="stylesheet" href="{depth}assets/palettes.css">
<link rel="stylesheet" href="{depth}assets/base.css">
<link rel="stylesheet" href="{css}">
<script src="{depth}assets/switcher.js"></script>
<script src="{depth}assets/rail.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{body}
</body>
</html>
"""


def e(s):
    return H.escape(s, quote=False).replace("'", "&rsquo;")


def nav_links(active):
    items = [("Home", "index.html"), ("Work", "work.html"), ("Services", "services.html"), ("About", "about.html")]
    return "".join(f'<li><a href="{h}"{" aria-current=page" if n == active else ""}{" data-keep" if not h.startswith("..") else ""}>{n}</a></li>' for n, h in items)


ICONS = {  # simple inline SVG line icons, decorative
    "wp": '<path d="M4 6h16M4 12h10M4 18h16" />',
    "data": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2" />',
    "app": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>',
    "a11y": '<circle cx="12" cy="5" r="2"/><path d="M5 9l7 1 7-1M12 10v5l-3 6M12 15l3 6"/>',
    "api": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "cloud": '<path d="M7 18h10a4 4 0 0 0 0-8 6 6 0 0 0-11.6 1.5A3.5 3.5 0 0 0 7 18z"/>',
}


def icon(k, size=28):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'


def img(p, cls=""):
    return f'<img src="../../img/{p["img"]}" alt="{e(p["alt"])}" width="{p.get("w", 1571)}" height="{p.get("h", 1206)}" loading="lazy"{f" class={cls!r}" if cls else ""}>'


PANEL_ICONS = {
    "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
}


def subnav(items):
    """Plain in-page links under a page hero."""
    return '<nav class="subnav" aria-label="On this page"><ul>' + "".join(f'<li><a href="#{i}">{H.escape(t)}</a></li>' for t, i in items) + '</ul></nav>'


def ext_link(href, label):
    """Offsite link: opens in a new tab; screen readers hear that, sighted users see no icon."""
    return f'<a href="{H.escape(href)}" target="_blank" rel="noopener">{H.escape(label)}<span class="sr-only"> (opens in a new tab)</span></a>'


def wwk_panel(cls="wwk", p=None):
    """Text panel for a project without a screenshot (p["panel"] text, p["panel_icon"] key)."""
    text = (p or {}).get("panel", "Helping children in foster care find permanent families.")
    label = (p or {}).get("title", "Wendy's Wonderful Kids")
    icon_svg = PANEL_ICONS[(p or {}).get("panel_icon", "home")]
    return (f'<div class="{cls}" role="img" aria-label="Illustration: {H.escape(label)}"><svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-width="1.6">{icon_svg}</svg><p>{H.escape(text)}</p></div>')


def clients_html(hcls="cg"):
    return "".join(f'<div class="{hcls}"><h3>{e(g)}</h3><ul>' + "".join(f"<li>{e(n)}</li>" for n in names) + "</ul></div>" for g, names in CLIENTS)


RAIL_JS = "/* Project rail: progressive enhancement for .rail scroll-snap carousels. */\n(function(){\n  function init(r){\n    var t=r.querySelector('.rail-track'), items=[].slice.call(t.children);\n    if(items.length<2) return;\n    var ctl=r.querySelector('.rail-ctl'), prev=r.querySelector('.rail-prev'), next=r.querySelector('.rail-next'),\n        cur=r.querySelector('.rail-cur'), bar=r.querySelector('.rail-progress span');\n    ctl.hidden=false; r.classList.add('is-ready');\n    function motion(){return matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}\n    function step(){return items[0].getBoundingClientRect().width+(parseFloat(getComputedStyle(t).columnGap)||0)}\n    function update(){\n      var max=t.scrollWidth-t.clientWidth, x=t.scrollLeft;\n      var i=x>=max-2?items.length-1:Math.round(x/step());\n      cur.textContent=Math.min(items.length,i+1);\n      prev.disabled=x<=2; next.disabled=x>=max-2;\n      bar.style.width=(max>0?(t.clientWidth+x)/t.scrollWidth*100:100)+'%';\n    }\n    var raf; t.addEventListener('scroll',function(){cancelAnimationFrame(raf);raf=requestAnimationFrame(update)},{passive:true});\n    addEventListener('resize',update);\n    prev.addEventListener('click',function(){t.scrollBy({left:-step(),behavior:motion()})});\n    next.addEventListener('click',function(){t.scrollBy({left:step(),behavior:motion()})});\n    /* Mouse drag (touch and trackpads already scroll natively) */\n    var down=false,moved=false,sx=0,sl=0;\n    t.addEventListener('pointerdown',function(ev){if(ev.pointerType!=='mouse'||ev.button!==0)return;down=true;moved=false;sx=ev.clientX;sl=t.scrollLeft});\n    addEventListener('pointermove',function(ev){if(!down)return;var dx=ev.clientX-sx;if(!moved&&Math.abs(dx)>6){moved=true;t.classList.add('dragging')}if(moved)t.scrollLeft=sl-dx});\n    addEventListener('pointerup',function(){if(!down)return;down=false;if(!moved)return;\n      var i=Math.round(t.scrollLeft/step());t.classList.remove('dragging');t.scrollTo({left:i*step(),behavior:motion()});\n      t.addEventListener('click',function(c){c.preventDefault();c.stopPropagation()},{capture:true,once:true})});\n    update();\n  }\n  document.addEventListener('DOMContentLoaded',function(){[].forEach.call(document.querySelectorAll('.rail'),init)});\n})();\n"


def placeholders():
    """Stand-in project dicts for the empty carousel slots (see content.PLACEHOLDER_SLOTS)."""
    n = len(PROJECTS)
    return [dict(client="Coming soon", url="", title=f"Project {n + i + 1}", img="", alt="", placeholder=n + i + 1,
                 short="Placeholder for one of the projects to add before launch.",
                 long="Placeholder for one of the projects to add before launch: client, what was built, and the result.",
                 tags="Stack and tools go here") for i in range(PLACEHOLDER_SLOTS)]


def ph_panel(p):
    return f'<div class="ph" aria-hidden="true"><div><b>{p["placeholder"]}</b>Next project</div></div>'


def rail(label, slides, cls=""):
    n = len(slides)
    lis = "".join(f'<li class="rail-item" aria-roledescription="slide" aria-label="{i + 1} of {n}">{h}</li>' for i, h in enumerate(slides))
    return (f'<div class="rail {cls}" role="region" aria-roledescription="carousel" aria-label="{e(label)}">'
            f'<div class="rail-ctl" hidden><p class="rail-count" aria-hidden="true"><span class="rail-cur">1</span> / {n}</p>'
            f'<button type="button" class="rail-btn rail-prev" aria-label="Previous project"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg></button>'
            f'<button type="button" class="rail-btn rail-next" aria-label="Next project"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></button></div>'
            f'<ul class="rail-track" tabindex="0" aria-label="{e(label)}, scroll horizontally">{lis}</ul>'
            f'<div class="rail-progress" aria-hidden="true"><span></span></div></div>')
