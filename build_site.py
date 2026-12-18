"""Builds rhyshanscombe.com as plain HTML into this folder.
Edit the content below, then run: python3 build_site.py"""
import os, re, html

OUT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "rhyshanscombe34@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/rhyshanscombe/"
SUBSTACK = "https://rhyshanscombemarketing.substack.com"
CV = "/assets/Rhys_Hanscombe_CV.pdf"

CSS = r"""
@font-face{font-family:Montserrat;src:url(/assets/montserrat.woff2) format('woff2');font-weight:100 900;font-display:swap}
@font-face{font-family:'Barlow Condensed';src:url(/assets/barlow-condensed-latin-600-normal.woff2) format('woff2');font-weight:600;font-display:swap}
@font-face{font-family:'Barlow Condensed';src:url(/assets/barlow-condensed-latin-700-normal.woff2) format('woff2');font-weight:700;font-display:swap}
:root{--blue:#034AFC;--blue-deep:#0236B8;--orange:#FF7A1F;--ink:#000012;--paper:#FFFFFF;--mist:#EEF3FE;--rule:#D5DEF5;--muted:#4A4F66;
--display:'Barlow Condensed','Arial Narrow',sans-serif;--body:Montserrat,system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
body{font-family:var(--body);color:var(--ink);font-size:17px;line-height:1.65;background:var(--paper);-webkit-font-smoothing:antialiased}
a{color:inherit}
img{max-width:100%;display:block}
:focus-visible{outline:3px solid var(--orange);outline-offset:3px}
.wrap{max-width:1160px;margin:0 auto;padding:0 28px}
.measure{max-width:68ch}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:16px;background:#fff;padding:8px 12px;z-index:99}

/* header */
.site-head{background:var(--blue);color:#fff}
.site-head .wrap{display:flex;align-items:center;justify-content:space-between;height:78px;gap:20px}
.brand{font-family:var(--display);font-weight:700;font-size:26px;letter-spacing:.2px;text-decoration:none;text-transform:uppercase}
.brand span{color:var(--orange)}
.site-nav{display:flex;align-items:center;gap:28px;font-size:15px;font-weight:600}
.site-nav a{text-decoration:none;padding:6px 0;border-bottom:2px solid transparent}
.site-nav a:hover,.site-nav a[aria-current=page]{border-bottom-color:var(--orange)}
.site-nav .btn{border:0;padding:11px 18px}
.menu-btn{display:none;background:none;border:2px solid #fff;color:#fff;font:600 14px var(--body);padding:8px 14px;border-radius:3px;cursor:pointer}

.btn{display:inline-block;background:var(--orange);color:var(--ink);text-decoration:none;font-weight:700;font-size:15px;padding:14px 24px;border-radius:3px;transition:background .15s}
.btn:hover{background:#ff9246}
.btn-line{display:inline-block;color:#fff;text-decoration:none;font-weight:700;font-size:15px;padding:12px 22px;border:2px solid rgba(255,255,255,.7);border-radius:3px}
.btn-line:hover{border-color:#fff;background:rgba(255,255,255,.08)}

/* hero */
.hero{background:var(--blue);color:#fff;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.65fr);gap:24px;align-items:end;min-height:560px}
.hero-copy{padding:56px 0 84px}
.kicker{font-size:15px;font-weight:600;color:#C9D8FF;margin-bottom:18px}
.hero h1{font-family:var(--display);font-weight:700;text-transform:uppercase;font-size:clamp(52px,8.4vw,108px);line-height:.9;letter-spacing:-.5px}
.hero p.lead{font-size:19px;line-height:1.6;max-width:34em;margin:26px 0 34px;color:#E6EDFF}
.actions{display:flex;gap:14px;flex-wrap:wrap}
.portrait{position:relative;align-self:end;justify-self:end;width:100%;max-width:380px}
.portrait::before{content:"";position:absolute;left:12%;right:-40px;bottom:0;height:72%;background:var(--blue-deep);border-top:8px solid var(--orange)}
.portrait img{position:relative;width:100%;height:auto}

/* sections */
.band{padding:96px 0}
.band.mist{background:var(--mist)}
h2{font-family:var(--display);font-weight:700;text-transform:uppercase;font-size:clamp(38px,4.6vw,56px);line-height:.95;letter-spacing:-.2px;margin-bottom:14px}
.intro{color:var(--muted);max-width:40em;margin-bottom:40px}
h3{font-size:19px;line-height:1.35;font-weight:700;margin-bottom:8px}

/* results board: the signature element */
.board{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
.board caption{text-align:left}
.board th{font-size:14px;font-weight:600;color:var(--muted);text-align:left;padding:0 16px 12px 0;border-bottom:2px solid var(--ink)}
.board td{padding:20px 16px 20px 0;border-bottom:1px solid var(--rule);vertical-align:middle}
.board .what{font-weight:600;width:34%}
.board .what small{display:block;font-weight:500;color:var(--muted);font-size:14px}
.board .num{font-family:var(--display);font-weight:700;font-size:46px;line-height:1;color:var(--blue);width:13%;white-space:nowrap}
.board .tgt{font-family:var(--display);font-weight:600;font-size:24px;color:var(--muted);width:11%}
.bar{position:relative;height:14px;background:var(--mist);border-radius:2px}
.bar i{position:absolute;left:0;top:0;bottom:0;background:var(--blue);border-radius:2px}
.bar i.over{background:linear-gradient(90deg,var(--blue) 0,var(--blue) var(--t),var(--orange) var(--t))}
.bar b{position:absolute;top:-6px;bottom:-6px;width:2px;background:var(--ink)}
.bar-note{font-size:13px;color:var(--muted);margin-top:8px}
.legend{display:flex;gap:22px;font-size:13px;color:var(--muted);margin-top:18px;flex-wrap:wrap}
.legend span::before{content:"";display:inline-block;width:12px;height:12px;margin-right:7px;vertical-align:-1px;border-radius:2px;background:var(--blue)}
.legend .l-over::before{background:var(--orange)}
.legend .l-tgt::before{width:2px;background:var(--ink)}

/* skills */
.skills{display:grid;grid-template-columns:repeat(4,1fr);gap:36px}
.skills div{border-top:4px solid var(--blue);padding-top:20px}
.skills p{font-size:16px;color:var(--muted)}

/* work rows */
.work-list{list-style:none;border-top:2px solid var(--ink)}
.work-list li{border-bottom:1px solid var(--rule)}
.work-list a{display:grid;grid-template-columns:200px 1fr 180px;gap:32px;align-items:center;padding:34px 0;text-decoration:none}
.work-list .metric{font-family:var(--display);font-weight:700;font-size:76px;line-height:.85;color:var(--blue)}
.work-list .metric small{display:block;font-family:var(--body);font-size:14px;font-weight:600;color:var(--muted);margin-top:10px;line-height:1.35}
.work-list .tag{font-size:14px;font-weight:600;color:var(--blue);margin-bottom:6px}
.work-list h3{font-size:22px}
.work-list p{color:var(--muted);font-size:16px}
.work-list .go{justify-self:end;font-weight:700;font-size:15px;border-bottom:2px solid var(--orange);padding-bottom:2px}
.work-list a:hover h3{color:var(--blue)}

/* sport */
.sport{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.facts{list-style:none;margin-top:26px;border-top:1px solid var(--rule)}
.facts li{display:grid;grid-template-columns:140px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid var(--rule);font-size:16px}
.facts b{font-family:var(--display);font-weight:700;font-size:24px;line-height:1.1;color:var(--blue);text-transform:uppercase}
.kart{background:var(--blue);padding:56px 40px 40px;border-bottom:8px solid var(--orange)}
.kart img{width:100%;max-width:380px;margin:0 auto}
.kart p{color:#C9D8FF;font-size:14px;margin-top:18px;text-align:center}

/* contact */
.contact{background:var(--ink);color:#fff;padding:88px 0}
.contact .wrap{display:grid;grid-template-columns:1.3fr .7fr;gap:40px;align-items:end}
.contact h2{font-size:clamp(40px,5.4vw,68px)}
.contact p{color:#C9CCE0;max-width:34em}
.contact .actions{justify-content:flex-end}
.contact .btn-line{border-color:rgba(255,255,255,.5)}
.site-foot{background:var(--ink);color:#9DA2BD;font-size:14px;padding:0 0 36px}
.site-foot .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;border-top:1px solid #23253A;padding-top:24px}
.site-foot a{text-decoration:none;margin-left:22px}.site-foot a:hover{color:#fff}

/* page hero */
.page-hero{background:var(--blue);color:#fff;padding:64px 0 72px}
.about-hero{padding-bottom:0;overflow:hidden}.about-hero .wrap>div:first-child{padding-bottom:72px}.about-hero .portrait{max-width:300px}
.page-hero h1{font-family:var(--display);font-weight:700;text-transform:uppercase;font-size:clamp(44px,6.6vw,84px);line-height:.92;max-width:15em}
.page-hero .lead{font-size:19px;color:#E6EDFF;margin-top:22px;max-width:40em}
.crumb{font-size:15px;font-weight:600;color:#C9D8FF;margin-bottom:18px}
.crumb a{text-decoration:none;border-bottom:1px solid rgba(255,255,255,.4)}

/* case study */
.progress{position:fixed;top:0;left:0;height:4px;background:var(--orange);width:0;z-index:50}
.cs{display:grid;grid-template-columns:300px minmax(0,1fr);gap:64px;padding:72px 28px 96px}.cs>*{min-width:0}
.glance{position:sticky;top:24px;align-self:start;background:var(--mist);padding:26px 24px;border-top:6px solid var(--blue)}
.glance h2{font-size:30px;margin-bottom:12px}
.glance dl{font-size:15px}
.glance dt{font-weight:700;margin-top:14px}
.glance dd{color:var(--muted)}
.prose{max-width:68ch;min-width:0}
.prose h2{font-size:38px;margin:52px 0 14px}
.prose h2:first-child{margin-top:0}
.prose p+p{margin-top:14px}
.prose ul{padding-left:22px;margin:12px 0}
.prose li{margin:8px 0}
.prose .board{margin:10px 0 6px}
.prose .board .num{font-size:36px}
.next{display:flex;justify-content:space-between;gap:20px;margin-top:64px;padding-top:24px;border-top:2px solid var(--ink);font-weight:700}
.next a{text-decoration:none;border-bottom:2px solid var(--orange)}

/* about */
.about-hero .wrap{display:grid;grid-template-columns:1.4fr .6fr;gap:48px;align-items:end}

.timeline{list-style:none;border-left:3px solid var(--blue);margin-left:8px}
.timeline li{position:relative;padding:0 0 30px 34px}
.timeline li::before{content:"";position:absolute;left:-10px;top:6px;width:17px;height:17px;border-radius:50%;background:#fff;border:3px solid var(--blue)}
.timeline li.now::before{background:var(--orange);border-color:var(--orange)}
.timeline .yr{font-family:var(--display);font-weight:700;font-size:26px;line-height:1.1;color:var(--blue)}
.timeline p{color:var(--muted);font-size:16px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:64px}
.quals{list-style:none;border-top:2px solid var(--ink)}
.quals li{padding:14px 0;border-bottom:1px solid var(--rule);font-size:16px}
.quals b{display:block}


/* expandable results rows */
.board .row-btn{all:unset;cursor:pointer;display:block;width:100%}
.board .row-btn:focus-visible{outline:3px solid var(--orange);outline-offset:4px}
.board .row-btn .what-t::after{content:"+";display:inline-block;margin-left:10px;width:20px;height:20px;line-height:18px;text-align:center;border:2px solid var(--blue);border-radius:50%;color:var(--blue);font-weight:700;font-size:14px;transition:transform .2s}
.board .row-btn[aria-expanded=true] .what-t::after{transform:rotate(45deg)}
.board tr.open td{border-bottom-color:transparent}
.board tr.detail td{padding:0 0 22px;border-bottom:1px solid var(--rule)}
.board tr.detail p{max-width:62ch;color:var(--muted);font-size:16px;border-left:4px solid var(--orange);padding-left:16px}
.board tr.detail a{font-weight:700;color:var(--blue)}
.board tr[hidden]{display:none!important}
.hint{font-size:14px;color:var(--muted);margin-top:-26px;margin-bottom:26px}

/* off the clock gallery */
.gallery{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:56px;align-items:center}
.tabs{display:flex;gap:8px;margin:26px 0 22px;flex-wrap:wrap}
.tab{font:600 15px var(--body);background:#fff;color:var(--ink);border:2px solid var(--rule);padding:10px 18px;border-radius:3px;cursor:pointer}
.tab[aria-selected=true]{background:var(--blue);border-color:var(--blue);color:#fff}
.tab:hover{border-color:var(--blue)}
.panel p{font-size:17px}
.stage{position:relative;aspect-ratio:4/3;background:var(--ink);overflow:hidden;border-bottom:8px solid var(--orange)}
.stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .35s}
.stage img.on{opacity:1}
.stage figcaption{position:absolute;left:0;bottom:0;background:var(--ink);color:#fff;font-size:14px;font-weight:600;padding:8px 14px}

/* case study figures + lightbox */
.shot{margin:28px 0 8px}
.shot button{all:unset;cursor:zoom-in;display:block;border:1px solid var(--rule);box-shadow:0 1px 0 var(--rule)}
.shot button:focus-visible{outline:3px solid var(--orange);outline-offset:3px}
.shot figcaption{font-size:15px;color:var(--muted);margin-top:10px}
.shot figcaption b{color:var(--ink)}
dialog.lightbox{border:0;padding:0;background:transparent;max-width:94vw;max-height:94vh;margin:auto}
dialog.lightbox::backdrop{background:rgba(0,0,18,.88)}
dialog.lightbox img{max-width:94vw;max-height:86vh;width:auto;height:auto}
dialog.lightbox button{position:fixed;top:16px;right:16px;font:700 15px var(--body);background:var(--orange);color:var(--ink);border:0;padding:10px 16px;border-radius:3px;cursor:pointer}
.about-photo{margin-top:40px;border-bottom:8px solid var(--orange);max-width:420px}

@media (max-width:900px){
 .gallery{grid-template-columns:1fr;gap:28px}
 .hint{margin-top:-20px}
 body{font-size:16px}
 .menu-btn{display:block}
 .site-nav{display:none;position:absolute;top:70px;left:16px;right:16px;flex-direction:column;align-items:flex-start;background:var(--ink);padding:22px;gap:14px;z-index:40}
 .site-nav.open{display:flex}
 .site-head{position:relative}
 .hero .wrap{grid-template-columns:1fr;min-height:0}
 .hero-copy{padding:40px 0 8px}
 .portrait{justify-self:center;max-width:260px}
 .portrait::before{right:-20px}
 .band{padding:64px 0}
 .skills{grid-template-columns:1fr 1fr;gap:28px}
 .board thead{display:none}
 .board tr{display:grid;grid-template-columns:auto 1fr;gap:4px 16px;padding:18px 0;border-bottom:1px solid var(--rule)}
 .board td{border:0;padding:0;width:auto!important}
 .board .what{grid-column:1/-1}
 .board .bar-cell{grid-column:1/-1;padding-top:8px}
 .board,.board tbody{display:block}
 .board .tgt:empty{display:none}
 .board .tgt::before{content:"Target ";font-family:var(--body);font-size:13px;font-weight:600}
 .work-list a{grid-template-columns:1fr;gap:10px;padding:28px 0}
 .work-list .go{justify-self:start}
 .sport,.contact .wrap,.two,.about-hero .wrap{grid-template-columns:1fr}
 .contact .actions{justify-content:flex-start}
 .about-hero .wrap>div:first-child{padding-bottom:8px}.about-hero .portrait{justify-self:center;max-width:220px}
 .cs{grid-template-columns:minmax(0,1fr);gap:36px;padding:48px 20px 72px}
 .glance{position:static}
 .facts li{grid-template-columns:110px 1fr}
}
@media (max-width:520px){.skills{grid-template-columns:1fr}}
"""

