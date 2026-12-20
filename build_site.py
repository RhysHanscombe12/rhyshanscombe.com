"""Builds rhyshanscombe.com as plain HTML into this folder.

Edit the content below (or add an article to content/articles/), then run:
    SITE_EMAIL="you@example.com" python3 build_site.py
The contact address comes from the SITE_EMAIL environment variable. Without it,
the contact buttons point to LinkedIn instead.
"""
import os, re, html, json, glob, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://rhyshanscombe.com"
NAME = "Rhys Hanscombe"
EMAIL = os.environ.get("SITE_EMAIL", "").strip()
LINKEDIN = "https://www.linkedin.com/in/rhyshanscombe/"
SUBSTACK = "https://rhyshanscombemarketing.substack.com"
CV = "/assets/Rhys-Hanscombe-CV.pdf"
MAILTO = ("mailto:" + EMAIL) if EMAIL else LINKEDIN
CTA = "Email me" if EMAIL else "Message me"
CTA_EXT = "" if EMAIL else ' target="_blank" rel="noopener"'
TODAY = datetime.date.today().isoformat()
PAGES = []  # (url, lastmod) for the sitemap

# Articles on Substack, shown on the Articles page until they move here.
SUBSTACK_POSTS = [
    ("The future of marketing is AI", "2026-08-05", SUBSTACK + "/p/the-future-of-marketing-is-ai",
     "It's here, it's developing fast and it's not going anywhere. Here's how to navigate it."),
    ("B2B is Actually B2P", "2026-07-30", SUBSTACK + "/p/b2b-is-actually-b2p",
     "The age of faceless, AI-generated B2B marketing is over."),
    ("Life is marketing. Marketing is life", "2026-07-24", SUBSTACK + "/p/life-is-marketing-marketing-is-life",
     "We all practise marketing every day, even when it isn't obvious."),
    ("How To Build a Content Strategy That Delivers Measurable Results", "2026-06-10", SUBSTACK + "/p/how-to-build-a-content-strategy-that",
     "Posting content won't grow revenue on its own. Here's how to plan for results you can measure."),
    ("An Efficiency System for One-Person Marketing Teams", "2026-03-02", SUBSTACK + "/p/an-efficiency-systems-for-one-person",
     "How a team of one can carry a long task list without dropping deadlines."),
    ("How Failing a Marketing Apprenticeship Helped My Career", "2026-02-26", SUBSTACK + "/p/how-failing-a-marketing-apprenticeship",
     "From a failed apprenticeship to Marketing Manager at the same company in just over two years."),
]

CSS = open(os.path.join(OUT, "assets/site.src.css")).read()
import hashlib
CSS_V = hashlib.md5(CSS.encode()).hexdigest()[:8]

ICONS = {
 "events": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="17" rx="3"/><path d="M8 2v4M16 2v4M3 10h18"/></svg>',
 "community": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.4 3.4-5.5 6.5-5.5s5.7 2.1 6.5 5.5"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14.5c2.3.2 4 1.9 4.6 4.5"/></svg>',
 "email": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>',
 "gtm": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19 10 13l4 4 6-8"/><path d="M15 9h5v5"/></svg>',
}

def esc(s): return html.escape(s, quote=True)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\*\w])\*(?!\*)(.+?)\*(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{m.group(2)}"' + (' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "") + f'>{m.group(1)}</a>', s)
    return s

PERSON = {
 "@type": "Person", "@id": SITE + "/#rhys", "name": NAME, "url": SITE + "/",
 "image": SITE + "/assets/og.jpg", "jobTitle": "Marketing Manager",
 "address": {"@type": "PostalAddress", "addressLocality": "Waterlooville", "addressRegion": "Hampshire", "addressCountry": "GB"},
 "worksFor": {"@type": "Organization", "name": "Business Thinking"},
 "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Portsmouth"},
 "hasCredential": [
   {"@type": "EducationalOccupationalCredential", "name": "CIM Level 6 Diploma in Professional and Digital Marketing (Merit)", "recognizedBy": {"@type": "Organization", "name": "Chartered Institute of Marketing"}},
   {"@type": "EducationalOccupationalCredential", "name": "Level 3 Personal Trainer"},
   {"@type": "EducationalOccupationalCredential", "name": "NASM Performance Enhancement Specialist"}],
 "knowsAbout": ["Event marketing", "Sponsorship", "Community marketing", "Email marketing", "Lifecycle marketing", "Marketing automation", "Go-to-market strategy", "Sales enablement", "Product marketing", "B2B marketing", "Sport marketing", "Fitness marketing"],
 "sameAs": [LINKEDIN, SUBSTACK],
}
if EMAIL:
    PERSON["email"] = "mailto:" + EMAIL

