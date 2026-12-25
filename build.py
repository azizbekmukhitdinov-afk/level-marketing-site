#!/usr/bin/env python3
"""Level Marketing static site builder.

Reads site.json, i18n.py and content/<lang>/blog/*.md and writes the finished site to docs/.
Standard library only:
    python3 build.py
"""
import html
import json
import re
import shutil
import sys
from datetime import date, datetime
from pathlib import Path

from i18n import CLIENTS, LANG_NAMES, LANG_SHORT, LANGS, LEAD, PREFIX, PRIVACY, RUBRICS, T, TEAM
from services import HOME_CARD, HUB, SERVICES

RUBRIC_NAMES = dict(RUBRICS)

ROOT = Path(__file__).resolve().parent
# GitHub Pages serves the folder docs/ from the main branch, so the built site is committed.
DIST = ROOT / "docs"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
BASE = SITE["url"].rstrip("/")
# Sub-path the site lives under (e.g. /level-marketing-site on github.io); empty on a custom domain.
ROOT_PATH = re.sub(r"^https?://[^/]+", "", BASE)
# Stylesheet version, so browsers fetch the new CSS after every change.
CSS_VERSION = __import__("hashlib").md5((ROOT / "static" / "style.css").read_bytes()).hexdigest()[:8]
# The leVel wordmark traced from the original logo file (810×240 units), reused on the generated covers.
LOGO_PATH = re.search(r' d="([^"]+)"', (ROOT / "static" / "logo.svg").read_text()).group(1)

# ---------- markdown ----------

def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)

    def link(m):
        label, url = m.group(1), m.group(2).replace('"', "%22")
        external = url.startswith("http") and not url.startswith(BASE)
        rel = ' target="_blank" rel="noopener"' if external else ""
        return f'<a href="{url}"{rel}>{label}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)


def slugify(text):
    s = re.sub(r"[^\w\s-]", "", text.lower().replace("‘", "").replace("'", ""))
    return re.sub(r"[\s_]+", "-", s).strip("-")[:60]


def markdown(src):
    """Small markdown subset: headings, paragraphs, lists, quotes, tables, hr. Returns (html, toc)."""
    lines = src.replace("\r\n", "\n").split("\n")
    out, toc, para = [], [], []
    i = 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush(); i += 1; continue
        m = re.match(r"^(#{2,4})\s+(.*)$", s)
        if m:
            flush()
            level, text = len(m.group(1)), m.group(2)
            hid = slugify(text)
            if level == 2:
                toc.append((hid, text))
            out.append(f'<h{level} id="{hid}">{inline(text)}</h{level}>')
            i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\((\S+?)(?:\s+(\d+)x(\d+))?\)$", s)
        if m:
            # Illustration on its own line: ![alt](/img/blog/x.jpg) or ![alt](/img/blog/x.jpg 1200x675)
            flush()
            alt, src = html.escape(m.group(1)), m.group(2).replace('"', "%22")
            size = f' width="{m.group(3)}" height="{m.group(4)}"' if m.group(3) else ""
            out.append(f'<figure class="illus"><img src="{src}" alt="{alt}" loading="lazy" decoding="async"{size}></figure>')
            i += 1; continue
        if re.match(r"^(-{3,}|\*{3,})$", s):
            flush(); out.append("<hr>"); i += 1; continue
        if s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            out.append("<blockquote><p>" + inline(" ".join(buf)) + "</p></blockquote>")
            continue
        if re.match(r"^[-*]\s+", s) or re.match(r"^\d+[.)]\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+[.)]\s+", s))
            pat = r"^\d+[.)]\s+" if ordered else r"^[-*]\s+"
            items = []
            while i < len(lines) and re.match(pat, lines[i].strip()):
                items.append(re.sub(pat, "", lines[i].strip()))
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip(); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-+", lines[i + 1].strip()):
            flush()
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            head = cells(s); i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            t = "<div class=\"table\"><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(t + "</tbody></table></div>")
            continue
        para.append(s); i += 1
    flush()
    return "\n".join(out), toc


# ---------- content ----------

class Post:
    def __init__(self, path, lang):
        raw = path.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not m:
            raise ValueError(f"{path}: missing front matter")
        meta = {}
        for line in m.group(1).split("\n"):
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
        for key in ("title", "description", "date"):
            if not meta.get(key):
                raise ValueError(f"{path}: front matter needs '{key}'")
        self.lang = lang
        self.title = meta["title"]
        self.description = meta["description"]
        self.date = datetime.strptime(meta["date"], "%Y-%m-%d").date()
        self.updated = datetime.strptime(meta["updated"], "%Y-%m-%d").date() if meta.get("updated") else None
        self.slug = meta.get("slug") or path.stem
        if not re.match(r"^[a-z0-9-]+$", self.slug):
            raise ValueError(f"{path}: slug must be lowercase latin letters, digits and dashes")
        # Versions of one post in different languages share the same key.
        self.key = meta.get("key") or self.slug
        self.kind = meta.get("type", "article")
        # Among posts of the same date, higher weight is listed first.
        self.weight = int(meta.get("weight", "0") or 0)
        self.rubric = meta.get("rubric", "")
        if self.kind != "case" and self.rubric not in RUBRIC_NAMES:
            raise ValueError(f"{path}: rubric must be one of {', '.join(RUBRIC_NAMES)}")
        self.tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
        self.image = meta.get("image", "")
        if self.image and not (ROOT / "static" / self.image.lstrip("/")).exists():
            raise ValueError(f"{path}: image {self.image} not found in static/")
        self.draft = meta.get("draft", "").lower() in ("true", "yes", "ha")
        self.body, self.toc = markdown(m.group(2))
        words = len(re.sub(r"<[^>]+>", " ", self.body).split())
        self.minutes = max(1, round(words / 200))

    @property
    def path(self):
        return f"{PREFIX[self.lang]}/blog/{self.slug}/"

    @property
    def cover(self):
        return self.image or f"/covers/{self.lang}-{self.slug}.svg"


