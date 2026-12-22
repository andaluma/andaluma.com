#!/usr/bin/env python3
"""Builds andrevanwijngaarden.com (André's own site, part of Andaluma) into the andre/ folder.

Dutch lives at /, English under /en/.
After editing: python3 _src/build_consulting.py && python3 _src/pack_worker.py,
then deploy from andre/ with: npx wrangler@4 deploy (Worker 'andrevanwijngaarden').
Edit the copy in content_nl.py / content_en.py, then run:
    python3 _src/build_consulting.py
from the repo root. The generated HTML is committed, so the site stays plain static files.
"""
import json, os, sys
from html import escape

sys.path.insert(0, os.path.dirname(__file__))
from content_nl import NL
from content_en import EN
from terms import TERMS_NL, TERMS_EN
from privacy import PRIVACY_NL, PRIVACY_EN
NL["privacy"] = PRIVACY_NL
EN["privacy"] = PRIVACY_EN
NL["slugs"]["privacy"] = "privacy"
EN["slugs"]["privacy"] = "privacy"
NL["terms"] = TERMS_NL
EN["terms"] = TERMS_EN
NL["slugs"]["terms"] = "voorwaarden"
EN["slugs"]["terms"] = "terms"
from articles_nl import ARTICLES_NL
from articles_en import ARTICLES_EN

ARTICLES = {"nl": ARTICLES_NL, "en": ARTICLES_EN}
from sector_nl import SECTORS_NL
from praktijk_nl import PRAKTIJK_NL
PRAKTIJK = {"nl": PRAKTIJK_NL}
SECTORS = {"nl": SECTORS_NL}

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "andre")
SITE = "https://andrevanwijngaarden.com"
EMAIL = "andre@andaluma.com"
# Paste the booking page link here (Google Calendar appointment schedule, Cal.com, ...).
# While empty, every "book a call" button opens an email instead.
LINKEDIN = "https://www.linkedin.com/in/adriaanvanwijngaarden"
BOOKING_URL = "https://calendar.app.google/gJpJjEDVz61Afmy78"
LANGS = {"nl": NL, "en": EN}
# Cache-busting: the stylesheet URL changes whenever site.css changes,
# so browsers never combine new pages with an old cached stylesheet.
import hashlib
with open(os.path.join(ROOT, "site.css"), "rb") as _f:
    CSS_VERSION = hashlib.md5(_f.read()).hexdigest()[:8]

WORDMARK = ('<span class="wordmark"><span class="seg seg-an">An</span><span class="dot">·</span>'
            '<span class="seg seg-da">Da</span><span class="dot">·</span><span class="seg seg-lu">Lu</span>'
            '<span class="dot">·</span><span class="seg seg-ma">Ma</span></span>')


def url(lang, key):
    c = LANGS[lang]
    base = c["base"]
    return base if key == "home" else f"{base}{c['slugs'][key]}/"


def mailto(lang, subject=None):
    if BOOKING_URL:
        return BOOKING_URL
    c = LANGS[lang]
    s = subject or c["mail_subject"]
    return f"mailto:{EMAIL}?subject={s.replace(' ', '%20')}"


def person_ld():
    return {
        "@type": "Person", "@id": SITE + "/#andre",
        "name": "André van Wijngaarden", "jobTitle": "Business developer & AI consultant",
        "description": "The bridge between technology and people: AI for customer service and sales follow-up for small and medium-sized companies.",
        "knowsLanguage": ["nl", "en", "es"],
        "worksFor": {"@type": "Organization", "name": "Andaluma OÜ", "url": "https://andaluma.com/"},
        "url": SITE + "/", "image": SITE + "/img/andre.jpg",
        "sameAs": [LINKEDIN],
    }