def head_nav(current):
    def link(href, label):
        cur = ' aria-current="page"' if current == href else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="/">Rhys Hanscombe<span>.</span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))">Menu</button>
<nav class="site-nav" id="nav">{link('/work/','Work')}{link('/about/','About')}<a href="{SUBSTACK}" target="_blank" rel="noopener">Articles</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn" href="mailto:{EMAIL}">Email me</a></nav>
</div></header>"""

CONTACT = f"""<section class="contact" id="contact"><div class="wrap">
<div><h2>Let's work together</h2>
<p>Email is the quickest way to reach me.</p></div>
<div class="actions"><a class="btn" href="mailto:{EMAIL}">Email me</a><a class="btn-line" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>
</div></section>
<footer class="site-foot"><div class="wrap"><span>Marketing for sport, fitness and health.</span><span><a href="/work/">Work</a><a href="/about/">About</a><a href="{CV}">CV (PDF)</a><a href="{SUBSTACK}">Articles</a></span></div></footer>"""

def page(path, title, desc, current, body, extra=""):
    doc = f"""<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://rhyshanscombe.com/assets/og.jpg"><meta name="theme-color" content="#034AFC">
<link rel="icon" href="/assets/favicon.svg">
<link rel="preload" href="/assets/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css"></head><body>
{head_nav(current)}
<main id="main">{body}</main>
{CONTACT}{extra}
</body></html>"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(doc)

