# Page content for rhyshanscombe.com. Run by build_site.py; edit text here.

# ------------------------------------------------------------------ home stats
waffle = "".join('<span data-tip="Monthly online meetup"></span>' for _ in range(12))
waffle += '<span class="flag" data-tip="Community launch at Brentford FC\'s Gtech Community Stadium, 26 January 2026"></span>'
waffle += '<span class="flag" data-tip="Two-day online conference, 2 and 3 September 2026"></span>'

STATS = f"""<div class="stats">
<div class="card span2"><h3>Events I organised and ran in 2026</h3>
<div class="big">14</div>
<div class="waffle" role="group" aria-label="14 events: 12 monthly online meetups and 2 flagship events">{waffle}</div>
<div class="legend"><span>Monthly online meetups (12)</span><span class="k-or">Flagship events (2)</span></div></div>
<div class="card span2"><h3>Registrations against target</h3>
{hbars([("Online conference", 280, "280", 150, "280 registrations against a target of 150, with £0 ad spend", False),
        ("Stadium community launch", 170, "170", 200, "170 registrations against a target of 200. Missed by 30.", False)], 300)}
<div class="legend" style="margin-top:16px"><span>Registrations</span><span class="k-tgt">Target</span></div>
{data_table(["Event","Registrations","Target"],[["Online conference","280","150"],["Stadium community launch","170","200"]])}</div>
<div class="card span2"><h3>Across all 14 events in 2026</h3>
{hbars([("Registrations", 1321, "1,321", None, "1,321 registrations across all 14 events", False),
        ("Live attendances", 594, "594", None, "594 live attendances across all 14 events", True)], 1321)}
{data_table(["Measure","2026"],[["Registrations","1,321"],["Live attendances","594"]])}</div>
<div class="card dark"><h3>Speakers I booked</h3><div class="big">22</div><p class="note">for 29 talks across the year</p></div>
<div class="card"><h3>Countries registered</h3><div class="big">39</div><p class="note">for the two-day online conference</p></div>
<div class="card"><h3>Average watch time</h3><div class="big">3<small>hrs</small></div><p class="note">per conference attendee, about</p></div>
<div class="card"><h3>Community forum</h3><div class="big">1,000</div><p class="note">members, about</p></div>
<div class="card dark span2"><h3>Ad spend on the conference</h3><div class="big">£0</div><p class="note">Every registration came from email, LinkedIn and our own channels.</p></div>
</div>"""