def load_posts():
    posts = {}
    today = date.today()
    for lang in LANGS:
        items = []
        folder = ROOT / "content" / lang / "blog"
        for f in sorted(folder.glob("*.md")):
            p = Post(f, lang)
            if not p.draft and p.date <= today:
                items.append(p)
        for attr in ("slug", "key"):
            vals = [getattr(p, attr) for p in items]
            dupes = {v for v in vals if vals.count(v) > 1}
            if dupes:
                raise ValueError(f"duplicate {attr} in {lang}: {dupes}")
        posts[lang] = sorted(items, key=lambda p: (p.date, p.weight, p.slug), reverse=True)
    return posts


# ---------- templates ----------

def fmt_date(d, lang):
    if lang == "en":
        return f"{T[lang]['months'][d.month - 1]} {d.day}, {d.year}"
    return f"{d.day} {T[lang]['months'][d.month - 1]} {d.year}"


def tg_url():
    return "https://t.me/" + SITE["contacts"]["telegram"].lstrip("@") if SITE["contacts"].get("telegram") else ""


def contact_link(lang):
    """Every «free audit» button: the lead page (works without JS); with JS it opens the popup form."""
    return PREFIX[lang] + LEAD[lang]["path"]


def ext_attr(url):
    return ' target="_blank" rel="noopener"' if url.startswith("http") else ""


def home_alts():
    return {l: PREFIX[l] + "/" for l in LANGS}


def page(lang, title, desc, path, body, alts=None, schema=None, og_type="website", og_image=""):
    t = T[lang]
    alts = alts if alts is not None else home_alts()
    hreflang = ""
    if alts:
        hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">' for l, p in alts.items())
        if "uz" in alts:
            hreflang += f'<link rel="alternate" hreflang="x-default" href="{BASE}{alts["uz"]}">'
    schema_tag = "".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or [])
    )
    p = PREFIX[lang]
    cta = contact_link(lang)
    langs = "".join(
        f'<a class="lang{" on" if l == lang else ""}" href="{(alts or {}).get(l, PREFIX[l] + "/")}" hreflang="{l}" title="{LANG_NAMES[l]}">{LANG_SHORT[l]}</a>'
        for l in LANGS
    )
    og_img = f'<meta property="og:image" content="{BASE}{og_image}">' if og_image else ""
    gads = ""
    if SITE.get("gads_id"):
        gads = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={SITE["gads_id"]}"></script>\n'
                f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}"
                f"gtag('js',new Date());gtag('config','{SITE['gads_id']}');"
                f"window.LM_GADS='{SITE.get('gads_lead', '')}';</script>")
    return f"""<!doctype html>
<html lang="{t['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{path}">
{hreflang}
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:locale" content="{t['og_locale']}">
{og_img}
<meta name="twitter:card" content="{'summary_large_image' if og_image else 'summary'}">
<meta name="theme-color" content="#0c2549">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{SITE['name']}" href="{p}/rss.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v={CSS_VERSION}">
{schema_tag}
{gads}
</head>
<body>
<header class="top"><div class="wrap nav">
  <a class="logo" href="{p}/" aria-label="{SITE['name']}"><img class="mark" src="/logo.svg" alt="" width="95" height="28"><span class="tag">marketing</span></a>
  <div class="langs">{langs}</div>
  <button class="burger" type="button" aria-label="{t['menu']}" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  <nav id="menu">
    <a href="{p}{HUB[lang]['path']}">{t['nav_services']}</a>
    <a href="{p}{t['cases_path']}">{t['nav_cases']}</a>
    <a href="{p}/#team">{t['nav_team']}</a>
    <a href="{p}/blog/">{t['nav_blog']}</a>
    <a href="{p}/#location">{t['nav_location']}</a>
    <a href="{p}/#contact">{t['nav_contact']}</a>
    <a class="btn small" href="{cta}" data-lead>{t['cta']}</a>
  </nav>
</div></header>
<script>
document.querySelector('.burger').addEventListener('click', function () {{
  var open = document.body.classList.toggle('menu-open');
  this.setAttribute('aria-expanded', open);
}});
document.querySelectorAll('#menu a').forEach(function (a) {{
  a.addEventListener('click', function () {{ document.body.classList.remove('menu-open'); }});
}});
</script>
<main>
{body}
</main>
{lead_modal(lang)}
<footer class="foot"><div class="wrap">
  <div>
    <a class="logo" href="{p}/" aria-label="{SITE['name']}"><img class="mark" src="/logo.svg" alt="" width="95" height="28"><span class="tag">marketing</span></a>
    <p>{t['footer']}</p>
    <p>{t['address']}</p>
  </div>
  <div class="contacts">{footer_contacts(lang)}</div>
  <p class="copy">© {date.today().year} {SITE['name']} · <a href="{PREFIX[lang]}{PRIVACY[lang]['path']}">{PRIVACY[lang]['link']}</a></p>
</div></footer>
</body>
</html>
"""


def social_links():
    """Our other public pages: Telegram channel, Facebook, YouTube, LinkedIn."""
    c = SITE["contacts"]
    out = []
    if c.get("telegram_channel"):
        out.append(("Telegram kanal", "https://t.me/" + c["telegram_channel"].lstrip("@")))
    for label, key in (("Facebook", "facebook"), ("YouTube", "youtube"), ("LinkedIn", "linkedin")):
        if c.get(key):
            out.append((label, c[key]))
    return out