def page(lang, key, title, desc, body, ld=None, here=None, there=None, noindex=False):
    """here/there override the URLs; there=None with here set means: no translation yet."""
    suffix = " | André van Wijngaarden"
    if len(title) > 62 and title.endswith(suffix):
        title = title[: -len(suffix)]  # Google cuts titles at ~60 characters
    c = LANGS[lang]
    other = "en" if lang == "nl" else "nl"
    explicit_pair = here is not None and there is not None
    has_alt = here is None or explicit_pair
    if here is None:
        here, there = url(lang, key), url(other, key)
        xdef = url("nl", key)
    elif explicit_pair:
        xdef = here if lang == "nl" else there
    else:
        there = url(other, "home")
        xdef = here
    nav_items = [("services", c["nav"]["services"], url(lang, "home") + "#" + c["anchor_services"]),
                 ("cases", c["nav"]["cases"], url(lang, "cases")),
                 ("about", c["nav"]["about"], url(lang, "about"))]
    if "articles" in c["slugs"]:
        nav_items.insert(2, ("articles", c["nav"]["articles"], url(lang, "articles")))
    cur = ' aria-current="page"'
    nav = "".join(
        f'<li class="hide-m"><a href="{h}"{cur if k == key else ""}>{t}</a></li>'
        for k, t, h in nav_items)
    graph = [person_ld()] + (ld or [])
    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}" />{chr(10) + '<meta name="robots" content="noindex" />' if noindex else ""}
<link rel="canonical" href="{SITE}{here}" />
<link rel="alternate" hreflang="{lang}" href="{SITE}{here}" />
{f'<link rel="alternate" hreflang="{other}" href="{SITE}{there}" />' if has_alt else ""}
<link rel="alternate" hreflang="x-default" href="{SITE}{xdef}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="André van Wijngaarden" />
<meta property="og:title" content="{escape(title)}" />
<meta property="og:description" content="{escape(desc)}" />
<meta property="og:url" content="{SITE}{here}" />
<meta property="og:image" content="{SITE}/img/andre.jpg" />
<meta property="og:locale" content="{'nl_NL' if lang == 'nl' else 'en_US'}" />
<link rel="icon" type="image/svg+xml" href="/favicon.svg" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400;1,700&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/site.css?v={CSS_VERSION}" />
<script type="application/ld+json">
{ld_json}
</script>
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="brand" href="{url(lang, 'home')}"><span class="me-name">André van Wijngaarden</span><span class="brand-sub">{c['brand_sub']} {WORDMARK}</span></a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu" aria-label="{c['menu_label']}"><span></span><span></span><span></span></button>
  <ul class="nav-links" id="site-menu">{nav}
    <li><a class="lang" href="{there}" hreflang="{other}" lang="{other}">{other.upper()}</a></li>
    <li><a class="btn btn-small" href="{mailto(lang)}">{c['cta_short']}</a></li>
  </ul>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
  <div class="foot-brand"><a class="brand" href="https://andaluma.com">{WORDMARK}</a><p>{c['footer']['part']}</p></div>
  <ul>
    <li><a href="{url(lang, 'home')}">{c['footer']['home']}</a></li>
    <li><a href="{url(lang, 'home')}#{c['anchor_services']}">{c['nav']['services']}</a></li>
    <li><a href="{url(lang, 'cases')}">{c['nav']['cases']}</a></li>
    {f'<li><a href="{url(lang, "articles")}">{c["nav"]["articles"]}</a></li>' if "articles" in c["slugs"] else ""}
    <li><a href="{url(lang, 'about')}">{c['nav']['about']}</a></li>
    <li><a href="{url(lang, 'terms')}">{c['terms']['eyebrow']}</a></li>
    <li><a href="{url(lang, 'privacy')}">{c['privacy']['eyebrow']}</a></li>
    <li><a href="https://andaluma.com">{c['footer']['holding']}</a></li>
    <li><a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a></li>
    <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
  </ul>
</div></footer>
<div class="mobile-cta"><a class="btn" href="{mailto(lang)}">{c['cta']}</a></div>
<script>(function(){{
var h=document.querySelector('header.nav'),t=h.querySelector('.menu-toggle');
t.addEventListener('click',function(){{var o=h.classList.toggle('open');t.setAttribute('aria-expanded',o);u();}});
h.querySelectorAll('.nav-links a').forEach(function(a){{a.addEventListener('click',function(){{h.classList.remove('open');t.setAttribute('aria-expanded',false);}});}});
var b=document.querySelector('.mobile-cta'),vis=new Set();
function u(){{b.classList.toggle('show',scrollY>300&&vis.size===0&&!h.classList.contains('open'));}}
if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{e.isIntersecting?vis.add(e.target):vis.delete(e.target);}});u();}});document.querySelectorAll('main .btn').forEach(function(x){{io.observe(x);}});}}
addEventListener('scroll',u,{{passive:true}});u();
}})();</script>
</body>
</html>
"""


def final_cta(lang):
    c = LANGS[lang]
    f = c["final"]
    return f"""<section class="final"><div class="wrap narrow">
  <h2>{f['title']}</h2>
  <p>{f['text']}</p>
  <a class="btn" href="{mailto(lang)}">{c['cta']} →</a>