# ------------------------------------------------------------------ case studies
CASES = [
 dict(slug="on-demand-course", metric="76", metric_sub="sign-ups in the first 24 hours", tag="Lifecycle email",
  title="Turning a live training into an on-demand course",
  short="I turned a live training into an on-demand course, then built follow-up emails that change with each learner's progress.",
  outcome="I proposed, produced and launched an on-demand version of our free live training. Then I built a 14-email follow-up series that changes with each learner's progress. 76 people signed up in the first 24 hours.",
  glance=[("Organisation","Business Thinking, a UK data consultancy"),("My role","Everything from the proposal to the launch, plus all 14 follow-up emails and the automation"),("Team","Our CEO taught and reviewed the course. A designer helped with visuals."),("Timeline","Recorded June 2026, launched 22 September 2026")],
  numbers=lambda: f"""<div class="card"><h3>Course completion</h3><div class="ring" style="--p:53" role="img" aria-label="53% of sign-ups finished the course"><b>53%</b></div><p class="note" style="text-align:center">of sign-ups had finished at the time of reporting</p></div>
<div class="card"><h3>Course length</h3>{cols([("Live session",120,"120 min","The live session ran for two hours",True),("On-demand course",80,"80 min","I edited it down to 80 minutes across 14 short videos",False)],120)}</div>
<div class="card dark"><h3>Sign-ups in the first 24 hours</h3><div class="big">76</div><p class="note">Launched mostly to our own email list, so a warm audience. 135 landing page users in the first reporting period.</p></div>
<div class="card"><h3>Follow-up emails by learner stage</h3><div class="tiles3"><div><b>4</b><span>Not started</span></div><div><b>4</b><span>In progress</span></div><div><b>6</b><span>Finished</span></div></div><p class="note">Each learner's progress sets a tag in Mailchimp through Zapier, and the tag decides which emails they get.</p></div>""",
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
  glance=[("Organisation","Data Community, run by Business Thinking, a data consultancy"),("My role","Event marketing, venue, speakers, agenda, sponsors and on-site coordination"),("Team","Colleagues handled design and purchasing. The CEO approved the venue."),("Event","26 January 2026, after five months of planning")],
  numbers=lambda: f"""<div class="card"><h3>Registrations and attendees</h3>{hbars([("Registrations",170,"170",200,"170 registrations against a target of 200",False),("Attendees",86,"86",None,"86 attendees, about half of those who registered",True)],220)}<div class="legend" style="margin-top:16px"><span>Registrations</span><span class="k-or">Attendees</span><span class="k-tgt">Target</span></div>{data_table(["Measure","Result","Target"],[["Registrations","170","200"],["Attendees","86","None set"]])}</div>
<div class="card"><h3>Where sign-ups came from</h3>{hbars([("Email",93,"93",None,"93 sign-ups came from email",False),("LinkedIn",40,"40",None,"40 sign-ups came from LinkedIn",False),("Website",33,"33",None,"33 sign-ups came from the website",False),("Not tracked",4,"4",None,"4 of 170 sign-ups weren't tracked",True)],93)}{data_table(["Source","Sign-ups"],[["Email","93"],["LinkedIn","40"],["Website","33"],["Not tracked","4"]])}</div>
<div class="card"><h3>New community members</h3>{cols([("6 months before",57,"57","57 new members in the six months before the launch",True),("6 months after",85,"85","85 new members in the six months after the launch",False)],85)}<p class="note">New members only. Other work ran at the same time, so not all of this growth comes from the event.</p></div>
<div class="card dark"><h3>Sponsors</h3><div class="big">3</div><p class="note">Each package paired the event with a year of community access. Sponsorship target met.</p></div>""",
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
  glance=[("Organisation","Data Community, supported by Business Thinking, a UK data consultancy"),("My role","Proposed the change of format, then led the marketing, live production and handover to sales"),("Worked with","A designer, two colleagues who hosted, external speakers and our sales manager"),("Event","2 and 3 September 2026, online")],
  numbers=lambda: f"""<div class="card"><h3>Registrations against target</h3>{hbars([("Registrations",280,"280",150,"280 registrations against a target of 150",False)],300)}<div class="legend" style="margin-top:16px"><span>Registrations</span><span class="k-tgt">Target</span></div><p class="note">People from 39 countries registered, with £0 ad spend.</p></div>
<div class="card"><h3>From registration to sales</h3>{hbars([("Registered",280,"280",None,"280 people registered for a free place",False),("Attended",171,"171",None,"171 attended (61%), each person counted once across both days",False),("Matched our ideal customer",32,"32",None,"32 attendees matched our ideal customer profile and went to sales. None is pipeline yet.",True)],280)}{data_table(["Stage","People"],[["Registered","280"],["Attended","171"],["Matched our ideal customer","32"]])}</div>
<div class="card dark"><h3>Attendance rate</h3><div class="big">61%</div><p class="note">of registrants attended, counting each person once across both days</p></div>
<div class="card"><h3>Average watch time</h3><div class="big">3<small>hrs</small></div><p class="note">per attendee, about, across six-hour days of talks, discussions and a live quiz</p></div>""",
  body="""## The problem
We'd planned an in-person conference at Royal Holloway, as we had in 2023 and 2024. By late June, ticket and sponsor sales were too low to make it work in person. We also wanted senior people from abroad, including North America. An event near London asked them to fly in.
## What I did, and why
**Handled the change with care.** Ticket holders got clear updates, full refunds and a place online. All but one speaker agreed to present online.
**Ran the campaign.** I owned email and LinkedIn across our company pages and the CEO's profile. I wrote the registration page and worked with the designer to finish it.
**Designed the day.** Six hours of back-to-back talks is a lot to ask. So two colleagues hosted short discussions between speakers, and I built and hosted a 30-minute quiz from the talks. I ran the broadcast from my laptop with sponsor overlays and QR codes.
**Fixed a problem mid-campaign.** Four weeks in, with about 100 people registered, I found our confirmation emails weren't arriving. People had no joining link or calendar invite. I set up weekly exports and sent my own reminders with links and calendar buttons.
**Handed over to sales.** I checked who came against our ideal customer profile and passed the 32 best matches to our sales manager. I also surveyed attendees and non-attendees, and we recorded every session to reuse.
[[IMG:cs-conference-page.webp|Event page|The conference page, with the sponsors who backed it.]]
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

def md(text):
    out, inlist = [], None
    for line in text.strip().split("\n"):
        line = line.rstrip()
        m_ul, m_ol = line.startswith("- "), re.match(r"^\d+\. ", line)
        if m_ul or m_ol:
            kind = "ul" if m_ul else "ol"
            if inlist != kind:
                if inlist: out.append(f"</{inlist}>")
                out.append(f"<{kind}>"); inlist = kind
            out.append(f"<li>{inline(line[2:] if m_ul else line[m_ol.end():])}</li>"); continue
        if inlist: out.append(f"</{inlist}>"); inlist = None
        m_img = re.match(r"^!\[(.*?)\]\((.+?)\)$", line)
        if line.startswith("[[IMG:"):
            src, title, cap = line[6:-2].split("|")
            out.append(f'<figure class="shot"><button data-full="/assets/{src}" aria-label="Enlarge: {esc(title)}"><img src="/assets/{src}" alt="{esc(title)}" loading="lazy"></button><figcaption><b>{inline(title)}.</b> {inline(cap)}</figcaption></figure>')
        elif m_img:
            out.append(f'<figure class="shot"><button data-full="{m_img.group(2)}" aria-label="Enlarge image"><img src="{m_img.group(2)}" alt="{esc(m_img.group(1))}" loading="lazy"></button><figcaption>{inline(m_img.group(1))}</figcaption></figure>')
        elif line.startswith("### "): out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("## "): out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("> "): out.append(f"<blockquote>{inline(line[2:])}</blockquote>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    if inlist: out.append(f"</{inlist}>")
    return "\n".join(out)

def wcard(c):
    return f"""<a class="wcard" href="/work/{c['slug']}/"><div class="top"><span class="tag">{c['tag']}</span><div class="metric">{c['metric']}</div><div class="msub">{c['metric_sub']}</div></div>
<div class="body"><h3>{inline(c['title'])}</h3><p>{inline(c['short'])}</p><span class="go">Read the case study</span></div></a>"""

WORK_GRID = '<div class="work-grid">' + "".join(wcard(c) for c in CASES) + "</div>"

# ------------------------------------------------------------------ articles
def load_articles():
    arts = []
    for f in sorted(glob.glob(os.path.join(OUT, "content/articles/*.md"))):
        if os.path.basename(f).startswith("_"): continue
        raw = open(f).read()
        meta, body = {}, raw
        if raw.startswith("---"):
            _, fm, body = raw.split("---", 2)
            for ln in fm.strip().splitlines():
                if ":" in ln:
                    k, v = ln.split(":", 1); meta[k.strip()] = v.strip().strip('"')
        slug = meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.basename(f)[:-3])
        arts.append(dict(title=meta.get("title", slug), date=meta.get("date", TODAY), description=meta.get("description", ""),
                         tags=[t.strip() for t in meta.get("tags", "").split(",") if t.strip()], slug=slug, body=body))
    return sorted(arts, key=lambda a: a["date"], reverse=True)

ARTICLES = load_articles()

def nice_date(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.day} {dt.strftime('%B %Y')}"

def post_card(title, date, url, desc, external):
    pill = '<span class="pill">On Substack</span>' if external else '<span class="pill">Article</span>'
    tgt = ' target="_blank" rel="noopener"' if external else ""
    return f'<a class="post" href="{url}"{tgt}><div class="meta">{pill}<time datetime="{date}">{nice_date(date)}</time></div><h3>{inline(title)}</h3><p>{inline(desc)}</p><span class="go">{"Read on Substack" if external else "Read the article"}</span></a>'

ALL_POSTS = [(a["title"], a["date"], f"/articles/{a['slug']}/", a["description"], False) for a in ARTICLES] + \
            [(t, d, u, s, True) for t, d, u, s in SUBSTACK_POSTS]
ALL_POSTS.sort(key=lambda p: p[1], reverse=True)

# ------------------------------------------------------------------ JS snippets
TABS_JS = """<script>(function(){var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));function sel(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on});document.querySelectorAll('.stage img').forEach(function(i){i.classList.toggle('on',i.dataset.for===t.id)})}tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t)});t.addEventListener('keydown',function(e){var n=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!n)return;var x=tabs[(i+n+tabs.length)%tabs.length];sel(x);x.focus()})})})();</script>"""
LIGHTBOX_JS = """<dialog class="lightbox" aria-label="Enlarged image"><button type="button" class="btn">Close</button><img alt=""></dialog><script>(function(){var d=document.querySelector('dialog.lightbox');var im=d.querySelector('img');document.querySelectorAll('.shot button').forEach(function(b){b.addEventListener('click',function(){im.src=b.dataset.full;im.alt=b.querySelector('img').alt;d.showModal()})});d.querySelector('button').addEventListener('click',function(){d.close()});d.addEventListener('click',function(e){if(e.target===d)d.close()})})();</script>"""
PROGRESS = """<script>(function(){var b=document.querySelector('.progress');if(!b)return;function u(){var h=document.documentElement;var s=h.scrollTop/(h.scrollHeight-h.clientHeight);b.style.width=(Math.max(0,Math.min(1,s))*100)+'%'}addEventListener('scroll',u,{passive:true});u()})();</script>"""

# ------------------------------------------------------------------ HOME
home_posts = "".join(post_card(*p) for p in ALL_POSTS[:3])
page("index.html", "Rhys Hanscombe | Marketing Manager: events, community and email",
 "Rhys Hanscombe is a Marketing Manager in Hampshire. He runs events, communities, email and launches for three B2B brands: 14 events and 1,321 registrations in 2026.", "/",
 ld=({"@context": "https://schema.org", "@graph": [dict(PERSON), {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": NAME, "inLanguage": "en-GB", "publisher": {"@id": SITE + "/#rhys"}}]},),
 extra=TABS_JS, body=f"""<section class="hero"><div class="wrap">
