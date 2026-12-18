"""Builds rhyshanscombe.com as plain HTML into this folder.
Edit the content below and re-run. No frameworks."""
import os, re, html

OUT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "rhyshanscombe34@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/rhyshanscombe/"
SUBSTACK = "https://rhyshanscombemarketing.substack.com"
CV = "/assets/Rhys_Hanscombe_CV.pdf"

CSS = """
@font-face{font-family:Montserrat;src:url(/assets/montserrat.woff2) format('woff2');font-weight:100 900;font-display:swap}
:root{--blue:#034AFC;--orange:#FF7A1F;--dark:#000012;--light:#EEF3FE;--text:#1a1a2e}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:Montserrat,system-ui,sans-serif;color:var(--text);font-size:17px;line-height:1.65;background:#fff}
a{color:inherit}
img{max-width:100%;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.narrow{max-width:760px}
header.site{position:absolute;top:0;left:0;right:0;z-index:10;color:#fff}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;height:76px;gap:16px}
.logo{font-weight:700;font-size:19px;text-decoration:none;letter-spacing:-.2px}
nav{display:flex;align-items:center;gap:26px;font-size:14px;font-weight:600}
nav a{text-decoration:none;opacity:.92}
nav a:hover{opacity:1;text-decoration:underline}
.btn{display:inline-block;background:var(--orange);color:var(--dark);text-decoration:none;font-weight:700;text-transform:uppercase;letter-spacing:.8px;font-size:13px;padding:13px 22px;border-radius:4px}
.btn:hover{filter:brightness(1.07)}
.btn.ghost{background:transparent;color:#fff;border:2px solid #fff;padding:11px 20px}
nav .btn{padding:10px 16px;opacity:1}
.menu-toggle{display:none}
section{padding:88px 0}
.blue{background:var(--blue);color:#fff}
.black{background:var(--dark);color:#fff}
.light{background:var(--light)}
.label{font-size:13px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:var(--blue);margin-bottom:14px}
.black .label{color:var(--orange)} .blue .label{color:#cfe0ff}
h1{font-size:clamp(36px,5.4vw,60px);line-height:1.08;font-weight:700;letter-spacing:-.8px}
h2{font-size:clamp(28px,3.4vw,38px);line-height:1.15;font-weight:700;letter-spacing:-.4px;margin-bottom:18px}
h3{font-size:20px;line-height:1.3;font-weight:700;margin-bottom:8px}
p+p{margin-top:14px}
.hero{padding:150px 0 0;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.25fr .75fr;gap:32px;align-items:end}
.hero .copy{padding-bottom:96px}
.hero .lead{font-size:19px;margin:22px 0 32px;max-width:560px;opacity:.95}
.hero .actions{display:flex;gap:14px;flex-wrap:wrap}
.hero img{max-height:460px;margin-left:auto}
.page-hero{padding:150px 0 80px}
.page-hero .lead{font-size:19px;margin-top:18px;max-width:680px;opacity:.95}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.stat b{display:block;font-size:46px;line-height:1;color:var(--orange);margin-bottom:12px}
.stat span{font-size:15px;opacity:.9}
.grid4{display:grid;grid-template-columns:repeat(2,1fr);gap:28px 40px;margin-top:28px}
.grid4 div{border-top:3px solid var(--blue);padding-top:18px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:28px}
.card{display:flex;flex-direction:column;border:1px solid #dfe5f5;border-radius:8px;padding:26px;text-decoration:none;background:#fff;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-3px);box-shadow:0 10px 30px rgba(3,74,252,.12)}
.card .num{font-size:34px;font-weight:700;color:var(--blue);line-height:1}
.card .unit{font-size:14px;font-weight:600;color:#556;margin:6px 0 16px}
.card h3{font-size:18px}
.card p{font-size:15px;color:#444;flex:1}
.card .more{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.8px;color:var(--blue);margin-top:16px}
.split{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
.split img{max-height:360px;margin:0 auto}
.contact{text-align:left}
.contact .actions{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}
footer.site{background:var(--dark);color:#fff;padding:36px 0;font-size:14px}
footer.site .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer.site a{text-decoration:none;margin-left:20px;opacity:.85}
/* case study */
.glance{background:var(--light);border-radius:8px;padding:28px 30px;margin:8px 0 40px}
.glance li{list-style:none;padding:6px 0;border-bottom:1px solid #d9e2f8}
.glance li:last-child{border:0}
.prose h2{font-size:26px;margin:44px 0 14px}
.prose ul{padding-left:22px;margin:12px 0}
.prose li{margin:6px 0}
.prose table{width:100%;border-collapse:collapse;margin:16px 0;font-size:16px}
.prose td,.prose th{text-align:left;padding:12px 10px;border-bottom:1px solid #dfe5f5}
.prose th{font-size:13px;text-transform:uppercase;letter-spacing:1px;color:var(--blue)}
.prose td:last-child{font-weight:700}
.outcome{font-size:20px;font-weight:600;line-height:1.5;margin-top:18px;max-width:760px;opacity:.97}
.next{display:flex;justify-content:space-between;gap:16px;margin-top:56px;padding-top:28px;border-top:1px solid #dfe5f5;font-weight:700}
.next a{color:var(--blue);text-decoration:none}
@media (max-width:860px){
 body{font-size:16px}
 nav{display:none;position:absolute;top:70px;right:16px;left:16px;flex-direction:column;align-items:flex-start;background:var(--dark);padding:22px;border-radius:8px;gap:16px}
 nav.open{display:flex}
 .menu-toggle{display:block;background:none;border:2px solid #fff;color:#fff;font:700 13px Montserrat;padding:8px 12px;border-radius:4px;text-transform:uppercase;letter-spacing:.8px}
 .hero{padding-top:110px}
 .hero .wrap,.split{grid-template-columns:1fr}
 .hero .copy{padding-bottom:8px}
 .hero img{max-height:300px;margin:0 auto}
 .stats{grid-template-columns:repeat(2,1fr)}
 .grid4,.cards{grid-template-columns:1fr}
 section{padding:64px 0}
 .page-hero{padding:120px 0 60px}
}
"""