</div></section>"""


def pkg_cards(lang):
    c = LANGS[lang]
    out = []
    for i, p in enumerate(c["packages"], 1):
        feat = " featured" if p["key"] == "pilot" else ""
        out.append(f"""<a class="pkg{feat}" style="--accent:{p['accent']}" href="{url(lang, p['key'])}">
  <h3>{p['name']}</h3>
  <p>{p['card']}</p>
  <div class="pkg-meta"><span class="pkg-price">{p['price']}</span><span class="pkg-time">{p['time']}</span></div>
</a>""")
    return "\n".join(out)


def build_home(lang):
    c = LANGS[lang]
    h = c["home"]
    quotes = "".join(f'<div class="quote">{q}</div>' for q in h["pains"])
    stats = "".join(f'<div class="stat{" stat-promise" if i == 1 else ""}"><span class="stat-kind">{k}</span><div class="stat-big">{a}</div><div class="stat-text">{b}</div></div>'
                    for i, (k, a, b) in enumerate(h["stats"]))
    control = "".join(f'<div class="ctrl"><h3>{a}</h3><p>{b}</p></div>' for a, b in h["control"])
    about = "".join(f"<p>{p}</p>" for p in h["about"])
    body = f"""<section class="hero hero-dark">
  <!-- PHOTO SWAP: replace /img/andre-hero.jpg (studio mic) and /img/andre-island.jpg (cliff, used below and on the About page)
       with one consistent portrait once André supplies it. Hero needs a wide/half-turned shot with room on the left for text. -->
  <div class="hero-bg"><img src="/img/andre-hero.jpg" width="900" height="1020" alt="{h['hero_alt']}" fetchpriority="high" /></div>
  <div class="wrap"><div class="hero-text">
    <div class="hi"><div><p class="hi-1">{h['hi']}</p><p class="hi-2">{h['hi_sub']}</p></div></div>
    <h1>{h['h1']}</h1>
    <p class="lead">{h['lead']}</p>
    <div class="cta-row"><a class="btn" href="{mailto(lang)}">{c['cta']} →</a></div>
    <p class="cta-note">{h['cta_note']} {h['cta_small']}</p>
  </div></div>
</section>

<section class="stats-band"><div class="wrap">
  <div class="stats">{stats}</div>
  <p class="fine">{h['proof_fine']} <a class="link-arrow" href="{url(lang, 'cases')}">{h['proof_link']} →</a></p>
</div></section>