<div><p class="hello">Hi, I'm</p>
<h1>Rhys Hanscombe</h1>
<p class="role">Marketing Manager. I run events, communities, email and launches for three B2B brands.</p>
<ul class="chips" aria-label="2026 highlights"><li><b>14</b> events in 2026</li><li><b>1,321</b> registrations</li><li><b>22</b> speakers booked</li></ul>
<div class="actions"><a class="btn" href="/work/">See my work</a><a class="btn-ghost" href="{CV}">Download my CV</a></div></div>
<div class="photo-wrap"><div class="photo-card"><img src="/assets/rhys.webp" alt="Rhys Hanscombe smiling" width="463" height="647" fetchpriority="high"></div>
<a class="badge" href="{MAILTO}"{CTA_EXT}>{CTA.replace(" ", "<br>")}</a></div>
</div></section>

<section class="band mist" aria-labelledby="stats-h"><div class="wrap">
<div class="section-head"><div><h2 id="stats-h">My 2026 in numbers</h2><p class="lede">From the events and community I run. Hover over or tap a chart for detail.</p></div></div>
{STATS}
</div></section>

<section class="band" aria-labelledby="do-h"><div class="wrap">
<div class="section-head"><div><h2 id="do-h">What I do</h2><p class="lede">Four things I do every week, and would bring to your team.</p></div></div>
<div class="skills">
<div class="card"><div class="ico">{ICONS['events']}</div><h3>Events and sponsorship</h3><p>I plan, promote and run events, from monthly online meetups to two-day conferences. I book the speakers, pitch sponsors and plan the year's industry events against a budget.</p></div>
<div class="card"><div class="ico">{ICONS['community']}</div><h3>Community</h3><p>I run a forum of about 1,000 data professionals and its monthly meetups. I fill the seats and hand the right people to sales.</p></div>
<div class="card"><div class="ico">{ICONS['email']}</div><h3>Email and lifecycle</h3><p>I build email journeys that move people from sign-up to finish, automated with Mailchimp and Zapier.</p></div>
<div class="card"><div class="ico">{ICONS['gtm']}</div><h3>Go-to-market and sales enablement</h3><p>I research new markets, build buyer personas and plan launches with technical and leadership teams. Then I give sales the decks and case studies to sell.</p></div>
</div></div></section>