def footer_contacts(lang):
    c = SITE["contacts"]
    links = []
    if c.get("telegram"):
        links.append(f'<a href="{tg_url()}" target="_blank" rel="noopener">Telegram</a>')
    if c.get("instagram"):
        links.append(f'<a href="https://instagram.com/{c["instagram"].lstrip("@")}" target="_blank" rel="noopener">Instagram</a>')
    for label, url in social_links():
        links.append(f'<a href="{url}" target="_blank" rel="noopener">{label}</a>')
    if c.get("phone"):
        tel = re.sub(r"[^\d+]", "", c["phone"])
        links.append(f'<a href="tel:{tel}">{html.escape(c["phone"])}</a>')
    return "".join(links) or f"<span>{T[lang]['contact_soon']}</span>"


def contact_block(lang):
    t = T[lang]
    c = SITE["contacts"]
    rows = []
    if c.get("telegram"):
        rows.append(f'<a class="contact" href="{tg_url()}" target="_blank" rel="noopener"><small>{t["contact_tg"]}</small><b>@{c["telegram"].lstrip("@")}</b></a>')
    if c.get("phone"):
        tel = re.sub(r"[^\d+]", "", c["phone"])
        rows.append(f'<a class="contact" href="tel:{tel}"><small>{t["contact_call"]}</small><b>{html.escape(c["phone"])}</b></a>')
    if c.get("instagram"):
        rows.append(f'<a class="contact" href="https://instagram.com/{c["instagram"].lstrip("@")}" target="_blank" rel="noopener"><small>{t["contact_ig"]}</small><b>@{c["instagram"].lstrip("@")}</b></a>')
    return f"""<section class="wrap block" id="contact"><h2>{t['contact_h']}</h2>
<p class="lead">{t['contact_p']}</p><div class="contacts-grid">{"".join(rows)}</div></section>"""


def yandex_map_url():
    g = SITE.get("geo")
    if g:
        return f"https://yandex.uz/maps/?pt={g['lon']},{g['lat']}&z=17&l=map"
    return "https://yandex.uz/maps/?text=" + SITE["name"]


def location_block(lang):
    t = T[lang]
    from urllib.parse import quote
    g = SITE.get("geo")
    q = f"{g['lat']},{g['lon']}" if g else quote(f"{SITE['name']}, Toshkent")
    return f"""<section class="band"><div class="wrap block" id="location"><h2>{t['location_h']}</h2>
<div class="location"><div><p class="addr">{html.escape(t['address'])}</p><p>{t['location_p']}</p>
<p class="maplinks"><a class="btn small" href="https://www.google.com/maps/search/?api=1&query={q}" target="_blank" rel="noopener">{t['open_google']}</a>
<a class="btn small ghost-light" href="{yandex_map_url()}" target="_blank" rel="noopener">{t['open_yandex']}</a></p></div>
<iframe class="map" title="{t['location_h']}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={q}&z=17&output=embed"></iframe></div>
</div></section>"""


def card(post):
    t = T[post.lang]
    label = t["case_label"] if post.kind == "case" else RUBRIC_NAMES[post.rubric][post.lang]
    return f"""<a class="card" href="{post.path}">
  <span class="thumb"><img src="{post.cover}" alt="{html.escape(post.title)}" loading="lazy" width="600" height="315"></span>
  <span class="card-body">
  <span class="meta"><b>{label}</b> · {fmt_date(post.date, post.lang)} · {post.minutes} {t['min_read']}</span>
  <h3>{html.escape(post.title)}</h3>
  <p>{html.escape(post.description)}</p>
  <span class="more">{t['read_more']} →</span>
  </span>
</a>"""


def org_schema(lang):
    s = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": SITE["name"],
        "url": BASE + PREFIX[lang] + "/",
        "description": T[lang]["home_desc"],
        "areaServed": "UZ",
        "address": {"@type": "PostalAddress", "streetAddress": SITE.get("street", ""), "addressLocality": "Tashkent", "addressCountry": "UZ"},
        "legalName": SITE.get("legal_name", SITE["name"]),
        "logo": BASE + "/logo.png",
    }
    c = SITE["contacts"]
    if c.get("phone"):
        s["telephone"] = c["phone"]
    if SITE.get("geo"):
        s["geo"] = {"@type": "GeoCoordinates", "latitude": SITE["geo"]["lat"], "longitude": SITE["geo"]["lon"]}
        s["hasMap"] = yandex_map_url()
    same = [u for u in (tg_url(), "https://instagram.com/" + c["instagram"].lstrip("@") if c.get("instagram") else "") if u]
    same += [u for _, u in social_links()]
    if same:
        s["sameAs"] = same
    return s


def team_block(lang):
    t = T[lang]
    members = "".join(
        f'<figure class="member"><img src="/img/team/{img}" alt="{html.escape(name)}" loading="lazy" width="240" height="280">'
        f'<figcaption><b>{html.escape(name)}</b><span>{t["roles"][role]}</span></figcaption></figure>'
        for img, name, role in TEAM
    )
    return f"""<section class="wrap block" id="team">
<h2>{t['about_h']}</h2><p class="lead about-p">{t['about_p']}</p>
<h2 class="team-h">{t['team_h']}</h2>
<div class="team">{members}<div class="member more"><span>{t['team_more']}</span></div></div>
</section>"""


def clients_block(lang):
    t = T[lang]
    names = " · ".join(html.escape(n) for n in CLIENTS)
    return f"""<section class="band clients"><div class="wrap block">
<h2>{t['clients_h']}</h2>
<img class="logos" src="/img/clients-wall.jpg" alt="{html.escape(t['clients_h'])}: {names}" loading="lazy" width="1480" height="1250">
<p class="client-names">{names}</p>
</div></section>"""