<section class="block sand"><div class="wrap">
  <h2>{h['who_title']}</h2>
  <div class="grid-3 who">{"".join(f'<div class="who-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in h['who'])}</div>
  <p class="after-note">{h['pains_after']}</p>
</div></section>

<section class="block"><div class="wrap">
  <h2>{h['voice_title']}</h2>
  <p class="lead" style="margin-bottom:2rem">{h['voice_lead']}</p>
  {real_case_block(lang, h) if h.get("voice_case") else ""}<div class="voice"{' hidden' if h.get("voice_case") else ''}>
    <div class="msg msg-q"><span class="msg-label">{h['voice_q_label']}</span><p>{h['voice_q']}</p></div>
    <div class="voice-pair">
      <div class="msg msg-bad"><span class="msg-label">{h['voice_bad_label']}</span><p>{h['voice_bad']}</p></div>
      <div class="msg msg-good"><span class="msg-label">{h['voice_good_label']}</span><p>{h['voice_good']}</p></div>
    </div>
    <span class="voice-tag">{h['voice_tag']}</span>
  </div>
</div></section>

<section class="block sand"><div class="wrap">
  <h2>{h['triple_title']}</h2>
  <div class="grid-3 triple">{"".join(f'<div class="tw"><span class="tw-n">{i}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(h['triple'], 1))}</div>
  <div class="akkoord"><p><strong>{h['akkoord_title']}</strong> {h['akkoord_text']}</p></div>
  {f'<p class="cta-small" style="margin-top:1.75rem">{h["control_case"]}</p>' if h.get("control_case") else ""}
</div></section>

<section class="block" id="{c['anchor_services']}"><div class="wrap">
  <h2>{h['pkg_title']}</h2>
  <p class="lead" style="margin-bottom:2rem">{h['pkg_lead']}</p>
  <div class="grid-4">{pkg_cards(lang)}</div>
  <p class="pricing-note">{h['pricing_note']}</p>
  {f'<p class="cta-small" style="margin-top:0.75rem">{h["sector_note"]}</p>' if h.get("sector_note") else ""}
</div></section>

<section class="block sand"><div class="wrap">
  <div class="about-row">
    <img class="portrait-island" src="/img/andre-island.jpg" width="566" height="710" alt="André van Wijngaarden" loading="lazy" />
    <div>
      <h2>{h['about_title']}</h2>
      {about}
      <a class="link-arrow" href="{url(lang, 'about')}">{h['about_link']} →</a>
    </div>
  </div>
</div></section>

<section class="anda-short"><div class="wrap">
  <h2>{h['anda_title']}</h2>
  <p>{h['anda_text'][0]} <a class="link-arrow" href="https://andaluma.com">{h['anda_link']} →</a></p>
</div></section>
{final_cta(lang)}"""
    ld = [{
        "@type": "ProfessionalService", "name": c["service_name"], "url": SITE + url(lang, "home"),
        "description": h["lead"], "founder": {"@id": SITE + "/#andre"},
        "parentOrganization": {"@type": "Organization", "name": "Andaluma OÜ", "url": "https://andaluma.com/"},
        "areaServed": ["NL", "BE", "Worldwide (remote)"], "priceRange": "EUR 350 - EUR 4,950+",
        "email": EMAIL, "availableLanguage": ["nl", "en", "es"],
    }]
    return page(lang, "home", h["title"], h["desc"], body, ld)


def build_package(lang, p):
    c = LANGS[lang]
    L = c["labels"]
    quotes = "".join(f'<div class="quote">{q}</div>' for q in p["quotes"])
    items = "".join(f"<li>{i}</li>" for i in p["includes"])
    tl = "".join(f"<li><div><strong>{a}</strong><span>{b}</span></div></li>" for a, b in p["how"])
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    extra = "".join(f'<div class="callout">{x}</div>' for x in p.get("notes", []))
    body = f"""<section class="pkg-hero"><div class="wrap">
  <div>
    <p class="crumbs"><a href="{url(lang, 'home')}">{c['footer']['home']}</a> / <a href="{url(lang, 'home')}#{c['anchor_services']}">{c['nav']['services']}</a></p>
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
  </div>
  <aside class="facts" style="--accent:{p['accent']}">
    <dl>
      <dt>{L['price']}</dt><dd class="price">{p['price']}</dd>
      <dt>{L['time']}</dt><dd>{p['time_long']}</dd>
      <dt>{L['where']}</dt><dd>{L['where_v']}</dd>
      <dt>{L['langs']}</dt><dd>{L['langs_v']}</dd>
    </dl>
    <a class="btn" href="{mailto(lang, p['name'])}">{c['cta']} →</a>
    <small>{L['vat']}</small>
  </aside>
</div></section>

<section class="block sand"><div class="wrap">
  <p class="eyebrow">{L['for']}</p>
  <h2>{p['for_title']}</h2>
  <div class="grid-3">{quotes}</div>
</div></section>

<section class="block"><div class="wrap two-col">
  <div><h2>{L['get']}</h2><ul class="checks">{items}</ul></div>
  <div><h2>{L['how']}</h2><ol class="timeline">{tl}</ol></div>
</div></section>

<section class="block sand"><div class="wrap narrow-l">
  <p class="eyebrow">{L['outcome']}</p>
  <p class="outcome">{p['outcome']}</p>
  {extra}
</div></section>

{pkg_articles(lang, p)}
<section class="block"><div class="wrap narrow-l faq">
  <h2>{L['faq']}</h2>
  {faqs}
</div></section>
{final_cta(lang)}"""
    price_num = p["price_from"]
    ld = [
        {"@type": "Service", "name": p["name"], "description": p["desc"], "serviceType": p["name"],
         "provider": {"@id": SITE + "/#andre"}, "areaServed": ["NL", "BE", "Worldwide (remote)"],
         "offers": {"@type": "Offer", "priceCurrency": "EUR", "price": str(price_num),
                    "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "EUR",
                                           "minPrice": price_num, "maxPrice": p["price_to"],
                                           "valueAddedTaxIncluded": False}}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": c["service_name"], "item": SITE + url(lang, "home")},
            {"@type": "ListItem", "position": 2, "name": p["name"], "item": SITE + url(lang, p["key"])}]},
    ]
    return page(lang, p["key"], p["title"], p["desc"], body, ld)


def build_prose(lang, key):
    c = LANGS[lang]
    d = c[key]
    body = f"""<section class="pkg-hero" style="padding-bottom:1rem"><div class="wrap narrow">
  <p class="eyebrow">{d['eyebrow']}</p>
  <h1>{d['h1']}</h1>
  <p class="lead">{d['lead']}</p>
</div></section>
<section class="block" style="padding-top:2rem"><div class="wrap narrow prose">
{d['html']}
</div></section>
{case_list(lang) if key == "cases" else ""}
{final_cta(lang)}"""
    return page(lang, key, d["title"], d["desc"], body)


def case_url(lang, cs):
    return f"{LANGS[lang]['base']}praktijk/{cs['slug']}/"


def case_list(lang, exclude=None):
    cases = [x for x in PRAKTIJK.get(lang, []) if x["slug"] != exclude]
    if not cases:
        return ""
    cards = "".join(f"""<a class="case-card" href="{case_url(lang, x)}">
  <img src="{x['steps'][0][0]}" alt="" loading="lazy" width="1080" height="1350" />
  <div><span class="art-date">{x['tag']}</span><h3>{x['h1']}</h3><p>{x['teaser']}</p><span class="link-arrow">Bekijk het voorbeeld →</span></div>
</a>""" for x in cases)
    title = "Meer uit de praktijk" if exclude else "Uit de praktijk"
    return f"""<section class="block sand"><div class="wrap">
  <h2>{title}</h2>
  <p class="lead" style="margin-bottom:1.75rem">Echte momenten uit mijn AI-chat, met klantgegevens onscherp gemaakt. Snel, persoonlijk, en altijd met een mens aan het stuur.</p>
  <div class="grid-2">{cards}</div>
</div></section>"""


def img_size(src):
    """Real pixel size of an image under andre/, for width/height attributes."""
    try:
        from PIL import Image
        with Image.open(os.path.join(ROOT, src.lstrip("/"))) as im:
            return im.size
    except Exception:
        return (1080, 1350)


def real_case_block(lang, h):
    v = h["voice_case"]
    return f"""<div class="real-case">
    <img src="{v['img']}" alt="{v['alt']}" loading="lazy" width="{img_size(v['img'])[0]}" height="{img_size(v['img'])[1]}" />
    <div>
      <span class="art-date">{v['label']}</span>
      <p class="real-case-text">{v['text']}</p>
      <a class="link-arrow" href="{v['link']}">{v['link_text']} →</a>
    </div>
  </div>"""


def build_case(lang, cs):
    c = LANGS[lang]
    steps = "".join(f"""<figure class="case-step">
  <img src="{img}" alt="{t}" loading="lazy" width="{img_size(img)[0]}" height="{img_size(img)[1]}" />
  <figcaption><span class="step-n">{i}</span><strong>{t}</strong>{d}</figcaption>
</figure>""" for i, (img, t, d) in enumerate(cs["steps"], 1))
    by_slug = {a["slug"]: a for a in ARTICLES.get(lang, [])}
    arts = [by_slug[x] for x in cs["articles"] if x in by_slug]
    here = case_url(lang, cs)
    body = f"""<section class="pkg-hero" style="padding-bottom:1rem"><div class="wrap narrow">
  <p class="crumbs"><a href="{url(lang, 'home')}">{c['footer']['home']}</a> / <a href="{url(lang, 'cases')}">{c['nav']['cases']}</a> / Uit de praktijk</p>
  <p class="eyebrow">Uit de praktijk · {cs['tag']}</p>
  <h1>{cs['h1']}</h1>
  <p class="lead">{cs['lead']}</p>
</div></section>
<section class="block" style="padding-top:1.5rem"><div class="wrap">
  <div class="grid-2 case-sit">
    <div class="case-box"><h3>De situatie</h3><p>{cs['situation']}</p></div>
    <div class="case-box"><h3>Hoe de werkwijze reageerde</h3><p>{cs['how']}</p></div>
  </div>
  <div class="case-steps n{len(cs['steps'])}">{steps}</div>
  <p class="fine" style="margin-top:1rem">Echte chats. Klantnamen, nummers en interne kenmerken zijn onherkenbaar gemaakt.</p>
  <div class="callout" style="margin-top:2rem"><strong>Waarom dit in de praktijk werkt:</strong> {cs['why']}</div>
  <div class="cta-box"><p class="eyebrow">Wat dit laat zien</p><h3>{cs['shows']}</h3>
    <div class="cta-row"><a class="btn" href="{mailto(lang)}">{c['cta']} →</a></div></div>
</div></section>
{f'<section class="block"><div class="wrap"><h2>Lees meer over dit onderwerp</h2>{art_cards(lang, arts)}</div></section>' if arts else ''}
{case_list(lang, exclude=cs['slug'])}
{final_cta(lang)}"""
    ld = [{"@type": "Article", "headline": cs["h1"].strip('"'), "description": cs["desc"], "inLanguage": lang,
           "datePublished": cs["date"], "author": {"@id": SITE + "/#andre"},
           "image": SITE + cs["steps"][0][0], "mainEntityOfPage": SITE + here}]
    return page(lang, "case", cs["title"], cs["desc"], body, ld, here=here)


def art_cards(lang, arts, cls="grid-3"):
    A = LANGS[lang]["articles_page"]
    return f'<div class="{cls} art-mini">' + "".join(f"""<a class="art-card" href="{article_url(lang, a)}">
  <span class="art-date">{a['minutes']} min</span>
  <h2>{a['h1']}</h2>
  <p>{a['teaser']}</p>
  <span class="link-arrow">{A['read']} →</span>
</a>""" for a in arts) + "</div>"


def latest_articles(lang):
    if lang not in ARTICLES:
        return ""
    A = LANGS[lang]["articles_page"]
    return f"""<section class="block"><div class="wrap">
  <h2>{A['home_title']}</h2>
  {art_cards(lang, ARTICLES[lang][:3])}
  <p style="margin-top:1.5rem"><a class="link-arrow" href="{url(lang, 'articles')}">{A['all']} →</a></p>
</div></section>"""


def pkg_articles(lang, p):
    if lang not in ARTICLES:
        return ""
    arts = [a for a in ARTICLES[lang] if a["cta_pkg"] == p["key"]][:3]
    if not arts:
        return ""
    A = LANGS[lang]["articles_page"]
    return f"""<section class="block"><div class="wrap">
  <p class="eyebrow">{A['pkg_eyebrow']}</p>
  {art_cards(lang, arts, "grid-3" if len(arts) > 2 else "grid-2")}
</div></section>"""


def build_sector(lang, s):
    c = LANGS[lang]
    A = c["articles_page"]
    here = f"{c['base']}{s['slug']}/"
    pk = next(p for p in c["packages"] if p["key"] == s["cta_pkg"])
    quotes = "".join(f'<div class="quote">{q}</div>' for q in s["quotes"])
    items = "".join(f"<li>{i}</li>" for i in s["help"])
    case = "".join(f"<p>{x}</p>" for x in s["case"])
    by_slug = {a["slug"]: a for a in ARTICLES.get(lang, [])}
    arts = [by_slug[x] for x in s["articles"] if x in by_slug]
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in s["faq"])
    body = f"""<section class="pkg-hero"><div class="wrap">
  <div>
    <p class="crumbs"><a href="{url(lang, 'home')}">{c['footer']['home']}</a> / {s['eyebrow']}</p>
    <h1>{s['h1']}</h1>
    <p class="lead">{s['lead']}</p>
    <div class="cta-row" style="margin-top:1.75rem"><a class="btn" href="{mailto(lang)}">{c['cta']} →</a></div>
  </div>
  <aside class="facts" style="--accent:var(--coral)">
    <p class="proof-label" style="font-size:0.65rem;letter-spacing:0.16em;text-transform:uppercase;color:var(--muted)">{s['proof_label']}</p>
    <p class="price" style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:700;margin:0.3rem 0">{s['proof_big']}</p>
    <small>{s['proof_text']}</small>
  </aside>
</div></section>

<section class="block sand"><div class="wrap">
  <h2>{s['quotes_title']}</h2>
  <div class="grid-3">{quotes}</div>
</div></section>

<section class="block"><div class="wrap two-col">
  <div><h2>{s['help_title']}</h2><ul class="checks">{items}</ul>
    <p style="margin-top:1.5rem"><a class="link-arrow" href="{url(lang, pk['key'])}">{pk['name']} · {pk['price']} →</a></p></div>
  <div class="prose"><h2>{s['case_title']}</h2>{case}
    <p><a class="link-arrow" href="{url(lang, 'cases')}">{c['nav']['cases']} →</a></p></div>
</div></section>

<section class="block sand"><div class="wrap">
  <p class="eyebrow">{A['pkg_eyebrow']}</p>
  {art_cards(lang, arts)}
</div></section>

<section class="block"><div class="wrap narrow faq">
  <h2>{c['labels']['faq']}</h2>
  {faqs}
</div></section>
{final_cta(lang)}"""
    ld = [{"@type": "Service", "name": s["h1"], "description": s["desc"], "serviceType": s["h1"],
           "provider": {"@id": SITE + "/#andre"}, "areaServed": ["NL", "BE"],
           "audience": {"@type": "BusinessAudience", "name": s["eyebrow"]}},
          {"@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}]
    return page(lang, "sector", s["title"], s["desc"], body, ld, here=here)


def build_404(lang):
    c = LANGS[lang]
    body = f"""<section class="pkg-hero"><div class="wrap narrow">
  <h1>Deze pagina bestaat niet (meer).</h1>
  <p class="lead">Misschien is hij verhuisd. Kijk op de <a href="/">homepage</a>, bij de <a href="{url(lang, 'articles')}">artikelen</a>, of <a href="/en/">switch to English</a>.</p>
  <div class="cta-row" style="margin-top:1.75rem"><a class="btn" href="/">Naar de homepage →</a></div>
</div></section>"""
    return page(lang, "404", "Pagina niet gevonden | André van Wijngaarden", "Deze pagina bestaat niet.", body, here="/404.html", noindex=True)


def translation_url(lang, a):
    """URL of the same article in the other language, or None."""
    if lang == "en":
        nl = next((x for x in ARTICLES["nl"] if x["slug"] == a.get("nl_slug")), None)
        return article_url("nl", nl) if nl else None
    en = next((x for x in ARTICLES.get("en", []) if x.get("nl_slug") == a["slug"]), None)
    return article_url("en", en) if en else None


def article_url(lang, a):
    return f"{url(lang, 'articles')}{a['slug']}/"


def build_article_index(lang):
    c = LANGS[lang]
    A = c["articles_page"]
    cards = "".join(f"""<a class="art-card" href="{article_url(lang, a)}">
  <span class="art-date">{a['minutes']} min</span>
  <h2>{a['h1']}</h2>
  <p>{a['teaser']}</p>
  <span class="link-arrow">{A['read']} →</span>
</a>""" for a in ARTICLES[lang])
    body = f"""<section class="pkg-hero" style="padding-bottom:1rem"><div class="wrap narrow">
  <p class="eyebrow">{A['eyebrow']}</p>
  <h1>{A['h1']}</h1>
  <p class="lead">{A['lead']}</p>
</div></section>
<section class="block" style="padding-top:2rem"><div class="wrap narrow art-list">
{cards}
</div></section>
{final_cta(lang)}"""
    other = "en" if lang == "nl" else "nl"
    there = url(other, "articles") if other in ARTICLES else None
    return page(lang, "articles", A["title"], A["desc"], body, here=url(lang, "articles"), there=there)


def build_article(lang, a):
    c = LANGS[lang]
    A = c["articles_page"]
    pk = next(p for p in c["packages"] if p["key"] == a["cta_pkg"])
    by_slug = {r["slug"]: r for r in ARTICLES[lang]}
    related = [by_slug[s] for s in a.get("related", []) if s in by_slug] or [r for r in ARTICLES[lang] if r["slug"] != a["slug"]][:2]
    rel = "".join(f'<li><a href="{article_url(lang, r)}">{r["h1"]}</a></li>' for r in related)
    body = f"""<article>
<section class="pkg-hero" style="padding-bottom:1rem"><div class="wrap narrow">
  <p class="crumbs"><a href="{url(lang, 'home')}">{c['footer']['home']}</a> / <a href="{url(lang, 'articles')}">{c['nav']['articles']}</a></p>
  <h1>{a['h1']}</h1>
  <p class="art-meta"><img src="/img/andre.jpg" width="36" height="36" alt="" />André van Wijngaarden · {a['minutes']} min</p>
  <div class="short-answer"><span>{A['short']}</span>{a['short']}</div>
</div></section>
<section class="block" style="padding-top:1.5rem"><div class="wrap narrow prose">
{a['html']}
<aside class="cta-box">
  <p class="eyebrow">{A['cta_eyebrow']}</p>
  <h3>{a['cta_title']}</h3>
  <p>{a['cta_text']}</p>
  <div class="cta-row"><a class="btn" href="{mailto(lang)}">{c['cta']} →</a><a class="btn btn-ghost" href="{url(lang, pk['key'])}">{pk['name']} · {pk['price']}</a></div>
</aside>
<aside class="author-box">
  <img src="/img/andre.jpg" width="88" height="88" alt="André van Wijngaarden" loading="lazy" />
  <div><strong>André van Wijngaarden</strong><p>{A['author']}</p><a class="link-arrow" href="{url(lang, 'about')}">{c['nav']['about']} →</a></div>
</aside>
{f'<div class="related"><h3>{A["related"]}</h3><ul>{rel}</ul></div>' if rel else ''}
</div></section>
</article>
{final_cta(lang)}"""
    here = article_url(lang, a)
    ld = [{"@type": "Article", "headline": a["h1"], "description": a["desc"], "inLanguage": lang,
           "datePublished": a["date"], "dateModified": a["date"], "author": {"@id": SITE + "/#andre"},
           "image": SITE + "/img/andre.jpg", "mainEntityOfPage": SITE + here,
           "publisher": {"@type": "Organization", "name": "Andaluma OÜ", "url": "https://andaluma.com/"}},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + url(lang, "home")},
              {"@type": "ListItem", "position": 2, "name": c["nav"]["articles"], "item": SITE + url(lang, "articles")},
              {"@type": "ListItem", "position": 3, "name": a["h1"], "item": SITE + here}]}]
    return page(lang, "article", a["title"], a["desc"], body, ld, here=here, there=translation_url(lang, a))


def write(path, html):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(html)
    return path


def main():
    written = []
    for lang, c in LANGS.items():
        written.append(write(url(lang, "home"), build_home(lang)))
        for p in c["packages"]:
            written.append(write(url(lang, p["key"]), build_package(lang, p)))
        for key in ("about", "cases", "terms", "privacy"):
            written.append(write(url(lang, key), build_prose(lang, key)))
        for cs in PRAKTIJK.get(lang, []):
            written.append(write(case_url(lang, cs), build_case(lang, cs)))
        for s in SECTORS.get(lang, []):
            written.append(write(f"{c['base']}{s['slug']}/", build_sector(lang, s)))
        if lang in ARTICLES:
            written.append(write(url(lang, "articles"), build_article_index(lang)))
            for a in ARTICLES[lang]:
                written.append(write(article_url(lang, a), build_article(lang, a)))
    # 404 page (not in the sitemap)
    with open(os.path.join(ROOT, "404.html"), "w") as f:
        f.write(build_404("nl"))
    dates = {}
    for lg, arts in ARTICLES.items():
        for a in arts:
            dates[article_url(lg, a)] = a["date"]
    import datetime
    today = datetime.date.today().isoformat()
    urls = written
    sm = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{dates.get(u, today)}</lastmod></url>" for u in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("\n".join(written))


if __name__ == "__main__":
    main()