<section class="band mist" aria-labelledby="work-h"><div class="wrap">
<div class="section-head"><div><h2 id="work-h">Case studies</h2><p class="lede">What I did, what happened and how it would work in sport.</p></div><a class="more" href="/work/">All work</a></div>
{WORK_GRID}
</div></section>

<section class="band" aria-labelledby="sport-h"><div class="wrap sport">
<div><h2 id="sport-h">Why sport, fitness and health</h2>
<p class="lede">I'm the customer these brands sell to.</p>
<div class="tabs" role="tablist" aria-label="Photos from outside work">
<button class="tab" role="tab" id="t-foot" aria-selected="true" aria-controls="p-foot">Football</button>
<button class="tab" role="tab" id="t-kart" aria-selected="false" aria-controls="p-kart" tabindex="-1">Racing</button>
<button class="tab" role="tab" id="t-race" aria-selected="false" aria-controls="p-race" tabindex="-1">Race day</button>
</div>
<div class="panel" role="tabpanel" id="p-foot" aria-labelledby="t-foot"><p>Playing a match at Fratton Park.</p></div>
<div class="panel" role="tabpanel" id="p-kart" aria-labelledby="t-kart" hidden><p>I've raced karts since 2022 in club races.</p></div>
<div class="panel" role="tabpanel" id="p-race" aria-labelledby="t-race" hidden><p>Race day, in my Hanscombe Racing colours.</p></div>
<ul class="facts">
<li><b>Level 3 Personal Trainer</b>and NASM Performance Enhancement Specialist</li>
<li><b>Sports science</b>Year 1, BSc at the University of Portsmouth</li>
<li><b>50 km ultra</b>Finished my first in October 2026</li>
<li><b>Groundsman</b>Portsmouth FC and two golf clubs, 2018 to 2022</li>
</ul></div>
<figure class="stage" aria-live="polite">
<img class="on" data-for="t-foot" src="/assets/football-1600.webp" srcset="/assets/football-800.webp 800w, /assets/football-1600.webp 1600w" sizes="(max-width:760px) 100vw, 640px" alt="Rhys playing football at Fratton Park" width="1600" height="1200" loading="lazy">
<img data-for="t-kart" src="/assets/kart-wave-1600.webp" srcset="/assets/kart-wave-800.webp 800w, /assets/kart-wave-1600.webp 1600w" sizes="(max-width:760px) 100vw, 640px" alt="Rhys waving from his kart on track" width="1600" height="1200" loading="lazy">
<img data-for="t-race" src="/assets/kart-side-1600.webp" srcset="/assets/kart-side-800.webp 800w, /assets/kart-side-1600.webp 1600w" sizes="(max-width:760px) 100vw, 640px" alt="Rhys racing kart number 12" width="1600" height="1200" loading="lazy">
</figure>
</div></section>