def home(lang, posts):
    t = T[lang]
    p = PREFIX[lang]
    cta = contact_link(lang)
    cases = [x for x in posts if x.kind == "case"][:6]
    articles = [x for x in posts if x.kind != "case"][:3]
    stats = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in t["stats"])
    svc_link = {i: svc_path(lang, sid) for sid, i in HOME_CARD.items()}
    services = "".join(
        f'<div class="svc"><h3>{f"<a href={chr(34)}{svc_link[i]}{chr(34)}>{a}</a>" if i in svc_link else a}</h3><p>{b}</p></div>'
        for i, (a, b) in enumerate(t["services"]))
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t["process"])
    why = "".join(f'<div class="why"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["why"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    cases_html = (f'<div class="cards">{"".join(card(c) for c in cases)}</div>' if cases
                  else f'<p class="muted">{t["cases_empty"]}</p>')
    blog_html = ""
    if articles:
        blog_html = f"""<section class="wrap block"><div class="head"><h2>{t['blog_h']}</h2>
<a href="{p}/blog/">{t['blog_all']} →</a></div><div class="cards">{"".join(card(a) for a in articles)}</div></section>"""
    body = f"""
<section class="hero"><div class="wrap">
  <p class="kicker">{t['hero_kicker']}</p>
  <h1>{t['hero_h1']}</h1>
  <p class="lead">{t['hero_p']}</p>
  <div class="actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a><a class="btn ghost" href="{p}{t['cases_path']}">{t['hero_cta2']}</a></div>
  <div class="stats">{stats}</div>
</div></section>
<section class="wrap block" id="services"><div class="head"><h2>{t['services_h']}</h2><a href="{p}{HUB[lang]['path']}">{HUB[lang]['all']} →</a></div><div class="grid3">{services}</div></section>
<section class="wrap block" id="cases"><div class="head"><h2>{t['cases_h']}</h2>{f'<a href="{p}{t["cases_path"]}">{t["cases_all"]} →</a>' if cases else ''}</div>{cases_html}</section>
{clients_block(lang)}
<section class="wrap block"><h2>{t['why_h']}</h2><div class="grid3">{why}</div></section>
<section class="band"><div class="wrap block" id="process"><h2>{t['process_h']}</h2><ol class="steps">{steps}</ol></div></section>
{team_block(lang)}
{blog_html}
{contact_block(lang)}
{location_block(lang)}
<section class="wrap block faq"><h2>{t['faq_h']}</h2>{faq}</section>
<section class="final"><div class="wrap"><h2>{t['final_h']}</h2><p>{t['final_p']}</p><a class="btn" href="{cta}" data-lead>{t['cta']}</a></div></section>
"""
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]],
    }
    return page(lang, t["home_title"], t["home_desc"], f"{p}/", body, home_alts(), [org_schema(lang), faq_schema],
                og_image="/img/clients-wall.jpg")



# ---------- lead form landing (search ads) and privacy policy ----------

def lead_alts():
    return {l: PREFIX[l] + LEAD[l]["path"] for l in LANGS}


def privacy_alts():
    return {l: PREFIX[l] + PRIVACY[l]["path"] for l in LANGS}


# Phone check in LEAD_JS; static/agentlik/index.html has the same one. The field is prefilled with "+998 ", so a second code
# or a foreign number often lands after it. The prefilled code is dropped only when a new number clearly starts there: "+", "00",
# 998 again, or a Russian/Kazakh mobile (7 9xx, 7 7xx, 8 9xx, 8 7xx). Anything else after 998 must be exactly nine digits.
# A leading 0, or ten digits without "+", means there is no country code: an error too. The webhook gets "+" and digits.
LEAD_JS = """<script>
(function () {
  var q = new URLSearchParams(location.search), us = (q.get('utm_source') || '').toLowerCase(), src = '';
  if (us.indexOf('yandex') > -1 || q.get('yclid')) src = 'Yandex';
  else if (us.indexOf('google') > -1 || q.get('gclid') || q.get('gbraid') || q.get('wbraid')) src = 'Google';
  else if (us.indexOf('linkedin') > -1) src = 'LinkedIn';
  else if (us.indexOf('facebook') > -1) src = 'Facebook';
  var keep = {};
  if (src) keep = {source: src, utm_source: us, utm_campaign: q.get('utm_campaign') || '', utm_term: q.get('utm_term') || ''};
  try {
    if (src) localStorage.setItem('lm_src', JSON.stringify(keep));
    else keep = JSON.parse(localStorage.getItem('lm_src') || '{}') || {};
  } catch (e) {}
  document.querySelectorAll('form.lead-form').forEach(function (f) {
    var phone = f.querySelector('[name=phone]');
    phone.addEventListener('input', function () { phone.setCustomValidity(''); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = phone.value.replace(/[^\\d+]/g, ''), n;
      while (/^\\+?998(\\+\\d{11}|00\\d{10}|998\\d{8}|[78][79]\\d{9}$)/.test(v)) v = v.replace(/^\\+?998/, '');
      n = v.replace(/\\D/g, '').replace(/^00/, '').replace(/^8(?=[79]\\d{9}$)/, '7');
      if (n.length === 9 && v[0] !== '+') n = '998' + n;
      if (n.length < (v[0] === '+' ? 10 : 11) || n.length > 15 || /^(998)?0/.test(n) || (n.indexOf('998') === 0 && n.length !== 12)) {
        phone.setCustomValidity(f.dataset.phoneBad); phone.reportValidity(); return;
      }
      var d = new URLSearchParams(new FormData(f));
      d.set('phone', '+' + n);
      var need = f.querySelector('[name=need]:checked');
      if (need) d.set('niche', (d.get('niche') || '') + ' | ' + f.dataset.needLabel + ': ' + need.value);
      d.delete('need');
      d.set('source', keep.source || 'Sayt levelm.uz');
      d.set('utm_source', keep.utm_source || '');
      d.set('utm_campaign', keep.utm_campaign || '');
      d.set('utm_term', keep.utm_term || '');
      d.set('lang', f.dataset.lang);
      d.set('page', location.origin + location.pathname);
      var btn = f.querySelector('button[type=submit]');
      btn.disabled = true; f.classList.remove('failed');
      fetch(f.action, {method: 'POST', body: d}).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        f.classList.add('sent');
        try {
          if (window.ym && window.LM_YM) ym(window.LM_YM, 'reachGoal', 'lead');
          if (window.gtag && window.LM_GADS) gtag('event', 'conversion', {send_to: window.LM_GADS});
        } catch (x) {}
      }).catch(function () { f.classList.add('failed'); btn.disabled = false; });
    });
  });
  var m = document.getElementById('lead-modal');
  if (!m) return;
  function close() { m.hidden = true; document.body.classList.remove('lm-open'); }
  document.querySelectorAll('a[data-lead]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var own = document.querySelector('.lead-hero .lead-form input[name=name]');
      if (own) { own.scrollIntoView({behavior: 'smooth', block: 'center'}); own.focus(); return; }
      m.hidden = false; document.body.classList.add('lm-open');
      var first = m.querySelector('input[name=name]'); if (first) setTimeout(function () { first.focus(); }, 50);
    });
  });
  m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.lm-x')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) close(); });
})();
</script>"""