def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

def bar(result, target, scale):
    """Horizontal bar: result against target, on a shared scale."""
    r = min(result / scale * 100, 100)
    if target is None:
        return f'<div class="bar"><i style="width:{r:.1f}%"></i></div>'
    t = target / scale * 100
    if result > target:
        tpct = target / result * 100
        return f'<div class="bar"><i class="over" style="width:{r:.1f}%;--t:{tpct:.1f}%"></i><b style="left:{t:.1f}%"></b></div>'
    return f'<div class="bar"><i style="width:{r:.1f}%"></i><b style="left:{t:.1f}%"></b></div>'

_bid=[0]
def board(rows, head=True, details=None):
    """rows: (what, sub, shown, target_label, result, target, scale). details: optional list of html per row."""
    out = ['<table class="board">']
    if head:
        out.append('<thead><tr><th>What</th><th>Result</th><th>Target</th><th>Against target</th></tr></thead>')
    out.append("<tbody>")
    for i, (what, sub, shown, tlabel, result, target, scale) in enumerate(rows):
        b = bar(result, target, scale) if scale else ""
        if details and details[i]:
            _bid[0] += 1; d = f"d{_bid[0]}"
            label = f'<button class="row-btn" aria-expanded="false" aria-controls="{d}"><span class="what-t">{inline(what)}</span><small>{inline(sub)}</small></button>'
            out.append(f'<tr><td class="what">{label}</td><td class="num">{shown}</td><td class="tgt">{tlabel}</td><td class="bar-cell">{b}</td></tr>')
            out.append(f'<tr class="detail" id="{d}" hidden><td colspan="4"><p>{details[i]}</p></td></tr>')
        else:
            out.append(f'<tr><td class="what">{inline(what)}<small>{inline(sub)}</small></td><td class="num">{shown}</td><td class="tgt">{tlabel}</td><td class="bar-cell">{b}</td></tr>')
    out.append("</tbody></table>")
    return "\n".join(out)