<section class="band mist" aria-labelledby="art-h"><div class="wrap">
<div class="section-head"><div><h2 id="art-h">Latest articles</h2><p class="lede">What I'm learning about marketing, written as I go.</p></div><a class="more" href="/articles/">All articles</a></div>
<div class="post-list">{home_posts}</div>
</div></section>""")

# ------------------------------------------------------------------ WORK
page("work/index.html", "Work | Rhys Hanscombe, Marketing Manager",
 "Case studies from Rhys Hanscombe in event marketing, community and sponsorship, and lifecycle email, with the results and their limits.", "/work/",
 ld=(crumbs_ld([("Home", "/"), ("Work", "/work/")]),),
 body=f"""<section class="page-hero"><div class="wrap"><h1>Work</h1>
<p class="lede">Three projects I led. Each one shows what I did, the results with their limits, and what it would mean in sport, fitness and health.</p></div></section>
<section class="band"><div class="wrap">{WORK_GRID}</div></section>""")

for c in CASES:
    others = [x for x in CASES if x is not c]
    glance = "".join(f'<div class="card"><dl><dt>{k}</dt><dd>{inline(v)}</dd></dl></div>' for k, v in c["glance"])
    url = f"/work/{c['slug']}/"
    ld = ({"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["short"],
           "author": {"@type": "Person", "@id": SITE + "/#rhys", "name": NAME, "url": SITE + "/"}, "mainEntityOfPage": SITE + url,
           "image": SITE + "/assets/og.jpg", "inLanguage": "en-GB", "about": c["tag"]},
          crumbs_ld([("Home", "/"), ("Work", "/work/"), (c["title"], url)]))
    page(f"work/{c['slug']}/index.html", f"{c['title']} | Case study by Rhys Hanscombe", c["outcome"], "/work/", ld=ld, og_type="article",
         extra=PROGRESS + LIGHTBOX_JS, body=f"""<div class="progress" aria-hidden="true"></div>