def lead_fields(lang, popup=False):
    """Form body shared by the lead page and the popup: name, phone, business + (popup) what is needed."""
    L, c = LEAD[lang], SITE["contacts"]
    tel = re.sub(r"[^\d+]", "", c["phone"])
    privacy = PREFIX[lang] + PRIVACY[lang]["path"]
    need = ""
    if popup:
        opts = "".join(f'<label class="opt"><input type="radio" name="need" value="{html.escape(o)}"{" required" if i == 0 else ""}><span>{html.escape(o)}</span></label>'
                       for i, o in enumerate(L["need_opts"]))
        need = f'<fieldset class="need"><legend>{L["need"]}</legend>{opts}</fieldset>'
    return f"""<div class="lf-fields">
      <h2>{L['form_h']}</h2>
      <p class="muted">{L['form_p']}</p>
      <label>{L['name']}<input name="name" required maxlength="80" autocomplete="name"></label>
      <label>{L['phone']}<input name="phone" type="tel" required maxlength="25" autocomplete="tel" value="+998 " inputmode="tel"></label>
      <label>{L['niche']}<input name="niche" required maxlength="200" placeholder="{html.escape(L['niche_ph'])}"></label>
      {need}
      <input class="hp" name="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">{L['send']}</button>
      <p class="consent">{L['consent'].format(privacy=privacy)}</p>
      <p class="lf-err">{L['err']} <a href="tel:{tel}">{html.escape(c['phone'])}</a> · <a href="{tg_url()}" target="_blank" rel="noopener">@{c['telegram'].lstrip('@')}</a></p>
    </div>
    <div class="lf-ok"><h2>{L['ok_h']}</h2><p>{L['ok_p']}</p></div>"""


def lead_modal(lang):
    L = LEAD[lang]
    return f"""<div class="lm-modal" id="lead-modal" hidden role="dialog" aria-modal="true" aria-label="{html.escape(L['form_h'])}">
  <form class="lead-form lm-box" action="{SITE['lead_webhook']}" method="post" data-lang="{lang}" data-phone-bad="{html.escape(L['phone_bad'])}" data-need-label="{html.escape(L['need'])}">
    <button class="lm-x" type="button" aria-label="×">×</button>
    {lead_fields(lang, popup=True)}
  </form>
</div>
{LEAD_JS}"""


def lead_page(lang):
    t, L = T[lang], LEAD[lang]
    c = SITE["contacts"]
    tel = re.sub(r"[^\d+]", "", c["phone"])
    privacy = PREFIX[lang] + PRIVACY[lang]["path"]
    points = "".join(f"<li>{html.escape(x)}</li>" for x in L["points"])
    steps = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["process"])
    why = "".join(f'<div class="why"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["why"])
    body = f"""
<section class="hero lead-hero"><div class="wrap">
  <div class="lead-copy">
    <p class="kicker">{L['kicker']}</p>
    <h1>{L['h1']}</h1>
    <p class="lead">{L['p']}</p>
    <ul class="ticks">{points}</ul>
  </div>
  <form id="lead-form" class="lead-form" action="{SITE['lead_webhook']}" method="post" data-lang="{lang}" data-phone-bad="{html.escape(L['phone_bad'])}" data-need-label="{html.escape(L['need'])}">
    {lead_fields(lang)}
  </form>
</div></section>
<section class="band"><div class="wrap block"><h2>{L['steps_h']}</h2><ol class="steps">{steps}</ol></div></section>
<section class="wrap block"><h2>{t['why_h']}</h2><div class="grid3">{why}</div></section>
{clients_block(lang)}
"""
    return page(lang, L["title"], L["desc"], PREFIX[lang] + L["path"], body, lead_alts(), [org_schema(lang)],
                og_image="/img/clients-wall.jpg")


def privacy_page(lang):
    P = PRIVACY[lang]
    c = SITE["contacts"]
    fill = dict(legal=html.escape(SITE.get("legal_name", SITE["name"])), address=html.escape(T[lang]["address"]),
                phone=html.escape(c["phone"]), tg=c["telegram"].lstrip("@"))
    secs = "".join(f"<h2>{a}</h2><p>{b.format(**fill)}</p>" for a, b in P["sections"])
    body = f"""<section class="wrap block page-head privacy"><h1>{P['h1']}</h1><p class="muted">{P['updated']}</p>{secs}</section>"""
    return page(lang, P["title"], P["desc"], PREFIX[lang] + P["path"], body, privacy_alts())


# ---------- service pages (commercial queries) ----------

SVC = {x["id"]: x for x in SERVICES}


def svc_path(lang, sid):
    return PREFIX[lang] + SVC[sid][lang]["path"]


def svc_alts(sid):
    return {l: svc_path(l, sid) for l in LANGS}


def hub_alts():
    return {l: PREFIX[l] + HUB[l]["path"] for l in LANGS}


def faq_schema(pairs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}


def svc_fill(text, lang, by_key):
    def post(m):
        if m.group(1) not in by_key:
            raise ValueError(f"services.py: no post with key {m.group(1)} in {lang}")
        return by_key[m.group(1)].path
    text = re.sub(r"\{a:([\w-]+)\}", post, text)
    text = re.sub(r"\{svc:([\w-]+)\}", lambda m: svc_path(lang, m.group(1)), text)
    return text.replace("{lead}", contact_link(lang))


def svc_tail(lang, faq, faq_h):
    t = T[lang]
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t["process"])
    why = "".join(f'<div class="why"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["why"])
    faq_html = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)
    return f"""<section class="band"><div class="wrap block"><h2>{t['process_h']}</h2><ol class="steps">{steps}</ol></div></section>
<section class="wrap block"><h2>{t['why_h']}</h2><div class="grid3">{why}</div></section>
<section class="wrap block faq"><h2>{faq_h}</h2>{faq_html}</section>
<section class="final"><div class="wrap"><h2>{t['final_h']}</h2><p>{t['final_p']}</p><a class="btn" href="{contact_link(lang)}" data-lead>{t['cta']}</a></div></section>"""