# ---------------- case studies ----------------
CASES = [
 dict(slug="on-demand-course", metric="76", metric_sub="sign-ups in the first 24 hours", tag="Lifecycle email",
  title="Turning a live training into an on-demand course",
  short="I turned a live training into an on-demand course, then built follow-up emails that change with each learner's progress.",
  outcome="I proposed, produced and launched an on-demand version of our free live training. Then I built a 14-email follow-up series that changes with each learner's progress. 76 people signed up in the first 24 hours.",
  glance=[("Result","76 sign-ups in the first 24 hours. 53% of sign-ups had finished the course at the time of reporting."),("Organisation","Business Thinking, a UK data consultancy"),("Audience","Data practitioners whose organisations are weighing up Data Vault"),("My role","Everything from the proposal and recording to the launch. Then I planned the follow-up, wrote all 14 emails and built the automation."),("Team","Our CEO taught and reviewed the course. A graphic designer helped with visuals."),("Timeline","Recorded on 25 June 2026 and launched on 22 September 2026. Follow-up built in October 2026.")],
  results=[("Sign-ups in the first 24 hours","Launched mostly to our own list","76","",76,None,None),
           ("Course completion","Share of sign-ups who finished, at the time of reporting","53%","",53,None,100),
           ("Landing page users","First reporting period","135","",135,None,None),
           ("Course length","Edited down from two hours","80 min","",80,None,None)],
  body="""## The problem
Since 2020, we'd run a free two-hour live introduction about every two weeks. Fewer than half of those who registered usually came, and some sessions had five or six people. The 3pm start ruled out people in other time zones. Each session took about two hours of the CEO's time and two hours of my admin.
## What I decided, and why
An on-demand course would let people learn when it suited them. It would give everyone the same lesson, free up the CEO and show us where people stopped.
The course is mainly for practitioners. They don't sign off projects, but they can make the case to the people who do. So I set a second goal: help each learner make that case to their leaders.
## What I did
**Made the content.** I recorded the session in our podcast studio and edited it from two hours down to 80 minutes. I split it into 14 short videos across two parts and added quizzes.
**Built the course.** I set it up on our website. Each sign-up alerts our sales team, and I can see where each learner stops.
**Launched it.** I pitched it as a free introduction from an expert, giving people the business context to explain the idea to colleagues. I launched it through our email list, LinkedIn and our community forum.
**Built the follow-up.** I planned three journeys, based on where each person had got to:
- **Not started (4 emails):** one short teaching idea per email, to get them to press play.
- **In progress (4 emails):** the work problems the course prepares them for, to get them to finish.
- **Finished (6 emails):** a brief they can forward to their manager, a first project plan and proof from a client project. Then an offer.
I connected the website to Mailchimp through Zapier. Each person's progress sets a tag, and the tag decides their journey, so people move on as they progress. Good-fit leads are offered a call with our business development lead. Everyone else is offered our paid two-day course.
[[IMG:cs-course-page.webp|Landing page|It sold the course as a free expert introduction to help learners explain Data Vault at work.]]
## Results
[[RESULTS]]
## What these numbers do and don't show
We launched mostly to our own email list, so this was a warm audience. The numbers show sign-ups and completion. They don't show what people learnt, or any pipeline or revenue. The follow-up series is too new to judge.
## What I learned
Editing a long technical recording takes far longer than it looks. Mine took about a month, so next time I'd book it in as a fixed block. My next step is to use the drop-off data to improve the weakest videos.
## How this transfers to sport
- **Lifecycle emails.** Not started, in progress and finished is the same split a fitness app or training plan uses to get people going, keep them going and offer the next step.
- **Next steps by fit.** Sending good-fit leads one offer and everyone else another is how a gym or app moves members to the right upgrade."""),
 dict(slug="stadium-community-launch", metric="170", metric_sub="registrations, with three sponsors", tag="Community and sponsorship",
  title="Launching a data community at a football stadium",
  short="I launched a renamed community at Brentford's Gtech Community Stadium, with sponsor deals that ran all year.",
  outcome="Three sponsors, 170 registrations and 86 attendees at Brentford's Gtech Community Stadium.",
  glance=[("Result","Three sponsors, 170 registrations and 86 attendees. 85 new members joined in the six months after the launch, against 57 in the six months before."),("Organisation","Data Community (formerly Data Vault User Group), run by Business Thinking, a data consultancy"),("Audience","Data engineers, analysts and data leaders"),("Period","August 2025 to January 2026. The event ran on 26 January 2026."),("My role","Event marketing, venue selection, booking speakers, building the agenda, sponsor relationships and on-site coordination"),("Team","Colleagues handled design and purchasing. A designer and our business operations manager helped shape the sponsor proposal. The CEO approved the venue.")],
  results=[("Registrations","Target set before launch","170","200",170,200,220),
           ("Attendees","About half of those who registered","86","",86,None,None),
           ("New community members","Six months after the launch, against 57 in the six months before","85","57 before",85,57,100),
           ("Sponsors","Sponsorship target met","3","",3,None,None)],
  body="""## The problem
Data Vault User Group had run since 2018, and I'd managed it since April 2024. It had about 4,400 Meetup members and 900 forum users. But the name tied it to one technical method, and we wanted to reach a wider audience. So we renamed it Data Community.
A new name needs a launch that wins the trust of new people. Our goal was awareness and trust, with no push for sales. We set a target of 200 registrations, with sponsors covering the cost so entry could be free.
## What I decided, and why
New people would only come for a great venue and speakers. So I looked at London venues that were easy to reach and put forward Brentford's Gtech Community Stadium. I visited it with two colleagues before the CEO signed it off.
I found new speakers at industry conferences, so the talks went beyond Data Vault into business and AI.
For sponsors, I wanted more than a logo on the day. So each package paired the event with a year of community access, with webinars and posts to members.
## What I did
**Secured sponsors.** I helped write the proposal, hosted pitch calls and managed each sponsor relationship.
**Ran the campaign.** I owned the landing page, email, LinkedIn and outreach to clients and past attendees. That included people from the conferences I'd helped run in 2023 and 2024.
**Nurtured attendees.** Free events lose people between sign-up and the day. So I built an email journey with speaker intros, the agenda and travel tips. Emails went fortnightly, then weekly, with reminders the week and day before.
**Ran the day.** I helped at the front desk, kept sponsors and the schedule on track, and briefed the AV team so we could reuse the talks.
[[IMG:cs-stadium-page.webp|Landing page|It led with the venue and the speakers, because those were what would bring in new people.]]
## Results
[[RESULTS]]
Sign-ups by source: email 93, LinkedIn 40, website 33 (166 of 170 tracked).
## What these numbers do and don't show
We missed the registration target by 30. About half of the people who registered didn't come. Email drove more than half of the sign-ups, so our existing list did most of the work. New members rose after the launch. Other work ran at the same time, so I can't credit all of that growth to the event. We didn't track sales because sales weren't the goal.
## What I learned
A registration doesn't mean someone will turn up, even with good reminders. Next time I'd set a turn-up target at the start. I'd also ask people to confirm a few days before.
## How this transfers to sport
- **Partnerships.** I've built and sold partner deals that run all year, well past one event. That's the same job as a club or race selling a season-long deal.
- **Matchday operations.** I ran an event inside a football stadium, from choosing the venue to the front desk and keeping sponsors on schedule. That's everyday work for a club or event team.
- **Retention.** Turning a one-off attendee into a member is the same job as turning a first-time entrant into a club runner."""),
 dict(slug="virtual-conference", metric="280", metric_sub="registrations against a target of 150", tag="Events",
  title="Moving a conference online in two months",
  short="I proposed and led the switch from an in-person conference to a free two-day online event, with £0 ad spend.",
  outcome="I proposed and led the switch from an in-person conference to a free two-day virtual event. 280 people registered against a target of 150, and 171 attended.",
  glance=[("Result","280 registrations against a target of 150, and 171 attendees (61%). 32 attendees matched our ideal customer profile and went to our sales team. We spent nothing on advertising."),("Organisation","Data Community, supported by Business Thinking, a UK data consultancy"),("Event","2 and 3 September 2026, 11am to 5pm BST each day"),("Audience","CIOs, CTOs, heads of data and other senior decision-makers"),("My role","I proposed the change of format, then led the marketing and delivery, from the campaign to live production and the handover to sales"),("Signed off by","CEO"),("Worked with","A designer, two colleagues who hosted, external speakers and our sales manager")],
  results=[("Registrations","Free places, from 39 countries","280","150",280,150,300),
           ("Attendees","Each person counted once across both days","171","",171,None,None),
           ("Ideal-customer contacts","Attendees passed to sales; none is pipeline yet","32","",32,None,None),
           ("Ad spend","All promotion was organic","£0","",0,None,None)],
  body="""## The problem
We'd planned an in-person conference at Royal Holloway, as we had in 2023 and 2024. By late June, ticket and sponsor sales were too low to make it work in person. We also wanted senior people from abroad, including North America. An event near London asked them to fly in.
## What I did, and why
**Handled the change with care.** Ticket holders got clear updates, full refunds and a place online. All but one speaker agreed to present online.
**Ran the campaign.** I owned email and LinkedIn across our company pages and the CEO's profile. I wrote the registration page and worked with the designer to finish it.
**Designed the day.** Six hours of back-to-back talks is a lot to ask. So two colleagues hosted short discussions between speakers, and I built and hosted a 30-minute quiz from the talks. I ran the broadcast from my laptop with sponsor overlays and QR codes.
**Fixed a problem mid-campaign.** Four weeks in, with about 100 people registered, I found our confirmation emails weren't arriving. People had no joining link or calendar invite. I set up weekly exports and sent my own reminders with links and calendar buttons.
**Handed over to sales.** I checked who came against our ideal customer profile and passed the 32 best matches to our sales manager. I also surveyed attendees and non-attendees, and we recorded every session to reuse.
[[IMG:cs-conference-page.webp|Event page|The conference page, with the sponsors who backed it.]]
[[IMG:cs-conference-stream.webp|Session page|Each talk got its own page with the recording, sponsor overlays and QR codes from the live stream.]]
## Results
[[RESULTS]]
## What these numbers do and don't show
Registrations count everyone who signed up for a free place. Attendees count each person once, whether they joined on one day or both. The 32 contacts are attendees who matched our ideal customer profile. Sales are following them up, and none has become pipeline yet. The event was free and online, so these numbers won't match a paid, in-person conference.
## What I learned
- Test the whole journey from an outside email account before launch: sign-up, confirmation, calendar entry and joining.
- Write the backup joining email before the event starts.
- Decide how to count each person once at the start, so it's easy to see who came back on day two.
- Run the broadcast on a platform built for webinars.
## How this transfers to sport
- **Changing format.** When a race or event has to move or change, the job is the same: refunds, clear updates and keeping people on board.
- **Turn-up.** Getting registrants to join is the same problem as getting entrants to the start line.
- **Live delivery.** Streamed classes and virtual challenges need the same mix of tech, hosting and looking after people."""),
]