def nav():
    return f"""<header class="site"><div class="wrap">
<a class="logo" href="/">Rhys Hanscombe</a>
<button class="menu-toggle" onclick="document.querySelector('nav').classList.toggle('open')" aria-label="Menu">Menu</button>
<nav><a href="/work/">Work</a><a href="/about/">About</a><a href="{SUBSTACK}" target="_blank" rel="noopener">Articles</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn" href="#contact">Get in touch</a></nav>
</div></header>"""

def contact():
    return f"""<section class="blue contact" id="contact"><div class="wrap">
<div class="label">Get in touch</div>
<h2>Want to talk about marketing in sport, fitness or health?</h2>
<p>Email me or message me on LinkedIn. I reply within a day or two.</p>
<div class="actions"><a class="btn" href="mailto:{EMAIL}">Email me</a><a class="btn ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>
</div></section>"""

def page(path, title, desc, body):
    doc = f"""<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://rhyshanscombe.com/assets/rhys.png">
<link rel="icon" href="/assets/favicon.svg"><link rel="preload" href="/assets/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css"></head><body>
{nav()}
<main>{body}</main>
{contact()}
<footer class="site"><div class="wrap"><span>Marketing for sport, fitness and health.</span><span><a href="/work/">Work</a><a href="/about/">About</a><a href="{CV}">CV</a><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>
</body></html>"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(doc)

# ---------- case studies ----------
CASES = [
 dict(slug="on-demand-course", num="76", unit="sign-ups in 24 hours", tag="Lifecycle email",
  title="Turning a live training into an on-demand course: 76 sign-ups in the first 24 hours",
  short="I turned a live training into an on-demand course, then built follow-up emails that change with each learner's progress.",
  outcome="I proposed, produced and launched an on-demand version of our free live training. Then I built a 14-email follow-up series that changes with each learner's progress. 76 people signed up in the first 24 hours.",
  glance=[("Result","76 sign-ups in the first 24 hours. 53% of sign-ups had finished the course at the time of reporting."),("Organisation","Business Thinking, a UK data consultancy"),("Audience","data practitioners whose organisations are weighing up Data Vault"),("My role","everything from the proposal and recording to the launch. Then I planned the follow-up, wrote all 14 emails and built the automation."),("Team","our CEO taught and reviewed the course. A graphic designer helped with visuals."),("Timeline","recorded on 25 June 2026 and launched on 22 September 2026. Follow-up built in October 2026.")],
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
## Results
| Sign-ups in the first 24 hours | 76 |
| Completion | 53% of sign-ups at the time of reporting |
| Landing page users | 135 |
| Course length | 80 minutes, edited from two hours |
## What these numbers do and don't show
We launched mostly to our own email list, so this was a warm audience. The numbers show sign-ups and completion. They don't show what people learnt, or any pipeline or revenue. The follow-up series is too new to judge.
## What I learned
Editing a long technical recording takes far longer than it looks. Mine took about a month, so next time I'd book it in as a fixed block. My next step is to use the drop-off data to improve the weakest videos.
## How this transfers to sport
- **Lifecycle emails.** Not started, in progress and finished is the same split a fitness app or training plan uses to get people going, keep them going and offer the next step.
- **Next steps by fit.** Sending good-fit leads one offer and everyone else another is how a gym or app moves members to the right upgrade."""),
 dict(slug="stadium-community-launch", num="170", unit="registrations, 3 sponsors", tag="Community and sponsorship",
  title="Launching a data community at a football stadium, with three sponsors behind it",
  short="I launched a renamed community at Brentford's Gtech Community Stadium, with sponsor deals that ran all year.",
  outcome="Three sponsors, 170 registrations and 86 attendees at Brentford's Gtech Community Stadium.",
  glance=[("Result","three sponsors, 170 registrations and 86 attendees. 85 new members joined the community in the six months after the launch, against 57 in the six months before."),("Organisation","Data Community (formerly Data Vault User Group), run by Business Thinking, a data consultancy"),("Audience","data engineers, analysts and data leaders"),("Period","August 2025 to January 2026. The event ran on 26 January 2026."),("My role","event marketing, venue selection, booking speakers, building the agenda, sponsor relationships and on-site coordination"),("Team","colleagues handled design and purchasing. A designer and our business operations manager helped shape the sponsor proposal. The CEO approved the venue.")],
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
## Results
| Sponsors | 3, sponsorship target met |
| Registrations | 170, against a target of 200 (85%) |
| Attendees | 86, about half of those who registered |
| Where sign-ups came from | Email 93, LinkedIn 40, website 33 (166 of 170 tracked) |
| New community members | 85 joined in the six months after, against 57 in the six months before |
## What these numbers do and don't show
We missed the registration target by 30. About half of the people who registered didn't come. Email drove more than half of the sign-ups, so our existing list did most of the work. New members rose after the launch. Other work ran at the same time, so I can't credit all of that growth to the event. We didn't track sales because sales weren't the goal.
## What I learned
A registration doesn't mean someone will turn up, even with good reminders. Next time I'd set a turn-up target at the start. I'd also ask people to confirm a few days before.
## How this transfers to sport
- **Partnerships.** I've built and sold partner deals that run all year, well past one event. That's the same job as a club or race selling a season-long deal.
- **Matchday operations.** I ran an event inside a football stadium, from choosing the venue to the front desk and keeping sponsors on schedule. That's everyday work for a club or event team.
- **Retention.** Turning a one-off attendee into a member is the same job as turning a first-time entrant into a club runner."""),
 dict(slug="virtual-conference", num="280", unit="registrations vs a 150 target", tag="Events",
  title="Moving a conference online in two months: 280 registrations against a target of 150",
  short="I proposed and led the switch from an in-person conference to a free two-day online event, with £0 ad spend.",
  outcome="I proposed and led the switch from an in-person conference to a free two-day virtual event. 280 people registered against a target of 150, and 171 attended.",
  glance=[("Result","280 registrations against a target of 150, and 171 attendees (61%). 32 attendees matched our ideal customer profile and went to our sales team. We spent nothing on advertising."),("Organisation","Data Community, supported by Business Thinking, a UK data consultancy"),("Event","2 and 3 September 2026, 11am to 5pm BST each day"),("Audience","CIOs, CTOs, heads of data and other senior decision-makers"),("My role","I proposed the change of format, then led the marketing and delivery, from the campaign to live production and the handover to sales"),("Signed off by","CEO"),("Worked with","a designer, two colleagues who hosted, external speakers and our sales manager")],
  body="""## The problem
We'd planned an in-person conference at Royal Holloway, as we had in 2023 and 2024. By late June, ticket and sponsor sales were too low to make it work in person. We also wanted senior people from abroad, including North America. An event near London asked them to fly in.
## What I did, and why
**Handled the change with care.** Ticket holders got clear updates, full refunds and a place online. All but one speaker agreed to present online.
**Ran the campaign.** I owned email and LinkedIn across our company pages and the CEO's profile. I wrote the registration page and worked with the designer to finish it.
**Designed the day.** Six hours of back-to-back talks is a lot to ask. So two colleagues hosted short discussions between speakers, and I built and hosted a 30-minute quiz from the talks. I ran the broadcast from my laptop with sponsor overlays and QR codes.
**Fixed a problem mid-campaign.** Four weeks in, with about 100 people registered, I found our confirmation emails weren't arriving. People had no joining link or calendar invite. I set up weekly exports and sent my own reminders with links and calendar buttons.
**Handed over to sales.** I checked who came against our ideal customer profile and passed the 32 best matches to our sales manager. I also surveyed attendees and non-attendees, and we recorded every session to reuse.
## Results
| Registrations | 280, against a target of 150 |
| Attendees | 171, about 61% of registrants |
| Contacts matching our ideal customer profile | 32, passed to sales |
| Ad spend | £0 |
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

def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

def md(text):
    out, inlist, intable = [], False, False
    for line in text.strip().split("\n"):
        if line.startswith("- "):
            if not inlist: out.append("<ul>"); inlist = True
            out.append(f"<li>{inline(line[2:])}</li>"); continue
        if inlist: out.append("</ul>"); inlist = False
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if not intable: out.append("<table><tr><th>Measure</th><th>Result</th></tr>"); intable = True
            out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>"); continue
        if intable: out.append("</table>"); intable = False
        if line.startswith("## "): out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    if inlist: out.append("</ul>")
    if intable: out.append("</table>")
    return "\n".join(out)

def card(c):
    return f"""<a class="card" href="/work/{c['slug']}/"><div class="label" style="margin-bottom:12px">{c['tag']}</div><div class="num">{c['num']}</div><div class="unit">{c['unit']}</div><h3>{inline(c['title'].split(':')[0])}</h3><p>{inline(c['short'])}</p><div class="more">Read the case study</div></a>"""

cards = "\n".join(card(c) for c in CASES)

# ---------- Home ----------
page("index.html", "Rhys Hanscombe | Marketing for sport, fitness and health",
 "Marketing Manager in Hampshire. Events, community, email and go-to-market.",
f"""<section class="blue hero"><div class="wrap">
<div class="copy"><div class="label">Marketing Manager, Hampshire</div>
<h1>I help brands win an audience and keep it.</h1>
<p class="lead">I run events and communities, build email journeys and plan how new services go to market. I've done it for three B2B brands over four years. Next, I want to do it in sport, fitness and health.</p>
<div class="actions"><a class="btn" href="/work/">See my work</a><a class="btn ghost" href="{CV}">Download CV</a></div></div>
<img src="/assets/rhys.webp" alt="Rhys Hanscombe" width="486" height="729">
</div></section>

<section class="black"><div class="wrap"><div class="label">Results</div>
<div class="stats">
<div class="stat"><b>14</b><span>events run in 2026, with 1,321 registrations</span></div>
<div class="stat"><b>280</b><span>conference registrations against a target of 150, with £0 ad spend</span></div>
<div class="stat"><b>76</b><span>course sign-ups in the first 24 hours. 53% finished it.</span></div>
<div class="stat"><b>58</b><span>podcast episodes recorded with our speakers</span></div>
</div></div></section>

<section><div class="wrap"><div class="label">What I do</div><h2>Four things I do well</h2>
<div class="grid4">
<div><h3>Events and sponsorship</h3><p>I plan, promote and run events, from monthly online meetups to two-day conferences. I book the speakers, pitch sponsors and plan the year's industry events against a budget.</p></div>
<div><h3>Community</h3><p>I run a forum of about 1,000 data professionals and its monthly meetups. I fill the seats and hand the right people to sales.</p></div>
<div><h3>Email and lifecycle</h3><p>I build email journeys that move people from sign-up to finish, automated with Mailchimp and Zapier.</p></div>
<div><h3>Go-to-market and sales enablement</h3><p>I research new markets, build buyer personas and plan launches with technical and leadership teams. Then I give sales the decks and case studies to sell.</p></div>
</div></div></section>

<section class="light"><div class="wrap"><div class="label">Selected work</div><h2>Case studies</h2>
<div class="cards">{cards}</div></div></section>

<section><div class="wrap split"><div><div class="label">Why sport, fitness and health</div>
<h2>I'm the customer these brands sell to.</h2>
<p>I'm a qualified personal trainer, I studied sports science, I race karts and I run ultras. Before marketing, I kept pitches at Portsmouth FC and greens at two Hampshire golf clubs.</p>
<p style="margin-top:22px"><a class="btn" href="/about/">More about me</a></p></div>
<img src="/assets/kart.webp" alt="Rhys racing a kart" width="510" height="340" loading="lazy"></div></section>""")

# ---------- Work ----------
page("work/index.html", "Work | Rhys Hanscombe", "Case studies in events, community and lifecycle email.",
f"""<section class="blue page-hero"><div class="wrap"><div class="label">Work</div>
<h1>Case studies</h1><p class="lead">Three projects I led, with what I did, the results and what each one would mean in sport, fitness and health.</p></div></section>
<section><div class="wrap"><div class="cards">{cards}</div></div></section>""")

for i, c in enumerate(CASES):
    nxt = CASES[(i + 1) % len(CASES)]
    glance = "".join(f"<li><strong>{k}:</strong> {inline(v)}</li>" for k, v in c["glance"])
    page(f"work/{c['slug']}/index.html", f"{c['title']} | Rhys Hanscombe", c["short"],
f"""<section class="blue page-hero"><div class="wrap"><div class="label">{c['tag']}</div>
<h1 style="font-size:clamp(30px,4.2vw,46px)">{inline(c['title'])}</h1><p class="outcome">{inline(c['outcome'])}</p></div></section>
<section style="padding-top:56px"><div class="wrap narrow prose">
<h2 style="margin-top:0">At a glance</h2><ul class="glance">{glance}</ul>
{md(c['body'])}
<div class="next"><a href="/work/">All case studies</a><a href="/work/{nxt['slug']}/">Next: {inline(nxt['title'].split(':')[0])}</a></div>
</div></section>""")

# ---------- About ----------
page("about/index.html", "About | Rhys Hanscombe", "From groundsman at Portsmouth FC to Marketing Manager.",
f"""<section class="blue page-hero"><div class="wrap"><div class="label">About</div>
<h1>From the pitch to marketing</h1></div></section>
<section><div class="wrap split"><div class="prose">
<p>I started in sport. From 2018 to 2022 I kept pitches at Portsmouth FC and greens at two Hampshire golf clubs, and coached sport in primary schools. In 2022 I joined a data consultancy as a marketing apprentice. Just over two years later I was its Marketing Manager.</p>
<p>Today I run marketing for three brands. I work with the CEOs, sales and technical teams across the UK and US. In 2026 I ran 14 events, booked 22 speakers and produced our video podcast. I also plan how our new services go to market and build the decks sales use to sell them.</p>
<h2>Why sport, fitness and health</h2>
<p>I'm a qualified personal trainer, I studied sports science, I race karts and I run ultras. I'm the customer these brands sell to.</p>
<h2>Qualifications</h2>
<ul><li>CIM Level 6 Diploma in Professional and Digital Marketing (Merit)</li><li>Product Marketing Alliance: AI for Product Marketing</li><li>Year 1, BSc Sport, Health and Exercise Science, University of Portsmouth</li><li>Level 3 Personal Trainer and NASM Performance Enhancement Specialist</li></ul>
<p style="margin-top:26px"><a class="btn" href="{CV}">Download my CV</a></p>
</div><img src="/assets/rhys.webp" alt="Rhys Hanscombe" width="486" height="729" loading="lazy"></div></section>""")

# ---------- 404, CSS, extras ----------
page("404.html", "Page not found | Rhys Hanscombe", "Page not found.",
"""<section class="blue page-hero"><div class="wrap"><h1>That page isn't here.</h1><p class="lead"><a href="/">Go to the home page</a></p></div></section>""")
open(os.path.join(OUT, "assets/site.css"), "w").write(CSS)
open(os.path.join(OUT, "assets/favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#034AFC"/><text x="32" y="43" font-family="Arial,sans-serif" font-weight="700" font-size="30" fill="#fff" text-anchor="middle">RH</text></svg>')
open(os.path.join(OUT, "CNAME"), "w").write("rhyshanscombe.com\n")
print("built")