<section class="page-hero" style="padding-bottom:88px"><div class="wrap"><p class="crumb"><a href="/work/">Work</a> / {c['tag']}</p>
<h1>{inline(c['title'])}</h1><p class="lede">{inline(c['outcome'])}</p></div></section>
<div class="wrap"><div class="glance">{glance}</div></div>
<section class="band" style="padding-top:64px" aria-labelledby="n-h"><div class="wrap">
<div class="section-head"><div><h2 id="n-h">The numbers</h2><p class="lede">Hover over or tap a chart for detail.</p></div></div>
<div class="numbers">{c['numbers']()}</div></div></section>
<section class="band mist"><div class="wrap"><article class="prose">{md(c['body'])}</article>
<div class="related"><div class="section-head"><div><h2>More case studies</h2></div><a class="more" href="/work/">All work</a></div>
<div class="work-grid two-up">{''.join(wcard(x) for x in others)}</div></div>
</div></section>""")

# ------------------------------------------------------------------ ABOUT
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

page("about/index.html", "About Rhys Hanscombe | From groundsman to Marketing Manager",
 "Rhys Hanscombe went from groundsman at Portsmouth FC to Marketing Manager at a UK and US data consultancy. CIM Level 6, personal trainer and kart racer.", "/about/",
 ld=({"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": PERSON}, crumbs_ld([("Home", "/"), ("About", "/about/")])),
 body=f"""<section class="page-hero about-hero"><div class="wrap">