def md(text, results_html=""):
    out, inlist = [], False
    for line in text.strip().split("\n"):
        if line.strip() == "[[RESULTS]]":
            if inlist: out.append("</ul>"); inlist = False
            out.append(results_html); continue
        if line.startswith("- "):
            if not inlist: out.append("<ul>"); inlist = True
            out.append(f"<li>{inline(line[2:])}</li>"); continue
        if inlist: out.append("</ul>"); inlist = False
        if line.startswith("[[IMG:"):
            src, title, cap = line[6:-2].split("|")
            out.append(f'<figure class="shot"><button data-full="/assets/{src}" aria-label="Enlarge: {html.escape(title)}"><img src="/assets/{src}" alt="{html.escape(title)}" loading="lazy"></button><figcaption><b>{inline(title)}.</b> {inline(cap)}</figcaption></figure>'); continue
        if line.startswith("## "): out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    if inlist: out.append("</ul>")
    return "\n".join(out)

def work_list():
    rows = []
    for c in CASES:
        rows.append(f"""<li><a href="/work/{c['slug']}/"><div class="metric">{c['metric']}<small>{c['metric_sub']}</small></div>
<div><div class="tag">{c['tag']}</div><h3>{inline(c['title'])}</h3><p>{inline(c['short'])}</p></div><span class="go">Read the case study</span></a></li>""")
    return '<ul class="work-list">' + "\n".join(rows) + "</ul>"