def jsonld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in objs)

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def head_nav(current):
    def link(href, label):
        cur = ' aria-current="page"' if current == href else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="/" aria-label="{NAME}, home"><img class="av" src="/assets/avatar.webp" alt="" width="40" height="40">{NAME}</a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))">Menu</button>
<nav class="site-nav" id="nav" aria-label="Main">{link('/work/','Work')}{link('/articles/','Articles')}{link('/about/','About')}<a href="{LINKEDIN}" target="_blank" rel="noopener me">LinkedIn</a><a class="btn" href="{MAILTO}"{CTA_EXT}>{CTA}</a></nav>
</div></header>"""

def contact_block():
    sub = "Email is the quickest way to reach me." if EMAIL else "LinkedIn is the quickest way to reach me."
    ghost = f'<a class="btn-ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>' if EMAIL else f'<a class="btn-ghost" href="{CV}">Download my CV</a>'
    return f"""<section class="contact on-dark" id="contact" aria-labelledby="contact-h"><div class="wrap">
<img class="avatar" src="/assets/avatar.webp" alt="Rhys Hanscombe" width="120" height="120" loading="lazy">
<div><h2 id="contact-h">Let's work together</h2><p>{sub}</p></div>
<div class="actions"><a class="btn" href="{MAILTO}"{CTA_EXT}>{CTA}</a>{ghost}</div>
</div></section>
<footer class="site-foot"><div class="wrap"><span>&copy; {datetime.date.today().year} {NAME}. Marketing for sport, fitness and health.</span>
<nav aria-label="Footer"><a href="/work/">Work</a><a href="/articles/">Articles</a><a href="/about/">About</a><a href="{CV}">CV (PDF)</a><a href="/feed.xml">RSS</a></nav></div></footer>"""

TIP_JS = """<div class="tip" role="tooltip" id="tip"></div><script>(function(){var t=document.getElementById('tip');function show(e){var el=e.currentTarget,r=el.getBoundingClientRect();t.textContent=el.dataset.tip;t.classList.add('on');var w=t.offsetWidth,x=Math.min(Math.max(8,r.left+r.width/2-w/2),innerWidth-w-8),y=r.top-t.offsetHeight-10;if(y<8)y=r.bottom+10;t.style.left=x+'px';t.style.top=y+'px'}function hide(){t.classList.remove('on')}document.querySelectorAll('[data-tip]').forEach(function(el){if(!el.hasAttribute('tabindex'))el.tabIndex=0;el.addEventListener('mouseenter',show);el.addEventListener('focus',show);el.addEventListener('mouseleave',hide);el.addEventListener('blur',hide);el.addEventListener('click',show)});addEventListener('scroll',hide,{passive:true})})();</script>"""

def page(path, title, desc, current, body, extra="", ld=(), og_type="website", image="/assets/og.jpg"):
    url = SITE + "/" + (path[:-10] if path.endswith("index.html") else path)
    doc = f"""<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="author" content="{NAME}"><meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#034AFC">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="alternate" type="application/rss+xml" title="{NAME}: articles" href="/feed.xml">
<link rel="preload" href="/assets/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
{jsonld(*ld)}</head><body>
{head_nav(current)}
<main id="main">{body}</main>
{contact_block()}{TIP_JS}{extra}
</body></html>"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(doc)
    if path != "404.html":
        PAGES.append((url, TODAY))

# ------------------------------------------------------------------ chart helpers
def hbars(rows, scale):
    """rows: (label, value, shown, target or None, tooltip, use_orange)"""
    out = ['<div class="hbars">']
    for label, value, shown, target, tip, alt in rows:
        w = value / scale * 100
        t = f'<span class="tgt" style="left:{target/scale*100:.1f}%"></span>' if target else ""
        sub = f"Target {target:,}" if target else ""
        out.append(f'<div class="hbar"><div class="lab"><span>{label}</span><span>{sub}</span></div>'
                   f'<div class="track">{t}<span class="fill{" alt" if alt else ""}" style="width:{w:.1f}%" data-tip="{esc(tip)}"></span><span class="v">{shown}</span></div></div>')
    out.append("</div>")
    return "".join(out)

def data_table(headers, rows):
    th = "".join(f"<th>{h}</th>" for h in headers)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<details class="data"><summary>Show as a table</summary><table><tr>{th}</tr>{tr}</table></details>'

def cols(items, maxv):
    """items: (label, value, shown, tooltip, use_orange)"""
    bars = "".join(f'<div class="col"><span class="v">{shown}</span><span class="bar{" muted" if m else ""}" style="height:{v/maxv*82:.1f}%" data-tip="{esc(tip)}"></span></div>' for l, v, shown, tip, m in items)
    labels = "".join(f"<span>{l}</span>" for l, *_ in items)
    return f'<div class="cols">{bars}</div><div class="col-labels">{labels}</div>'

exec(open(os.path.join(OUT, "content/pages.py")).read())