def service_page(lang, sid, by_key):
    t, H, s, x = T[lang], HUB[lang], SVC[sid], SVC[sid][lang]
    p, cta, path = PREFIX[lang], contact_link(lang), svc_path(lang, sid)
    ticks = "".join(f"<li>{html.escape(i)}</li>" for i in x["ticks"])
    incl = "".join(f'<div class="svc"><h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for a, b in x["incl"])
    body_html, _ = markdown(svc_fill(x["body"], lang, by_key))
    cases = [by_key[k] for k in s["cases"] if k in by_key]
    arts = [by_key[k] for k in s["articles"] if k in by_key]
    body = f"""
<section class="hero"><div class="wrap">
  <p class="kicker">{x['kicker']}</p>
  <h1>{html.escape(x['h1'])}</h1>
  <p class="lead">{html.escape(x['lead'])}</p>
  <ul class="ticks">{ticks}</ul>
  <div class="actions svc-actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a><a class="btn ghost" href="{p}{H['path']}">{H['all']}</a></div>
</div></section>
<section class="wrap block"><p class="crumbs"><a href="{p}/">{SITE['name']}</a> / <a href="{p}{H['path']}">{H['crumb']}</a></p>
<h2>{x['incl_h']}</h2><div class="grid3">{incl}</div></section>
<section class="wrap block svc-text"><div class="prose">{body_html}</div></section>
{f'<section class="wrap block"><div class="head"><h2>{H["cases_h"]}</h2><a href="{p}{t["cases_path"]}">{t["cases_all"]} →</a></div><div class="cards">{"".join(card(c) for c in cases)}</div></section>' if cases else ''}
{svc_tail(lang, x['faq'], H['faq_h'])}
{f'<section class="wrap block"><h2>{H["articles_h"]}</h2><div class="cards">{"".join(card(a) for a in arts)}</div></section>' if arts else ''}
"""
    service = {"@context": "https://schema.org", "@type": "Service", "name": x["h1"], "serviceType": x["name"],
               "description": x["desc"], "url": BASE + path, "areaServed": {"@type": "City", "name": "Tashkent"},
               "provider": {"@type": "ProfessionalService", "name": SITE["name"], "url": BASE + p + "/",
                            "telephone": SITE["contacts"].get("phone", ""), "logo": BASE + "/logo.png"}}
    crumbs = crumbs_schema([(SITE["name"], p + "/"), (H["crumb"], p + H["path"]), (x["name"], path)])
    return page(lang, x["title"], x["desc"], path, body, svc_alts(sid), [service, faq_schema(x["faq"]), crumbs],
                og_image="/img/clients-wall.jpg")


def services_hub(lang, by_key):
    t, H = T[lang], HUB[lang]
    p, cta = PREFIX[lang], contact_link(lang)
    cards = "".join(
        f'<div class="svc"><h3><a href="{svc_path(lang, s["id"])}">{html.escape(s[lang]["name"])}</a></h3>'
        f'<p>{html.escape(s[lang]["card"])}</p><p class="svc-more"><a href="{svc_path(lang, s["id"])}">{H["more"]} →</a></p></div>'
        for s in SERVICES)
    linked = set(HOME_CARD.values())
    cards += "".join(f'<div class="svc"><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t["services"]) if i not in linked)
    cases = [by_key[k] for k in ("keys-teh", "keys-icomfort", "keys-chorsu-gold") if k in by_key]
    body = f"""
<section class="hero"><div class="wrap">
  <p class="kicker">{H['kicker']}</p>
  <h1>{html.escape(H['h1'])}</h1>
  <p class="lead">{html.escape(H['lead'])}</p>
  <div class="actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a><a class="btn ghost" href="{p}{t['cases_path']}">{t['hero_cta2']}</a></div>
</div></section>
<section class="wrap block"><h2>{H['list_h']}</h2><div class="grid3">{cards}</div></section>
{f'<section class="wrap block"><div class="head"><h2>{H["cases_h"]}</h2><a href="{p}{t["cases_path"]}">{t["cases_all"]} →</a></div><div class="cards">{"".join(card(c) for c in cases)}</div></section>' if cases else ''}
{clients_block(lang)}
{svc_tail(lang, t['faq'], t['faq_h'])}
"""
    crumbs = crumbs_schema([(SITE["name"], p + "/"), (H["crumb"], p + H["path"])])
    return page(lang, H["title"], H["desc"], p + H["path"], body, hub_alts(), [org_schema(lang), faq_schema(t["faq"]), crumbs],
                og_image="/img/clients-wall.jpg")


def rubric_path(lang, slug):
    return f"{PREFIX[lang]}/rubric/{slug}/"


def rubric_nav(lang, posts, current=""):
    t = T[lang]
    used = {x.rubric for x in posts if x.kind != "case"}
    links = [f'<a class="chip{" on" if not current else ""}" href="{PREFIX[lang]}/blog/">{t["rubric_all"]}</a>']
    links += [f'<a class="chip{" on" if r == current else ""}" href="{rubric_path(lang, r)}">{names[lang]}</a>'
              for r, names in RUBRICS if r in used]
    return f'<nav class="chips" aria-label="{t["rubrics_h"]}">{"".join(links)}</nav>'


def listing(lang, posts, kind, rubric=""):
    t = T[lang]
    p = PREFIX[lang]
    chips = ""
    if kind == "case":
        items = [x for x in posts if x.kind == "case"]
        title, desc, h = t["cases_title"], t["cases_desc"], t["cases_h"]
        path = p + t["cases_path"]
        alts = {l: PREFIX[l] + T[l]["cases_path"] for l in LANGS}
    elif rubric:
        items = [x for x in posts if x.kind != "case" and x.rubric == rubric]
        h = RUBRIC_NAMES[rubric][lang]
        title, desc = f"{h} — {SITE['name']}", f"{h}: {t['blog_desc']}"
        path = rubric_path(lang, rubric)
        alts = {l: rubric_path(l, rubric) for l in LANGS}
        chips = rubric_nav(lang, posts, rubric)
    else:
        items = [x for x in posts if x.kind != "case"]
        title, desc, h = t["blog_title"], t["blog_desc"], t["nav_blog"]
        path = f"{p}/blog/"
        alts = {l: f"{PREFIX[l]}/blog/" for l in LANGS}
        chips = rubric_nav(lang, posts)
    inner = f'<div class="cards">{"".join(card(x) for x in items)}</div>' if items else f'<p class="muted">{t["cases_empty"]}</p>'
    body = f'<section class="wrap block page-head"><h1>{h}</h1><p class="lead">{desc}</p>{chips}{inner}</section>'
    return page(lang, title, desc, path, body, alts)


def post_alts(post, by_key):
    return {l: by_key[l][post.key].path for l in LANGS if post.key in by_key[l]}


def article(post, by_key, posts):
    t = T[post.lang]
    cta = contact_link(post.lang)
    same_kind = [x for x in posts if x.kind == post.kind and x.slug != post.slug]
    related = [x for x in same_kind if set(x.tags) & set(post.tags)][:3]
    if len(related) < 3:
        related += [x for x in same_kind if x not in related][: 3 - len(related)]
    toc = ""
    if len(post.toc) >= 3:
        toc = '<nav class="toc"><ol>' + "".join(f'<li><a href="#{i}">{html.escape(x)}</a></li>' for i, x in post.toc) + "</ol></nav>"
    updated = f" · ✎ {fmt_date(post.updated, post.lang)}" if post.updated else ""
    section = (f'<a href="{PREFIX[post.lang]}{t["cases_path"]}">{t["nav_cases"]}</a>' if post.kind == "case"
               else f'<a href="{PREFIX[post.lang]}/blog/">{t["nav_blog"]}</a> / <a href="{rubric_path(post.lang, post.rubric)}">{RUBRIC_NAMES[post.rubric][post.lang]}</a>')
    body = f"""
<article class="wrap post">
  <p class="crumbs"><a href="{PREFIX[post.lang]}/">{SITE['name']}</a> / {section}</p>
  <h1>{html.escape(post.title)}</h1>
  <p class="meta">{fmt_date(post.date, post.lang)}{updated} · {post.minutes} {t['min_read']}</p>
  <img class="cover" src="{post.cover}" alt="{html.escape(post.title)}" width="1200" height="630">
  {toc}
  <div class="prose">{post.body}</div>
  <aside class="post-cta"><h2>{t['post_cta_h']}</h2><p>{t['post_cta_p']}</p><a class="btn" href="{cta}" data-lead>{t['cta']}</a></aside>
</article>
{f'<section class="wrap block"><h2>{t["related"]}</h2><div class="cards">{"".join(card(r) for r in related)}</div></section>' if related else ''}
"""
    schema = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": post.title,
        "description": post.description,
        "image": BASE + post.cover,
        "datePublished": post.date.isoformat(),
        "dateModified": (post.updated or post.date).isoformat(),
        "inLanguage": post.lang,
        "mainEntityOfPage": BASE + post.path,
        "author": {"@type": "Organization", "name": SITE["name"], "url": BASE + "/"},
        "publisher": {"@type": "Organization", "name": SITE["name"], "url": BASE + "/"},
    }
    og = post.image if post.image.endswith((".jpg", ".jpeg", ".png")) else ""
    return page(post.lang, f"{post.title} — {SITE['name']}", post.description, post.path, body,
                post_alts(post, by_key), [schema], "article", og)


def cover_svg(post):
    """Branded cover for posts without a photo: title on the agency's navy-to-blue background."""
    words, lines, line = post.title.split(), [], ""
    for w in words:
        if len(line) + len(w) + 1 > 26 and line:
            lines.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    lines.append(line)
    if len(lines) > 4:
        lines = lines[:4]
        lines[-1] = lines[-1].rstrip(".,:;") + "…"
    label = (T[post.lang]["case_label"] if post.kind == "case" else T[post.lang]["article_label"]).upper()
    size = 64 if len(lines) <= 3 else 56
    y0 = 330 - (len(lines) - 1) * size * 0.6
    text = "".join(
        f'<text x="80" y="{y0 + i * size * 1.18:.0f}" font-size="{size}" font-weight="800" fill="#fff">{html.escape(l)}</text>'
        for i, l in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0c2549"/><stop offset=".55" stop-color="#174c7f"/><stop offset="1" stop-color="#2a74c9"/></linearGradient></defs>
<rect width="1200" height="630" fill="url(#g)"/>
<circle cx="1080" cy="120" r="260" fill="#62a7d5" opacity=".22"/>
<rect x="80" y="80" width="90" height="8" rx="4" fill="#62a7d5"/>
<text x="80" y="140" font-size="26" font-weight="700" letter-spacing="6" fill="#9dd1f5" font-family="Manrope, Arial, Helvetica, sans-serif">{label}</text>
<g font-family="Manrope, Arial, Helvetica, sans-serif">{text}</g>
<path transform="translate(80 521) scale(.19)" fill="#fff" fill-rule="evenodd" d="{LOGO_PATH}"/>
<text x="252" y="566" font-size="20" font-weight="700" letter-spacing="5" fill="#9dd1f5" font-family="Manrope, Arial, Helvetica, sans-serif">MARKETING</text>
</svg>"""


def rss(lang, posts):
    p = PREFIX[lang]
    items = "".join(
        f"<item><title>{html.escape(x.title)}</title><link>{BASE}{x.path}</link><guid>{BASE}{x.path}</guid>"
        f"<pubDate>{datetime.combine(x.date, datetime.min.time()).strftime('%a, %d %b %Y 09:00:00 +0500')}</pubDate>"
        f"<description>{html.escape(x.description)}</description></item>"
        for x in posts[:30]
    )
    return (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{SITE["name"]}</title>'
            f"<link>{BASE}{p}/</link><description>{html.escape(T[lang]['blog_desc'])}</description>"
            f"<language>{lang}</language>{items}</channel></rss>")


def sitemap(posts, by_key):
    groups = [
        (home_alts(), None),
        ({l: f"{PREFIX[l]}/blog/" for l in LANGS}, None),
        ({l: PREFIX[l] + T[l]["cases_path"] for l in LANGS}, None),
        (lead_alts(), None),
        (privacy_alts(), None),
        (hub_alts(), None),
        *[(svc_alts(x["id"]), None) for x in SERVICES],
    ]
    used = set.intersection(*({x.rubric for x in posts[l] if x.kind != "case"} for l in LANGS))
    groups += [({l: rubric_path(l, r) for l in LANGS}, None) for r, _ in RUBRICS if r in used]
    for lang in LANGS:
        for x in posts[lang]:
            groups.append(({**post_alts(x, by_key), "_self": x.path}, x.updated or x.date))
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for alts, last in groups:
        own = [alts.pop("_self")] if "_self" in alts else list(alts.values())
        for loc in own:
            out.append(f"<url><loc>{BASE}{loc}</loc>")
            if last:
                out.append(f"<lastmod>{last.isoformat()}</lastmod>")
            if len(alts) > 1:
                for l, pth in alts.items():
                    out.append(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{pth}"/>')
            out.append("</url>")
    out.append("</urlset>")
    return "\n".join(out)


def write(rel, text):
    f = DIST / rel.lstrip("/")
    if rel.endswith("/"):
        f = f / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    if ROOT_PATH and f.suffix == ".html":
        text = re.sub(r'(href|src)="/(?!/)', rf'\1="{ROOT_PATH}/', text)
    f.write_text(text, encoding="utf-8")


def main():
    try:
        posts = load_posts()
    except ValueError as e:
        sys.exit(f"BUILD FAILED: {e}")
    by_key = {lang: {p.key: p for p in posts[lang]} for lang in LANGS}
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "static", DIST)
    (DIST / ".nojekyll").write_text("")
    host = re.sub(r"^https?://", "", BASE).split("/")[0]
    if not host.endswith(".github.io"):
        # GitHub Pages reads the custom domain from this file.
        (DIST / "CNAME").write_text(host + "\n")
    for lang in LANGS:
        p = PREFIX[lang]
        write(f"{p}/", home(lang, posts[lang]))
        write(f"{p}/blog/", listing(lang, posts[lang], "article"))
        for r in sorted({x.rubric for x in posts[lang] if x.kind != "case"}):
            write(rubric_path(lang, r), listing(lang, posts[lang], "article", r))
        write(f"{p}{T[lang]['cases_path']}", listing(lang, posts[lang], "case"))
        write(f"{p}/rss.xml", rss(lang, posts[lang]))
        write(p + LEAD[lang]["path"], lead_page(lang))
        write(p + PRIVACY[lang]["path"], privacy_page(lang))
        write(p + HUB[lang]["path"], services_hub(lang, by_key[lang]))
        for sv in SERVICES:
            write(svc_path(lang, sv["id"]), service_page(lang, sv["id"], by_key[lang]))
        for x in posts[lang]:
            write(x.path, article(x, by_key, posts[lang]))
            if not x.image:
                write(f"/covers/{x.lang}-{x.slug}.svg", cover_svg(x))
    write("/sitemap.xml", sitemap(posts, by_key))
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    nf = f'<section class="wrap block page-head"><h1>404</h1><p class="lead">{T["uz"]["notfound"]} · {T["ru"]["notfound"]} · {T["en"]["notfound"]}</p><a class="btn" href="/">{T["uz"]["home"]}</a></section>'
    write("/404.html", page("uz", "404 — " + SITE["name"], T["uz"]["notfound"], "/404.html", nf, {}))
    keys = {lang: set(by_key[lang]) for lang in LANGS}
    every = set().union(*keys.values())
    missing = [f"{k} (no {', '.join(l for l in LANGS if k not in keys[l])})" for k in sorted(every) if any(k not in keys[l] for l in LANGS)]
    print("OK: " + ", ".join(f"{len(posts[l])} {l}" for l in LANGS) + f" posts -> {DIST}")
    if missing:
        print("WARNING: posts missing a language version: " + "; ".join(missing))


if __name__ == "__main__":
    main()