# ---------------- Home ----------------
ROWS_JS = """<script>document.querySelectorAll('.row-btn').forEach(function(b){b.addEventListener('click',function(){var d=document.getElementById(b.getAttribute('aria-controls'));var open=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',open);d.hidden=!open;b.closest('tr').classList.toggle('open',open)})});</script>"""
TABS_JS = """<script>(function(){var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));function sel(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on});document.querySelectorAll('.stage img').forEach(function(i){i.classList.toggle('on',i.dataset.for===t.id)})}tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t)});t.addEventListener('keydown',function(e){var n=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!n)return;var x=tabs[(i+n+tabs.length)%tabs.length];sel(x);x.focus()})})})();</script>"""
LIGHTBOX_JS = """<dialog class="lightbox" aria-label="Enlarged image"><button type="button">Close</button><img alt=""></dialog><script>(function(){var d=document.querySelector('dialog.lightbox');if(!d)return;var im=d.querySelector('img');document.querySelectorAll('.shot button').forEach(function(b){b.addEventListener('click',function(){im.src=b.dataset.full;im.alt=b.querySelector('img').alt;d.showModal()})});d.querySelector('button').addEventListener('click',function(){d.close()});d.addEventListener('click',function(e){if(e.target===d)d.close()})})();</script>"""
HOME_DETAILS = [
 'I proposed moving our in-person conference online, then promoted it in two months. 171 people attended (61%), and 32 matched our ideal customer. <a href="/work/virtual-conference/">Read the case study</a>',
 'I missed the 200 target by 30, and 86 people came on the day. Three sponsors covered the cost, so entry was free. <a href="/work/stadium-community-launch/">Read the case study</a>',
 'Twelve monthly online meetups, the Brentford launch and the two-day conference. I booked all 22 speakers for 29 talks. 1,321 registrations and 594 live attendances in total.',
 'Launched mostly to our own email list. 53% of sign-ups finished the course, and follow-up emails change with each learner\'s progress. <a href="/work/on-demand-course/">Read the case study</a>',
 'Thirty-minute episodes recorded with each month\'s meetup speaker. I built the studio in 2026 and run the recording and editing.',
]
HOME_BOARD = board([
 ("Online conference registrations","Moved online in two months, £0 ad spend","280","150",280,150,300),
 ("Stadium launch registrations","Community launch at Brentford FC, three sponsors","170","200",170,200,300),
 ("Events run in 2026","Monthly meetups, a stadium launch and a two-day conference","14","",14,None,None),
 ("Course sign-ups in 24 hours","Free on-demand course, 53% completion","76","",76,None,None),
 ("Podcast episodes","Recorded with our meetup speakers since November 2024","58","",58,None,None),
], details=HOME_DETAILS)