<div><h1>From the pitch to marketing</h1>
<p class="lede">I started in sport, moved into marketing in 2022 and now run marketing for three brands. I work with the CEOs, sales and technical teams across the UK and US.</p>
<div class="actions on-dark" style="margin-top:30px"><a class="btn" href="{CV}">Download my CV</a><a class="btn-ghost" href="{MAILTO}"{CTA_EXT}>{CTA}</a></div></div>
<div class="photo-wrap"><div class="photo-card"><img src="/assets/rhys.webp" alt="Rhys Hanscombe" width="463" height="647"></div></div>
</div></section>
<section class="band"><div class="wrap two">
<div><h2>How I got here</h2><ol class="timeline">{tl}</ol></div>
<div><h2>What I bring</h2>
<p>In 2026 I ran 14 events, booked 22 speakers for 29 talks and produced our video podcast. I run a community forum of about 1,000 members and an email list of about 5,000. I plan how our new services go to market and build the decks sales use to sell them.</p>
<p style="margin-top:14px">I'm a qualified personal trainer, I studied sports science, I race karts and I run ultras. I'm the customer sport, fitness and health brands sell to.</p>
<h2 style="margin-top:44px">Qualifications</h2>
<ul class="quals">
<li><b>CIM Level 6 Diploma (Merit)</b>Professional and Digital Marketing</li>
<li><b>Product Marketing Alliance</b>AI for Product Marketing</li>
<li><b>University of Portsmouth</b>Year 1, BSc Sport, Health and Exercise Science</li>
<li><b>Level 3 Personal Trainer</b>NASM Performance Enhancement Specialist</li>
</ul></div>
</div></section>
<section class="band mist" aria-labelledby="out-h"><div class="wrap">
<div class="section-head"><div><h2 id="out-h">Outside of work</h2><p class="lede">Football, karting, running and the gym.</p></div></div>
<div class="gallery3">
<figure><img src="/assets/football-800.webp" srcset="/assets/football-800.webp 800w, /assets/football-1600.webp 1600w" sizes="(max-width:760px) 100vw, 520px" alt="Rhys playing football at Fratton Park" width="800" height="600" loading="lazy"></figure>
<figure><img src="/assets/kart-wave-800.webp" alt="Rhys waving from his kart on track" width="800" height="600" loading="lazy"></figure>
<figure class="tall"><img src="/assets/race-day-800.webp" alt="Rhys in his Hanscombe Racing helmet before a race" width="800" height="1067" loading="lazy"></figure>
</div></div></section>""")

# ------------------------------------------------------------------ ARTICLES
all_cards = "".join(post_card(*p) for p in ALL_POSTS)
page("articles/index.html", "Articles | Rhys Hanscombe on marketing",
 "Articles by Rhys Hanscombe on marketing practice, events, community, email, AI and sport and fitness marketing.", "/articles/",
 ld=({"@context": "https://schema.org", "@type": "Blog", "name": f"{NAME}: articles", "url": SITE + "/articles/", "author": {"@id": SITE + "/#rhys"}},
     crumbs_ld([("Home", "/"), ("Articles", "/articles/")])),
 body=f"""<section class="page-hero"><div class="wrap"><h1>Articles</h1>
<p class="lede">What I'm learning about marketing, written as I go. Some of these live on my Substack, The Marketing Journal.</p></div></section>
<section class="band"><div class="wrap"><div class="post-list">{all_cards}</div>
<p style="margin-top:36px"><a class="more" href="{SUBSTACK}" target="_blank" rel="noopener">Subscribe to The Marketing Journal on Substack</a></p></div></section>""")

for a in ARTICLES:
    url = f"/articles/{a['slug']}/"
    tags = "".join(f'<span class="pill">{esc(t)}</span> ' for t in a["tags"])
    ld = ({"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["description"],
           "datePublished": a["date"], "dateModified": a["date"], "author": {"@type": "Person", "@id": SITE + "/#rhys", "name": NAME, "url": SITE + "/"},
           "mainEntityOfPage": SITE + url, "image": SITE + "/assets/og.jpg", "inLanguage": "en-GB", "keywords": ", ".join(a["tags"])},
          crumbs_ld([("Home", "/"), ("Articles", "/articles/"), (a["title"], url)]))
    page(f"articles/{a['slug']}/index.html", f"{a['title']} | Rhys Hanscombe", a["description"] or a["title"], "/articles/", ld=ld, og_type="article",
         extra=PROGRESS + LIGHTBOX_JS, body=f"""<div class="progress" aria-hidden="true"></div>