page("index.html", "Rhys Hanscombe | Marketing for sport, fitness and health",
 "Marketing Manager in Hampshire. Events, community, email and go-to-market.", "/", extra=ROWS_JS+TABS_JS, body=f"""<section class="hero"><div class="wrap">
<div class="hero-copy"><p class="kicker">Marketing Manager, Hampshire</p>
<h1>I help brands win an audience and keep it.</h1>
<p class="lead">I run events and communities, build email journeys and plan how new services go to market. I've done it for three B2B brands over four years. Next, I want to do it in sport, fitness and health.</p>
<div class="actions"><a class="btn" href="/work/">See my work</a><a class="btn-line" href="{CV}">Download my CV</a></div></div>
<div class="portrait"><img src="/assets/rhys.webp" alt="Rhys Hanscombe" width="463" height="647"></div>
</div></section>

<section class="band"><div class="wrap">
<h2>The results so far</h2>
<p class="intro">Real numbers from my own campaigns, including the one where I missed the target.</p>
<p class="hint">Select a row to see the story behind the number.</p>
{HOME_BOARD}
<div class="legend"><span>Result</span><span class="l-over">Above target</span><span class="l-tgt">Target</span></div>
</div></section>

<section class="band mist"><div class="wrap">
<h2>What I do</h2>
<p class="intro">Four things I do every week, and would bring to your team.</p>
<div class="skills">
<div><h3>Events and sponsorship</h3><p>I plan, promote and run events, from monthly online meetups to two-day conferences. I book the speakers, pitch sponsors and plan the year's industry events against a budget.</p></div>
<div><h3>Community</h3><p>I run a forum of about 1,000 data professionals and its monthly meetups. I fill the seats and hand the right people to sales.</p></div>
<div><h3>Email and lifecycle</h3><p>I build email journeys that move people from sign-up to finish, automated with Mailchimp and Zapier.</p></div>
<div><h3>Go-to-market and sales enablement</h3><p>I research new markets, build buyer personas and plan launches with technical and leadership teams. Then I give sales the decks and case studies to sell.</p></div>
</div></div></section>

<section class="band"><div class="wrap">
<h2>Case studies</h2>
<p class="intro">What I did, what happened and how it would work in sport.</p>
{work_list()}
</div></section>

<section class="band mist"><div class="wrap gallery">
<div><h2>Why sport, fitness and health</h2>
<p>I'm the customer these brands sell to. I'm a Level 3 Personal Trainer, I studied sports science and I finished my first 50 km ultra in October 2026.</p>
<div class="tabs" role="tablist" aria-label="Outside of work">
<button class="tab" role="tab" id="t-foot" aria-selected="true" aria-controls="p-foot">Football</button>
<button class="tab" role="tab" id="t-kart" aria-selected="false" aria-controls="p-kart" tabindex="-1">Racing</button>
<button class="tab" role="tab" id="t-race" aria-selected="false" aria-controls="p-race" tabindex="-1">Race day</button>
</div>
<div class="panel" role="tabpanel" id="p-foot" aria-labelledby="t-foot"><p>Before marketing, I kept the pitches at Portsmouth FC. This time I was on one, at Fratton Park.</p></div>
<div class="panel" role="tabpanel" id="p-kart" aria-labelledby="t-kart" hidden><p>I've raced karts since 2022, in club races and the British Universities Karting Championship.</p></div>
<div class="panel" role="tabpanel" id="p-race" aria-labelledby="t-race" hidden><p>Race day in my Hanscombe Racing helmet. Karting taught me to prepare well and review every session.</p></div>
</div>
<figure class="stage" aria-live="polite">
<img class="on" data-for="t-foot" src="/assets/football-1600.webp" srcset="/assets/football-800.webp 800w, /assets/football-1600.webp 1600w" sizes="(max-width:900px) 100vw, 640px" alt="Rhys playing football at Fratton Park" width="1600" height="1200">
<img data-for="t-kart" src="/assets/kart-wave-1600.webp" srcset="/assets/kart-wave-800.webp 800w, /assets/kart-wave-1600.webp 1600w" sizes="(max-width:900px) 100vw, 640px" alt="Rhys waving from his kart on track" width="1600" height="1200" loading="lazy">
<img data-for="t-race" src="/assets/kart-side-1600.webp" srcset="/assets/kart-side-800.webp 800w, /assets/kart-side-1600.webp 1600w" sizes="(max-width:900px) 100vw, 640px" alt="Rhys racing kart number 12 in a Hanscombe Racing helmet" width="1600" height="1200" loading="lazy">
</figure>
</div></section>""")

# ---------------- Work ----------------
page("work/index.html", "Work | Rhys Hanscombe", "Case studies in events, community and lifecycle email.", "/work/",
f"""<section class="page-hero"><div class="wrap"><h1>Work</h1>
<p class="lead">Three projects I led. Each one shows what I did, the results with their limits, and what it would mean in sport, fitness and health.</p></div></section>
<section class="band"><div class="wrap">{work_list()}</div></section>""")

PROGRESS = """<script>(function(){var b=document.querySelector('.progress');if(!b)return;function u(){var h=document.documentElement;var s=h.scrollTop/(h.scrollHeight-h.clientHeight);b.style.width=(Math.max(0,Math.min(1,s))*100)+'%'}addEventListener('scroll',u,{passive:true});u()})();</script>"""

for i, c in enumerate(CASES):
    nxt = CASES[(i + 1) % len(CASES)]
    dl = "".join(f"<dt>{k}</dt><dd>{inline(v)}</dd>" for k, v in c["glance"])
    res = board(c["results"])
    page(f"work/{c['slug']}/index.html", f"{c['title']} | Rhys Hanscombe", c["short"], "/work/",
f"""<div class="progress" aria-hidden="true"></div>
<section class="page-hero"><div class="wrap"><p class="crumb"><a href="/work/">Work</a> / {c['tag']}</p>
<h1>{inline(c['title'])}</h1><p class="lead">{inline(c['outcome'])}</p></div></section>
<div class="wrap cs">
<aside class="glance"><h2>At a glance</h2><dl>{dl}</dl></aside>
<article class="prose">{md(c['body'], res)}
<div class="next"><a href="/work/">All case studies</a><a href="/work/{nxt['slug']}/">Next: {inline(nxt['title'])}</a></div>
</article></div>""", extra=PROGRESS+LIGHTBOX_JS)

# ---------------- About ----------------
TIMELINE = [
 ("2018","Groundsman, Portsmouth FC","Looking after the club's pitches."),
 ("2019","Sports coach","Football sessions in Hampshire primary schools."),
 ("2021","Greenkeeper","Waterlooville Golf Club, then Meon Valley Golf Club."),
 ("2022","Digital Marketing Apprentice, Business Thinking","My first marketing job, at a UK and US data consultancy."),
 ("2023","Digital Marketing Executive","Ran campaigns, events and content across three brands."),
 ("2025","Marketing Manager","Took over the whole marketing function, reporting to the CEO."),
 ("2026","CIM Level 6 Diploma (Merit)","Ran 14 events, booked 22 speakers and started planning launches for two new services."),
]
tl = "".join(f'<li class="{"now" if i == len(TIMELINE)-1 else ""}"><div class="yr">{y}</div><h3>{t}</h3><p>{d}</p></li>' for i, (y, t, d) in enumerate(TIMELINE))

page("about/index.html", "About | Rhys Hanscombe", "From groundsman at Portsmouth FC to Marketing Manager.", "/about/",
f"""<section class="page-hero about-hero"><div class="wrap">
<div><h1>From the pitch to marketing</h1>
<p class="lead">I started in sport, moved into marketing in 2022 and now run marketing for three brands. I work with the CEOs, sales and technical teams across the UK and US.</p>
<div class="actions" style="margin-top:30px"><a class="btn" href="{CV}">Download my CV</a></div></div>
<div class="portrait"><img src="/assets/rhys.webp" alt="Rhys Hanscombe" width="463" height="647"></div>
</div></section>
<section class="band"><div class="wrap two">
<div><h2>How I got here</h2><ol class="timeline">{tl}</ol></div>
<div><h2>What I bring</h2>
<p class="measure">In 2026 I ran 14 events, booked 22 speakers for 29 talks and produced our video podcast. I run a community forum of about 1,000 members and an email list of about 5,000. I plan how our new services go to market and build the decks sales use to sell them.</p>
<p class="measure" style="margin-top:14px">I'm a qualified personal trainer, I studied sports science, I race karts and I run ultras. I'm the customer sport, fitness and health brands sell to.</p>
<h2 style="margin-top:48px">Qualifications</h2>
<ul class="quals">
<li><b>CIM Level 6 Diploma (Merit)</b>Professional and Digital Marketing</li>
<li><b>Product Marketing Alliance</b>AI for Product Marketing</li>
<li><b>University of Portsmouth</b>Year 1, BSc Sport, Health and Exercise Science</li>
<li><b>Level 3 Personal Trainer</b>NASM Performance Enhancement Specialist</li>
</ul>
<figure class="about-photo"><img src="/assets/race-day-800.webp" alt="Rhys in his Hanscombe Racing helmet before a race" width="800" height="1067" loading="lazy"></figure></div>
</div></section>""")

page("404.html", "Page not found | Rhys Hanscombe", "Page not found.", "",
"""<section class="page-hero"><div class="wrap"><h1>This page doesn't exist</h1><p class="lead">Check the address, or <a href="/">go to the home page</a>.</p></div></section>""")

open(os.path.join(OUT, "assets/site.css"), "w").write(CSS)
open(os.path.join(OUT, "assets/favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#034AFC"/><text x="30" y="45" font-family="Arial Narrow,Arial,sans-serif" font-weight="700" font-size="32" fill="#fff" text-anchor="middle">RH</text><rect x="48" y="38" width="7" height="7" fill="#FF7A1F"/></svg>')
open(os.path.join(OUT, "CNAME"), "w").write("rhyshanscombe.com\n")
print("built")