<section class="page-hero"><div class="wrap"><p class="crumb"><a href="/articles/">Articles</a> / <time datetime="{a['date']}">{nice_date(a['date'])}</time></p>
<h1>{inline(a['title'])}</h1>{f'<p class="lede">{inline(a["description"])}</p>' if a['description'] else ''}<p style="margin-top:18px">{tags}</p></div></section>
<section class="band"><article class="wrap prose">{md(a['body'])}
<p style="margin-top:40px;font-weight:700">Written by <a href="/about/">Rhys Hanscombe</a>, Marketing Manager.</p></article></section>""")

# ------------------------------------------------------------------ 404
page("404.html", "Page not found | Rhys Hanscombe", "This page doesn't exist.", "",
"""<section class="page-hero"><div class="wrap"><h1>This page doesn't exist</h1><p class="lede">Check the address, or <a class="inline" href="/">go to the home page</a>.</p></div></section>""")

# ------------------------------------------------------------------ feeds, sitemap, robots, llms.txt
def rfc822(d): return datetime.datetime.fromisoformat(d).strftime("%a, %d %b %Y 00:00:00 +0000")
items = "".join(f"<item><title>{esc(a['title'])}</title><link>{SITE}/articles/{a['slug']}/</link><guid>{SITE}/articles/{a['slug']}/</guid><pubDate>{rfc822(a['date'])}</pubDate><description>{esc(a['description'])}</description></item>" for a in ARTICLES)
open(os.path.join(OUT, "feed.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{NAME}: articles</title><link>{SITE}/articles/</link><description>Articles on marketing by {NAME}</description><language>en-gb</language>{items}</channel></rss>')
urls = "".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u, d in PAGES)
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(os.path.join(OUT, "robots.txt"), "w").write(f"""# Search engines and AI assistants are welcome to read and cite this site.
User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")
case_lines = "\n".join(f"- [{c['title']}]({SITE}/work/{c['slug']}/): {c['outcome']}" for c in CASES)
art_lines = "\n".join(f"- [{t}]({u if u.startswith('http') else SITE + u}) ({d})" for t, d, u, _, _ in ALL_POSTS)
contact_lines = (f"- Email: {EMAIL}\n" if EMAIL else "") + f"- LinkedIn: {LINKEDIN}\n"
open(os.path.join(OUT, "llms.txt"), "w").write(f"""# {NAME}

> Marketing Manager based in Waterlooville, Hampshire, UK. Runs events, communities, email and product launches for three B2B brands at Business Thinking, a UK and US data consultancy. CIM Level 6 Diploma (Merit). Level 3 Personal Trainer with a background in sports science, karting and endurance running. Focused on marketing for sport, fitness and health.

## Strengths
- Events and sponsorship: ran 14 events in 2026 (12 monthly online meetups, a community launch at Brentford FC's Gtech Community Stadium and a two-day online conference), booked 22 speakers for 29 talks, 1,321 registrations and 594 live attendances.
- Community: runs a data community forum of about 1,000 members.
- Email and lifecycle marketing: email list of about 5,000; behaviour-based journeys in Mailchimp and Zapier.
- Go-to-market and sales enablement: market research, buyer personas, launch plans and sales decks.

## Case studies
{case_lines}

## Pages
- [About]({SITE}/about/): career from groundsman at Portsmouth FC (2018) to Marketing Manager (2025).
- [Work]({SITE}/work/)
- [Articles]({SITE}/articles/)
- [CV (PDF)]({SITE}{CV})

## Articles
{art_lines}

## Contact
{contact_lines}""")
open(os.path.join(OUT, "assets/site.css"), "w").write(CSS)
open(os.path.join(OUT, "assets/favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#034AFC"/><text x="31" y="43" font-family="Montserrat,Arial,sans-serif" font-weight="900" font-size="28" fill="#fff" text-anchor="middle">RH</text><circle cx="51" cy="41" r="4" fill="#FF7A1F"/></svg>')
open(os.path.join(OUT, "CNAME"), "w").write("rhyshanscombe.com\n")
print(f"built {len(PAGES)} pages, {len(ARTICLES)} native articles")
