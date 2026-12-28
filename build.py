#!/usr/bin/env python3
"""Level Marketing static site builder.

Reads site.json, i18n.py and content/<lang>/blog/*.md and writes the finished site to docs/.
Standard library only:
    python3 build.py
"""
import hashlib
import html
import json
import re
import shutil
import sys
from datetime import date, datetime
from functools import lru_cache
from pathlib import Path

from i18n import CLIENTS, LANG_NAMES, LANG_SHORT, LANGS, LEAD, PREFIX, PRIVACY, RUBRICS, T, TEAM
import photos
import tools_text as tools
import related
import reviews
import topics
import cases_data
import niches
import proof
import useful
from services import HOME_CARD, HUB, SERVICES
import offers
from ui import COMPANY, EDITORIAL, TOPIC_ORDER, TOPIC_SHORT, TOPIC_SVC, TOPIC_TEXT, UI

RUBRIC_NAMES = dict(RUBRICS)

ROOT = Path(__file__).resolve().parent
# GitHub Pages serves the folder docs/ from the main branch, so the built site is committed.
DIST = ROOT / "docs"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
BASE = SITE["url"].rstrip("/")
# Sub-path the site lives under (e.g. /level-marketing-site on github.io); empty on a custom domain.
ROOT_PATH = re.sub(r"^https?://[^/]+", "", BASE)
PER_PAGE = 24      # articles on one page of a topic


def asset_version(data):
    """Short fingerprint of a file, so browsers fetch the new one after every change."""
    return hashlib.md5(data).hexdigest()[:8]


CSS_VERSION = asset_version((ROOT / "static" / "style.css").read_bytes())
# Own pictures (cases, illustrations) that have small copies next to them: {"/img/x.jpg": [width, height]}
OWN_PICS = json.loads((ROOT / "static" / "p" / "own.json").read_text(encoding="utf-8")) if (ROOT / "static" / "p" / "own.json").exists() else {}

# ---------- markdown ----------

def nb(text):
    """«18 661», «$600 000»: the parts of one number stay on one line. Code is left as it is."""
    return re.sub(r"`[^`]*`|(?<=\d) (?=\d{3}(?!\d))", lambda m: "\u00a0" if m.group(0) == " " else m.group(0), text)


def inline(text):
    text = html.escape(nb(text), quote=False)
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
            t = "<div class=\"table\" tabindex=\"0\"><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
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
        for src in re.findall(r'<figure class="illus"><img src="(/[^"]+)"', self.body):
            if not (ROOT / "static" / src.lstrip("/")).exists():
                raise ValueError(f"{path}: picture {src} not found in static/")
        self.photo = meta.get("photo", "")
        self.topic = meta.get("topic", "")
        # Set in main(): the pictures of the article, best first, and the articles shown under it.
        self.pics, self.next, self.near = [], [], []
        # An article with its own illustrations opens with the first of them.
        self.own = self.image
        if not self.own:
            m2 = re.search(r'<figure class="illus"><img src="([^"]+)" alt="([^"]*)"[^>]*></figure>\n?', self.body)
            if m2:
                self.own, self.own_alt = m2.group(1), html.unescape(m2.group(2))
                self.body = self.body.replace(m2.group(0), "", 1)
        self.words = words = len(re.sub(r"<[^>]+>", " ", self.body).split())
        self.minutes = max(1, round(words / 200))

    @property
    def path(self):
        return f"{PREFIX[self.lang]}/blog/{self.slug}/"

    @property
    def label(self):
        """Topic (or «case») shown above a title."""
        return T[self.lang]["case_label"] if self.kind == "case" else topic_short(self.topic, self.lang)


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
        posts[lang] = sorted(items, key=lambda p: (p.date, p.weight, p.key), reverse=True)      # the same order in all languages
    return posts


# ---------- templates ----------

def fmt_date(d, lang):
    if lang == "uz":
        return f"{d.day}-{T[lang]['months'][d.month - 1]} {d.year}"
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


def topic_name(tid, lang):
    return topics.BY_ID[tid][3][lang]


def topic_short(tid, lang):
    return TOPIC_SHORT.get(tid, {}).get(lang) or topic_name(tid, lang)


TOPIC_ROOT = {"uz": "/mavzu/", "ru": "/tema/", "en": "/topic/"}
INDEX_SLUG = {"uz": "hammasi", "ru": "vse", "en": "all"}


def topic_path(lang, tid, n=1):
    return PREFIX[lang] + TOPIC_ROOT[lang] + topics.BY_ID[tid][2][lang] + "/" + (f"{n}/" if n > 1 else "")


def index_path(lang, tid):
    return topic_path(lang, tid) + INDEX_SLUG[lang] + "/"


def company_alts():
    return {l: PREFIX[l] + COMPANY[l]["path"] for l in LANGS}


def editorial_alts():
    return {l: PREFIX[l] + EDITORIAL[l]["path"] for l in LANGS}


def full_title(title):
    """The company name goes into the title only when the whole line still fits into a search result."""
    long = f"{title} — {SITE['name']}"
    return long if len(long) <= 62 else title


# ---------- pictures ----------

class Pic:
    """One picture in three sizes: big (1280, for sharing and search), middle (800) and small (400)."""
    def __init__(self, src, small="", middle="", size=(1280, 720), alt=""):
        self.src, self.small, self.middle, self.size, self.alt = src, small, middle, size, alt

    def card(self, lead=False, first=False):
        """first: the first card of a list is as wide as the screen of a phone."""
        w, h = self.size
        lazy = ' fetchpriority="high"' if lead else ' loading="lazy" decoding="async"'
        if not self.small:
            return f'<img src="{self.src}" alt="" width="{w}" height="{h}"{lazy}>'
        sizes = "(max-width:700px) 92vw, 620px" if lead else f"(max-width:700px) {'62vw' if first else '116px'}, (max-width:1000px) 45vw, 350px"
        return f'<img src="{self.small}" srcset="{self.small} 400w, {self.middle} 800w" sizes="{sizes}" alt="" width="400" height="{round(400 * h / w)}"{lazy}>'

    def big(self, lead=False, alt=None):
        w, h = self.size
        a = html.escape(self.alt if alt is None else alt)
        lazy = ' fetchpriority="high"' if lead else ' loading="lazy" decoding="async"'
        if not self.small:
            return f'<img src="{self.src}" alt="{a}" width="{w}" height="{h}"{lazy}>'
        # 62vw instead of 100vw: a phone screen has 3 dots per pixel, twice the width is already sharp and loads much faster
        return (f'<img src="{self.src}" srcset="{self.small} 400w, {self.middle} 800w, {self.src} {w}w" sizes="(max-width:700px) 62vw, 700px" '
                f'alt="{a}" width="{w}" height="{h}"{lazy}>')


@lru_cache(None)
def has_copies(stem):
    return all((ROOT / "static" / (stem + x).lstrip("/")).exists() for x in ("-s.webp", "-m.webp"))


def own_pic(src, alt=""):
    stem = re.sub(r"\.\w+$", "", src)
    if src in OWN_PICS and has_copies(stem):
        return Pic(src, stem + "-s.webp", stem + "-m.webp", OWN_PICS[src], alt)
    return Pic(src, size=(1200, 675), alt=alt)


def pool_pic(pid, lang):
    if photos.POOL[pid].get("src"):      # one of our own 3D illustrations, general enough for other articles
        return own_pic(photos.POOL[pid]["src"], photos.POOL[pid].get(lang, ""))
    return Pic(f"/p/{pid}.jpg", f"/p/{pid}-s.webp", f"/p/{pid}-m.webp", (1280, 720), photos.POOL[pid].get(lang, ""))


# ---------- page frame ----------

ICON_SEARCH = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.2 16.2 21 21"/></svg>'
ICON_CALL = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M5 3.5h4l1.6 4.6-2.3 1.7a13 13 0 0 0 5.9 5.9l1.7-2.3 4.6 1.6v4a1.8 1.8 0 0 1-2 1.8A17 17 0 0 1 3.200 5.500a1.8 1.8 0 0 1 1.8-2Z"/></svg>'
ICON_TG = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M21 4 3 11.200l6 2.100L11.300 20l3.200-4 4.500 3.300L21 4ZM9 13.300 16.500 8"/></svg>'
ICON_PLAY = '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M8 5.200v13.600L19 12 8 5.200Z"/></svg>'
ICON_MIC = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.500 11.500a6.500 6.500 0 0 0 13 0M12 18v3"/></svg>'
FOOT_TOPICS = TOPIC_ORDER[:10]
_JS_VERSION = {}


def page(lang, title, desc, path, body, alts=None, schema=None, og_type="website", og_image=None, head="", hreflang=True, robots="", ads=False):
    """og_image: a Pic. hreflang=False: the language switch works, but search engines get no language pairs (pages 2, 3… of a list)."""
    t, u = T[lang], UI[lang]
    alts = alts if alts is not None else home_alts()
    links = ""
    if alts and hreflang:
        links = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">' for l, p in alts.items())
        if "uz" in alts:
            links += f'<link rel="alternate" hreflang="x-default" href="{BASE}{alts["uz"]}">'
    og_image = og_image or SHARE_PIC
    schema_tag = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    p = PREFIX[lang]
    cta = contact_link(lang)
    langs = "".join(
        f'<a class="lang{" on" if l == lang else ""}" href="{(alts or {}).get(l, PREFIX[l] + "/")}" hreflang="{l}" title="{LANG_NAMES[l]}">{LANG_SHORT[l]}</a>'
        for l in LANGS
    )
    og = ""
    if og_image:
        w, h = og_image.size
        og = (f'<meta property="og:image" content="{BASE}{og_image.src}">\n<meta property="og:image:width" content="{w}">\n<meta property="og:image:height" content="{h}">'
              + (f'\n<meta property="og:image:alt" content="{html.escape(og_image.alt)}">' if og_image.alt else ""))
    fonts = "".join(f'<link rel="preload" href="/fonts/{f}" as="font" type="font/woff2" crossorigin>'
                    for f in (("manrope-cyr.woff2", "manrope-latin.woff2") if lang == "ru" else ("manrope-latin.woff2",)))
    foot_topics = "".join(f'<a href="{topic_path(lang, x)}">{topic_short(x, lang)}</a>' for x in FOOT_TOPICS)
    company = "".join(f'<a href="{p}{a}">{b}</a>' for a, b in (
        (HUB[lang]["path"], t["nav_services"]), (niches.HUB[lang]["path"], niches.HUB[lang]["nav"]), (t["cases_path"], t["nav_cases"]), (reviews.PAGE[lang]["path"], reviews.PAGE[lang]["nav"]),
        ("/#team", t["nav_team"]), ("/blog/", t["nav_blog"]), (useful.PAGE[lang]["path"], useful.PAGE[lang]["nav"]), (tools.CALC[lang]["path"], tools.CALC[lang]["nav"]), (tools.GLOSSARY[lang]["path"], tools.GLOSSARY[lang]["nav"]), (COMPANY[lang]["path"], u["company_link"]), (EDITORIAL[lang]["path"], u["editorial_link"]), (PRIVACY[lang]["path"], PRIVACY[lang]["link"])))
    return f"""<!doctype html>
<html lang="{t['html_lang']}"{' data-ads' if ads else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{path}">
{links}
<meta name="robots" content="{robots or 'max-image-preview:large, max-snippet:-1'}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:locale" content="{t['og_locale']}">
{og}
<meta name="twitter:card" content="{'summary_large_image' if og_image else 'summary'}">
<meta name="theme-color" content="#0c2549">
{head}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="{SITE['name']}" href="{p}/rss.xml">
{fonts}
<link rel="stylesheet" href="/style.css?v={CSS_VERSION}">
<script src="/js/{lang}.js?v={_JS_VERSION[lang]}" defer></script>
{schema_tag}
</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
<header class="top"><div class="wrap nav">
  <a class="logo" href="{p}/" aria-label="{SITE['name']}"><img class="mark" src="/logo.svg" alt="" width="95" height="28"><span class="tag">marketing</span></a>
  <nav id="menu">
    <a href="{p}{HUB[lang]['path']}">{t['nav_services']}</a>
    <a class="m-only" href="{p}{niches.HUB[lang]['path']}">{niches.HUB[lang]['nav']}</a>
    <a href="{p}{t['cases_path']}">{t['nav_cases']}</a>
    <a href="{p}{reviews.PAGE[lang]['path']}">{reviews.PAGE[lang]['nav']}</a>
    <a href="{p}/blog/">{t['nav_blog']}</a>
    <a href="{p}{COMPANY[lang]['path']}">{u['company_link']}</a>
    <a href="{p}/#contact">{t['nav_contact']}</a>
    <a class="btn small" href="{cta}" data-lead>{t['cta']}</a>
  </nav>
  <div class="langs">{langs}</div>
  <a class="sbtn" href="{p}/blog/#search" data-search aria-label="{u['search']}">{ICON_SEARCH}</a>
  <button class="burger" type="button" aria-label="{t['menu']}" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="f-brand">
    <a class="logo" href="{p}/" aria-label="{SITE['name']}"><img class="mark" src="/logo.svg" alt="" width="95" height="28" loading="lazy"><span class="tag">marketing</span></a>
    <p>{t['footer']}</p>
    <p>{t['address']}</p>
  </div>
  <nav class="f-col" aria-label="{u['foot_topics']}"><b>{u['foot_topics']}</b>{foot_topics}</nav>
  <nav class="f-col" aria-label="{u['foot_company']}"><b>{u['foot_company']}</b>{company}</nav>
  <div class="f-col"><b>{u['foot_contacts']}</b>{footer_contacts(lang)}</div>
  <p class="copy">© {date.today().year} {COMPANY[lang]['short']} · {u['stir']}: {SITE['stir'].replace(" ", chr(160))} · {u['legal_addr']}: {html.escape(dict(COMPANY[lang]['rows'])[u['legal_addr']])}</p>
</div></footer>
</body>
</html>
"""


APP_JS = r"""(function () {
  'use strict';
  var D = document, U = __UI__;
  /* Google tag: conversions work at once, the heavy script itself waits until the reader does something */
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date()); gtag('config', U.gads); window.LM_GADS = U.lead;
  var tagged = false;
  function loadTag() {
    if (tagged || !U.gads) return; tagged = true;
    var s = D.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + U.gads; D.head.appendChild(s);
  }
  if (D.documentElement.hasAttribute('data-ads') || /[?&](gclid|gbraid|wbraid|gad_source|gad_campaignid|utm_source)=/.test(location.search)) loadTag();
  else {
    ['pointerdown', 'keydown', 'touchstart'].forEach(function (e) { addEventListener(e, loadTag, {once: true, passive: true}); });
    var later = function () { setTimeout(loadTag, 5000); };
    if (D.readyState === 'complete') later(); else addEventListener('load', later);
  }
  D.body.insertAdjacentHTML('beforeend', U.modal + U.bar);
  /* the bar with three ways to reach us: on a phone, after the first screen, and only while no other button or form is in sight */
  var bar = D.querySelector('.mbar'), near = new Set(), tick = false;
  if (bar && window.IntersectionObserver) {
    var place = function () { tick = false; bar.classList.toggle('on', scrollY > innerHeight * .8 && !near.size); };
    var io = new IntersectionObserver(function (list) { list.forEach(function (e) { near[e.isIntersecting ? 'add' : 'delete'](e.target); }); place(); });
    D.querySelectorAll('.lead-hero, .final, .foot, .post-cta, .c-out, #contact, .nbox, .vrow, main .btn').forEach(function (e) { io.observe(e); });
    addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(place); } }, {passive: true});
  }
})();
"""

APP_JS_2 = r"""(function () {
  'use strict';
  var D = document, U = __UI__;
  /* menu */
  var burger = D.querySelector('.burger');
  function shut() { D.body.classList.remove('menu-open'); if (burger) burger.setAttribute('aria-expanded', false); }
  if (burger) {
    burger.addEventListener('click', function () { this.setAttribute('aria-expanded', D.body.classList.toggle('menu-open')); });
    D.querySelectorAll('#menu a').forEach(function (a) { a.addEventListener('click', shut); });
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && D.body.classList.contains('menu-open')) { shut(); burger.focus(); } });
  }
  /* pages open faster: the browser fetches a page when the reader is about to open it */
  if (window.HTMLScriptElement && HTMLScriptElement.supports && HTMLScriptElement.supports('speculationrules')) {
    var r = D.createElement('script'); r.type = 'speculationrules';
    r.textContent = JSON.stringify({prefetch: [{where: {and: [{href_matches: '/*'}, {not: {href_matches: '/*.(jpg|xml|json|mp4)'}}]}, eagerness: 'moderate'}]});
    D.head.appendChild(r);
  }
  /* search: the list of titles is loaded only when somebody searches */
  var index = null, loading = null;
  var CYR = {'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ж':'j','з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'x','ц':'s','ч':'ch','ш':'sh','щ':'sh','ы':'i','ъ':'','ь':'','э':'e','ю':'yu','я':'ya','ё':'yo','ў':'o','қ':'q','ғ':'g','ҳ':'h'};
  function lat(x) { return D.documentElement.lang === 'uz' ? x.toLowerCase().replace(/[а-яёўқғҳ]/g, function (c) { return CYR[c] || ''; }) : x; }
  function norm(x) { x = lat(x); return x.toLowerCase().replace(/ё/g, 'е').replace(/[‘’ʻʼ'`]/g, '').replace(/ў/g, 'о').replace(/[^a-zа-я0-9ғқҳ]+/g, ' ').trim(); }
  function load() {
    if (!loading) loading = fetch(U.index).then(function (r) { return r.json(); }).then(function (j) {
      index = j.map(function (x) { var n = norm(x[0]); return {t: x[0], s: x[1], c: x[2], m: x[3] || 0, n: ' ' + n + ' ', k: ' ' + n + ' ' + x[1].replace(/-/g, ' ')}; });
    }).catch(function () { loading = null; });
    return loading;
  }
  function find(q, limit) {
    var words = norm(q).split(' ').filter(Boolean);
    if (!words.length || !index) return [];
    function run(ws, less) {
      var out = [];
      index.forEach(function (x) {
        var score = 0;
        for (var i = 0; i < ws.length; i++) {
          var at = x.k.indexOf(' ' + ws[i]);
          if (at < 0) return;
          score += (x.n.indexOf(' ' + ws[i] + ' ') >= 0 ? 6 : 3) + (at < 2 ? 5 : at < 24 ? 2 : 0);
        }
        out.push([score - x.t.length / 60 + x.m * 5 - less, x]);
      });
      return out;
    }
    /* the words as typed and without their endings; the main articles of a topic (m) go first */
    var seen = {}, res = run(words, 0).concat(run(words.map(function (w) { return w.length > 5 ? w.slice(0, -2) : w.length > 3 ? w.slice(0, -1) : w; }), 2));
    res = res.sort(function (a, b) { return b[0] - a[0]; }).filter(function (x) { var k = x[1].s; return seen[k] ? false : seen[k] = true; });
    return res.slice(0, limit).map(function (x) { return x[1]; });
  }
  function esc(x) { return x.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function bind(form) {
    var input = form.querySelector('input'), box = form.querySelector('.s-out'), n = 0;
    function show(limit) {
      var q = input.value, my = ++n;
      if (norm(q).length < 2) { box.innerHTML = ''; box.hidden = true; return; }
      load().then(function () {
        if (my !== n || !index) return;
        var res = find(q, limit);
        box.innerHTML = res.length ? res.map(function (x) { return '<a href="' + U.blog + x.s + '/"><span>' + esc(x.t) + '</span><small>' + esc(U.topics[x.c] || '') + '</small></a>'; }).join('') : '<p>' + esc(U.none) + '</p>';
        box.hidden = false;
      });
    }
    input.addEventListener('focus', function () { load(); if (box.innerHTML) box.hidden = false; });
    if (form.closest('main')) D.addEventListener('pointerdown', function (e) { if (!form.contains(e.target)) box.hidden = true; });
    input.addEventListener('input', function () { show(8); });
    form.addEventListener('submit', function (e) { e.preventDefault(); show(40); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { var a = box.querySelector('a'); if (a) { e.preventDefault(); a.focus(); } }
    });
    box.addEventListener('keydown', function (e) {
      var a = D.activeElement, to = e.key === 'ArrowDown' ? a.nextElementSibling : e.key === 'ArrowUp' ? (a.previousElementSibling || input) : null;
      if (to) { e.preventDefault(); to.focus(); }
    });
    return {input: input, show: show};
  }
  var own = D.querySelector('main form.search'), ownSearch = own && bind(own), panel = null, ps;
  if (own) {
    var q0 = new URLSearchParams(location.search).get('q');
    if (q0) { ownSearch.input.value = q0; ownSearch.show(40); }
  }
  /* while the panel is open, Tab stays inside it; after closing the reader is back where they were */
  var last = null;
  function hold(on) { D.querySelectorAll('body > :not(.lm-modal):not(.s-panel):not(script)').forEach(function (e) { e.inert = on; }); }
  function closePanel() { panel.hidden = true; D.body.classList.remove('s-open'); hold(false); if (last) last.focus(); }
  D.querySelectorAll('[data-search]').forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.preventDefault(); shut();
      if (own) { own.scrollIntoView({block: 'center'}); ownSearch.input.focus(); return; }
      if (!panel) {
        D.body.insertAdjacentHTML('beforeend', U.panel); panel = D.getElementById('s-panel'); ps = bind(panel.querySelector('form'));
        panel.addEventListener('click', function (e) { if (e.target === panel || e.target.closest('.s-x')) closePanel(); });
        D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) closePanel(); });
      }
      last = b; panel.hidden = false; D.body.classList.add('s-open'); hold(true); ps.input.focus();
    });
  });
  /* client videos play inside their own card, one at a time */
  D.querySelectorAll('[data-video]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      var box = D.createElement('div'), subs = JSON.parse(a.dataset.video), v; box.className = 'vbox';
      box.innerHTML = '<video controls playsinline preload="auto" src="' + a.getAttribute('href') + '" poster="' + a.querySelector('img').getAttribute('src') + '" aria-label="' + a.getAttribute('aria-label').replace(/"/g, '&quot;') + '">'
        + subs.map(function (s) { return '<track kind="subtitles" srclang="' + s[0] + '" label="' + s[1] + '" src="' + s[2] + '"' + (s[3] ? ' default' : '') + '>'; }).join('') + '</video>';
      a.hidden = true; a.parentNode.insertBefore(box, a); v = box.firstChild;
      v.addEventListener('play', function () { D.querySelectorAll('.vbox video').forEach(function (o) { if (o !== v) o.pause(); }); });
      /* Safari switches every track off while it loads the file: turn the right one on once more when the video starts */
      function captions() { subs.forEach(function (s, i) { if (v.textTracks[i]) v.textTracks[i].mode = s[3] ? 'showing' : 'disabled'; }); }
      captions(); v.addEventListener('playing', captions, {once: true});
      /* at the end the cover is back; in full screen only after leaving it */
      function done() {
        if (!v.ended || !box.parentNode || D.fullscreenElement || v.webkitDisplayingFullscreen) return;
        var f = box.contains(D.activeElement); box.remove(); a.hidden = false; if (f) a.focus({preventScroll: true});
      }
      ['ended', 'fullscreenchange', 'webkitendfullscreen'].forEach(function (n) { v.addEventListener(n, done); });
      v.addEventListener('webkitbeginfullscreen', function () { v.className = 'big'; });
      v.addEventListener('webkitendfullscreen', function () { v.className = ''; });
      var p = v.play(); if (p && p.catch) p.catch(function () {});
      v.focus({preventScroll: true}); box.scrollIntoView({block: 'nearest', inline: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
    });
  });
  /* the chip of the open topic is in view */
  var on = D.querySelector('.chips .chip.on'); if (on) on.parentNode.scrollLeft = on.offsetLeft - on.parentNode.offsetLeft - 16;
  /* share and copy */
  D.querySelectorAll('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (navigator.share) { navigator.share({title: D.title, url: location.origin + location.pathname}).catch(function () {}); return; }
      window.open('https://t.me/share/url?url=' + encodeURIComponent(location.origin + location.pathname) + '&text=' + encodeURIComponent(D.querySelector('h1').textContent), '_blank', 'noopener');
    });
  });
  D.querySelectorAll('[data-copy]').forEach(function (b) {
    var old = b.textContent;
    b.addEventListener('click', function () {
      var from = D.getElementById(b.dataset.copy), text = from ? from.innerText.replace(/\t/g, ': ') : location.origin + location.pathname;
      navigator.clipboard.writeText(text).then(function () { b.textContent = b.dataset.done; setTimeout(function () { b.textContent = old; }, 1800); });
    });
  });
})();
"""


def search_form(lang, big=False):
    u = UI[lang]
    return (f'<form class="search{" big" if big else ""}" id="{"search" if big else "s-form"}" role="search" action="{PREFIX[lang]}/blog/" method="get">'
            f'<label>{ICON_SEARCH}<input type="search" name="q" placeholder="{html.escape(u["search_ph"])}" aria-label="{u["search"]}" autocomplete="off" enterkeyhint="search"></label>'
            f'<div class="s-out" hidden></div></form>')


def app_js(lang, topic_ids):
    """One deferred script for every page of a language: tag, lead form in a popup, menu, search, share buttons."""
    u = UI[lang]
    chips = "".join(f'<a class="chip" href="{topic_path(lang, x)}">{topic_short(x, lang)}</a>' for x in topic_ids[:12])
    first = {"gads": SITE.get("gads_id", ""), "lead": SITE.get("gads_lead", ""), "modal": lead_modal(lang), "bar": phone_bar(lang)}
    second = {"index": f"/search/{lang}.json", "blog": f"{PREFIX[lang]}/blog/", "none": u["search_none"],
              "topics": [topic_short(x, lang) for x in topic_ids] + [T[lang]["case_label"]],
              "panel": f'<div class="s-panel" id="s-panel" hidden role="dialog" aria-modal="true" aria-label="{u["search"]}"><div class="s-box">'
                       f'<button class="s-x" type="button" aria-label="{u["search_close"]}">×</button>{search_form(lang)}<div class="chips wraps">{chips}</div></div></div>'}
    code = LEAD_JS.replace("<script>", "").replace("</script>", "").strip()
    dump = lambda x: json.dumps(x, ensure_ascii=False)
    return APP_JS.replace("__UI__", dump(first)) + code + "\n" + APP_JS_2.replace("__UI__", dump(second))


def phone_bar(lang):
    """Call / Telegram / free audit at the bottom of a phone screen. The script adds it, so the pages stay light."""
    call, audit = {"uz": ("Qo‘ng‘iroq", "Bepul audit"), "ru": ("Позвонить", "Бесплатный аудит"), "en": ("Call", "Free audit")}[lang]
    tel = re.sub(r"[^\d+]", "", SITE["contacts"]["phone"])
    return (f'<nav class="mbar" aria-label="{T[lang]["contact_h"]}"><a href="tel:{tel}">{ICON_CALL}{call}</a><a href="{tg_url()}" target="_blank" rel="noopener">{ICON_TG}Telegram</a>'
            f'<a class="btn" href="{contact_link(lang)}" data-lead>{audit}</a></nav>')


def social_links(lang):
    """Our other public pages: Telegram channel, Facebook, YouTube, LinkedIn."""
    c = SITE["contacts"]
    out = []
    if c.get("telegram_channel"):
        out.append(({"uz": "Telegram kanal", "ru": "Telegram-канал", "en": "Telegram channel"}[lang], "https://t.me/" + c["telegram_channel"].lstrip("@")))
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
    for label, url in social_links(lang):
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


def card(post, lead=False, first=False):
    """Article card: photo, topic, title, date. On a phone it is a row: text on the left, a small photo on the right."""
    extra = f'<p>{html.escape(post.description)}</p>' if lead else ""
    return (f'<a class="card{" lead-card" if lead else ""}" href="{post.path}">{post.pics[0].card(lead, first)}'
            f'<div class="card-body"><span class="meta"><b>{post.label}</b> · {fmt_date(post.date, post.lang)}</span>'
            f'<h3>{html.escape(nb(post.title))}</h3>{extra}</div></a>')


def line(post):
    """Article as one text line."""
    return f'<li><a href="{post.path}">{html.escape(nb(post.title))}</a></li>'


def cards(items, cls=""):
    return f'<div class="cards{" " + cls if cls else ""}">{"".join(card(x, first=i == 0 and cls != "four") for i, x in enumerate(items))}</div>'


ORG_ID = BASE + "/#org"


def org_schema(lang):
    c, g = SITE["contacts"], SITE.get("geo")
    s = {
        "@context": "https://schema.org",
        "@type": ["Organization", "ProfessionalService"],
        "@id": ORG_ID,
        "name": SITE["name"],
        "url": BASE + "/",
        "description": T[lang]["home_desc"],
        "areaServed": "UZ",
        "address": {"@type": "PostalAddress", "streetAddress": SITE.get("street", ""), "addressLocality": "Tashkent", "addressCountry": "UZ"},
        "legalName": SITE.get("legal_name", SITE["name"]),
        "taxID": SITE["stir"].replace(" ", ""),
        "logo": BASE + "/logo.png",
        "image": BASE + "/logo.png",
        "telephone": c["phone"],
        "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "telephone": c["phone"], "availableLanguage": ["uz", "ru"]},
        "sameAs": [tg_url(), "https://instagram.com/" + c["instagram"].lstrip("@")] + [u for _, u in social_links(lang)],
    }
    if g:
        s["geo"] = {"@type": "GeoCoordinates", "latitude": g["lat"], "longitude": g["lon"]}
        s["hasMap"] = yandex_map_url()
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
<img class="logos" src="/img/clients-wall.webp" alt="{html.escape(t['clients_h'])}: {names}" loading="lazy" decoding="async" width="1446" height="1216">
<p class="client-names">{names}</p>
</div></section>"""


def video_card(lang, v):
    """A cover; a tap plays the video in the same place. Without the script it is a plain link to the file."""
    R = reviews.PAGE[lang]
    subs = json.dumps([[l, LANG_NAMES[l], f"/video/{v['id']}.{l}.vtt", l == lang and not (l == "uz" and v["burned"])] for l in LANGS], ensure_ascii=False)
    links = ""
    if v["case"] and v["case"] in KEYS[lang]:
        links += f'<a href="{KEYS[lang][v["case"]].path}">{R["case"]} →</a>'
    if v["reel"]:
        links += f'<a href="https://www.instagram.com/reel/{v["reel"]}/" target="_blank" rel="noopener">{R["full"]} →</a>'
    who, role = v["who"][lang], v["role"][lang]
    return (f'<figure class="vcard"><a class="vplay" href="/video/{v["id"]}.mp4" data-video="{html.escape(subs)}" aria-label="{html.escape(R["play"])}: {html.escape(who)}, {html.escape(role)}">'
            f'<img src="/video/{v["id"]}.webp" alt="{html.escape(who)}, {html.escape(role)}" loading="lazy" decoding="async" width="540" height="960"><i>{ICON_PLAY}</i><small>{v["sec"]} {R["sec"]}</small></a>'
            f'<figcaption><blockquote>{html.escape(v["quote"][lang])}</blockquote><b>{html.escape(who)}</b><span>{html.escape(role)}</span>{f"<p>{links}</p>" if links else ""}</figcaption></figure>')


def chat_card(lang, c):
    """Messages of one client. Russian and English pages show our translation and the Uzbek original under it."""
    R = reviews.PAGE[lang]
    i = LANGS.index(lang) + 1
    msgs = ""
    for m in c["msgs"]:
        kind = f'{ICON_MIC}{R["voice"]}' if m[0] == "v" else R["text"]
        orig = f'<small lang="uz"><b>{R["orig"]}:</b> {html.escape(m[1])}</small>' if lang != "uz" else ""
        msgs += f'<div class="msg"><em>{kind}</em><p>{html.escape(m[i])}</p>{orig}</div>'
    return f'<div class="chat"><header><b>{html.escape(c["niche"][lang])}</b><span>{html.escape(c["about"][lang])}</span></header>{msgs}</div>'


def reviews_strip(lang):
    """Only the videos: for the lead page and the service pages."""
    R, p = reviews.PAGE[lang], PREFIX[lang]
    return (f'<section class="soft"><div class="wrap block"><div class="head"><h2>{R["home_h"]}</h2><a href="{p}{R["path"]}">{R["all"]} →</a></div>'
            f'<div class="vrow">{"".join(video_card(lang, v) for v in reviews.VIDEOS)}</div></div></section>')


def reviews_home(lang):
    R, p = reviews.PAGE[lang], PREFIX[lang]
    return (f'<section class="wrap block" id="reviews"><div class="head"><h2>{R["home_h"]}</h2><a href="{p}{R["path"]}">{R["all"]} →</a></div>'
            f'<div class="vrow">{"".join(video_card(lang, v) for v in reviews.VIDEOS)}</div>'
            f'<div class="chats three">{"".join(chat_card(lang, reviews.CHATS[i]) for i in reviews.HOME_CHATS)}</div></section>')


def review_alts():
    return {l: PREFIX[l] + reviews.PAGE[l]["path"] for l in LANGS}


def reviews_page(lang):
    R, p = reviews.PAGE[lang], PREFIX[lang]
    vis, crumb = crumbs(lang, [(R["nav"], p + R["path"])])
    body = f"""<section class="wrap block page-head">{vis}<h1>{R['h1']}</h1><p class="lead">{R['lead']}</p>
<h2 class="h-sm">{R['video_h']}</h2><div class="vrow">{"".join(video_card(lang, v) for v in reviews.VIDEOS)}</div><p class="muted v-note">{R['note']}</p></section>
<section class="soft"><div class="wrap block"><h2>{R['chat_h']}</h2><p class="lead">{R['chat_p']}</p>
<div class="chats">{"".join(chat_card(lang, c) for c in reviews.CHATS)}</div></div></section>
{clients_block(lang)}{audit_band(lang)}"""
    videos = [{"@context": "https://schema.org", "@type": "VideoObject", "name": f"{R['home_h']}: {v['who'][lang]}, {v['role'][lang]}", "description": v["quote"][lang],
               "thumbnailUrl": f"{BASE}/video/{v['id']}.webp", "contentUrl": f"{BASE}/video/{v['id']}.mp4", "uploadDate": reviews.DATE + "T09:00:00+05:00",
               "duration": f"PT{v['sec']}S", "inLanguage": "uz", "transcript": " ".join(c[2 + LANGS.index(lang)] for c in v["cues"]), "publisher": {"@id": ORG_ID}} for v in reviews.VIDEOS]
    return page(lang, R["title"], R["desc"], p + R["path"], body, review_alts(), [org_schema(lang), *videos, crumb], og_image=SHARE_PIC)


def two_lines(text, width=34):
    """Subtitles for a narrow vertical video: up to three even lines."""
    n = -(-len(text) // width)
    out, words = [""], text.split(" ")
    for w in words:
        if len(out) < n and len(out[-1]) + len(w) / 2 > len(text) / n:
            out.append(w)
        else:
            out[-1] = (out[-1] + " " + w).strip()
    return "\n".join(out)


def subtitles(v, i):
    stamp = lambda s: f"{int(s) // 3600:02d}:{int(s) // 60 % 60:02d}:{s % 60:06.3f}"
    return "WEBVTT\n\n" + "\n\n".join(f"{stamp(c[0])} --> {stamp(c[1])}\n{two_lines(c[2 + i])}" for c in v["cues"]) + "\n"


def home(lang, posts, by_topic):
    t, u = T[lang], UI[lang]
    p = PREFIX[lang]
    cta = contact_link(lang)
    cases = [x for x in posts if x.kind == "case"][:6]
    start = [x for x in (KEYS[lang].get(k) for k in START) if x]
    stats = "".join(f'<div class="stat"><b>{nb(a)}</b><span>{b}</span></div>' for a, b in t["stats"])
    svc_link = {i: svc_path(lang, sid) for sid, i in HOME_CARD.items()} | {i: offer_path(lang, x) for i, x in OFFER_CARD.items() if x in OFFER}
    def service(i, a, b):
        if i not in svc_link:
            return f'<div class="svc"><h3>{a}</h3><p>{b}</p></div>'
        return f'<div class="svc"><h3><a href="{svc_link[i]}">{a}</a></h3><p>{b}</p><p class="svc-more">{HUB[lang]["more"]} →</p></div>'
    services = "".join(service(i, a, b) for i, (a, b) in enumerate(t["services"]))
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t["process"])
    why = "".join(f'<div class="why"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["why"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    blog_html = f"""<section class="wrap block" id="blog"><div class="head"><h2>{t['blog_h']}</h2><a href="{p}/blog/">{t['blog_all']} →</a></div>
<div class="feature">{card(start[0], True)}<div class="feature-list">{"".join(card(x) for x in start[1:5])}</div></div>
<div class="chips wraps topics-row">{topic_chips(lang, by_topic)}</div></section>"""
    body = f"""
<section class="hero"><div class="wrap">
  <p class="kicker">{t['hero_kicker']}</p>
  <h1>{t['hero_h1']}</h1>
  <p class="lead">{t['hero_p']}</p>
  <div class="actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a><a class="btn ghost" href="{p}{t['cases_path']}">{t['hero_cta2']}</a></div>
  <div class="stats">{stats}</div>
</div></section>
<section class="wrap block" id="services"><div class="head"><h2>{t['services_h']}</h2><a href="{p}{HUB[lang]['path']}">{HUB[lang]['all']} →</a></div><div class="grid3">{services}</div>{home_chips(lang)}</section>
<section class="wrap block" id="cases"><div class="head"><h2>{t['cases_h']}</h2><a href="{p}{t["cases_path"]}">{t["cases_all"]} →</a></div>{cards(cases)}</section>
{clients_block(lang)}
{reviews_home(lang)}
<section class="wrap block"><h2>{t['why_h']}</h2><div class="grid3">{why}</div></section>
<section class="band"><div class="wrap block" id="process"><h2>{t['process_h']}</h2><ol class="steps">{steps}</ol></div></section>
{report_block(lang)}
{team_block(lang)}
{blog_html}
{contact_block(lang)}
{location_block(lang)}
<section class="wrap block faq"><h2>{t['faq_h']}</h2>{faq}</section>
<section class="final"><div class="wrap"><h2>{t['final_h']}</h2><p>{t['final_p']}</p><a class="btn" href="{cta}" data-lead>{t['cta']}</a></div></section>
"""
    site = {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#site", "name": SITE["name"], "alternateName": ["levelm.uz", "Level"],
            "url": BASE + "/", "inLanguage": list(LANGS), "publisher": {"@id": ORG_ID}}
    return page(lang, t["home_title"], t["home_desc"], f"{p}/", body, home_alts(), [org_schema(lang), site], og_image=SHARE_PIC)


# ---------- what a client gets: first month, monthly report, audit ----------

def key_link(lang, key, text, cls="more-link"):
    x = KEYS[lang].get(key)
    return f'<p class="{cls}"><a href="{x.path}">{html.escape(text)}\u00a0→</a></p>' if x else ""


def data_table(th, rows, cls=""):
    """A table that turns into cards on a phone: every cell carries the name of its column."""
    head = "".join(f'<th scope="col">{html.escape(x)}</th>' for x in th)
    body = "".join("<tr>" + f'<th scope="row">{html.escape(r[0])}</th>' + "".join(f'<td data-l="{html.escape(h)}">{html.escape(c)}</td>' for h, c in zip(th[1:], r[1:])) + "</tr>" for r in rows)
    return f'<table class="grid-t {cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def month_block(lang):
    M = proof.MONTH[lang]
    return (f'<section class="soft"><div class="wrap block"><h2>{M["h"]}</h2><p class="lead">{M["p"]}</p>{data_table(M["th"], M["rows"], "stack")}'
            f'<p class="t-note">{M["note"]}</p>{key_link(lang, M["key"], M["link"])}</div></section>')


def report_block(lang):
    R = proof.REPORT[lang]
    items = "".join(f"<li>{html.escape(x)}</li>" for x in R["next"])
    return (f'<section class="wrap block report"><div><h2>{R["h"]}</h2><p class="lead">{R["p"]}</p>{key_link(lang, R["key"], R["link"])}</div>'
            f'<div class="sheet"><small>{R["label"]}</small>{data_table(R["th"], R["rows"], "nums")}<h3>{R["next_h"]}</h3><ul>{items}</ul></div></section>')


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
      f.querySelectorAll('[data-add]').forEach(function (x) {
        var c = x.tagName === 'SELECT' ? x : x.querySelector(':checked');
        if (c && c.value) d.set('niche', (d.get('niche') || '') + ' | ' + x.dataset.add + ': ' + c.value);
      });
      d.delete('how'); d.delete('budget');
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
      }).catch(function () { f.classList.add('failed'); btn.disabled = false; f.querySelector('.lf-err').scrollIntoView({block: 'center'}); });
    });
  });
  var m = document.getElementById('lead-modal'), last = null;
  if (!m) return;
  /* while the form is open, Tab stays inside it; after closing the reader is back at the button */
  function hold(on) { document.querySelectorAll('body > :not(.lm-modal):not(.s-panel):not(script)').forEach(function (e) { e.inert = on; }); }
  function close() {
    m.hidden = true; document.body.classList.remove('lm-open'); hold(false);
    if (last && !last.getClientRects().length) last = document.querySelector('.burger');
    if (last) last.focus();
  }
  document.querySelectorAll('a[data-lead]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var own = document.querySelector('.lead-hero .lead-form input[name=name]');
      if (own) { own.scrollIntoView({behavior: 'smooth', block: 'center'}); own.focus(); return; }
      last = a; m.hidden = false; document.body.classList.add('lm-open'); hold(true);
      var first = m.querySelector('input[name=name]'); if (first) setTimeout(function () { first.focus(); }, 50);
    });
  });
  m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.lm-x')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) close(); });
})();
</script>"""


# Not required: the answers go into the text about the business, so Make and the CRM stay as they are
LEAD_EXTRA = {
    "uz": {"how": "Aloqa", "how_q": "Qanday bog‘lanaylik? (ixtiyoriy)", "how_opts": ["Qo‘ng‘iroq", "Telegram"], "budget": "Oylik byudjet", "budget_q": "Marketingga oylik byudjet (ixtiyoriy)", "skip": "Hali bilmayman",
           "sums": ["$1 000 gacha", "$1 000 – $3 000", "$3 000 – $5 000", "$5 000 dan ortiq"]},
    "ru": {"how": "Связь", "how_q": "Как с вами связаться? (необязательно)", "how_opts": ["Звонок", "Telegram"], "budget": "Бюджет в месяц", "budget_q": "Бюджет на маркетинг в месяц (необязательно)", "skip": "Пока не знаю",
           "sums": ["До $1 000", "$1 000 – $3 000", "$3 000 – $5 000", "Больше $5 000"]},
    "en": {"how": "Contact", "how_q": "How should we contact you? (optional)", "how_opts": ["Call", "Telegram"], "budget": "Monthly budget", "budget_q": "Monthly marketing budget (optional)", "skip": "Not sure yet",
           "sums": ["Under $1,000", "$1,000 – $3,000", "$3,000 – $5,000", "Over $5,000"]},
}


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
    else:
        X = LEAD_EXTRA[lang]
        how = "".join(f'<label class="opt"><input type="radio" name="how" form="none" value="{o}"><span>{o}</span></label>' for o in X["how_opts"])
        sums = "".join(f"<option>{o}</option>" for o in X["sums"])
        need = (f'<fieldset class="need two" data-add="{X["how"]}"><legend>{X["how_q"]}</legend>{how}</fieldset>'
                f'<label>{X["budget_q"]}<select form="none" data-add="{X["budget"]}"><option value="">{X["skip"]}</option>{sums}</select></label>')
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
      <p class="lf-err" role="alert">{L['err']} <a href="tel:{tel}">{html.escape(c['phone'])}</a> · <a href="{tg_url()}" target="_blank" rel="noopener">@{c['telegram'].lstrip('@')}</a></p>
    </div>
    <div class="lf-ok"><h2>{L['ok_h']}</h2><p>{L['ok_p']}</p></div>"""


def lead_modal(lang):
    L = LEAD[lang]
    return f"""<div class="lm-modal" id="lead-modal" hidden role="dialog" aria-modal="true" aria-label="{html.escape(L['form_h'])}">
  <form class="lead-form lm-box" action="{SITE['lead_webhook']}" method="post" data-lang="{lang}" data-phone-bad="{html.escape(L['phone_bad'])}" data-need-label="{html.escape(L['need'])}">
    <button class="lm-x" type="button" aria-label="×">×</button>
    {lead_fields(lang, popup=True)}
  </form>
</div>"""


def lead_page(lang):
    t, L = T[lang], LEAD[lang]
    c = SITE["contacts"]
    tel = re.sub(r"[^\d+]", "", c["phone"])
    privacy = PREFIX[lang] + PRIVACY[lang]["path"]
    points = "".join(f"<li>{html.escape(x)}</li>" for x in L["points"])
    A = proof.AUDIT[lang]
    why = "".join(f'<div class="why"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["why"])
    look = "".join(f'<div class="why"><h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for a, b in A["look"])
    after = "".join(f"<li><b>{html.escape(a)}</b><span>{html.escape(b)}</span></li>" for a, b in A["after"])
    ul = lambda items: "".join(f"<li>{html.escape(nb(x))}</li>" for x in items)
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
<section class="wrap block"><h2>{A['look_h']}</h2><div class="grid3">{look}</div>
<div class="duo"><div><h2>{A['get_h']}</h2><ul class="ticks dark">{ul(A['get'])}</ul></div>
<div class="example"><small>{A['ex_note']}</small><h3>{A['ex_h']}</h3><p>{html.escape(nb(A['ex_p']))}</p>{key_link(lang, A['ex_key'], A['ex_link'])}</div></div></section>
<section class="band"><div class="wrap block"><h2>{A['after_h']}</h2><ol class="steps">{after}</ol></div></section>
<section class="wrap block prep"><h2>{A['prep_h']}</h2><ul class="ticks dark">{ul(A['prep'])}</ul><p class="t-note">{A['prep_note']}</p></section>
{reviews_strip(lang)}
<section class="wrap block"><h2>{t['why_h']}</h2><div class="grid3">{why}</div></section>
{clients_block(lang)}
"""
    return page(lang, L["title"], L["desc"], PREFIX[lang] + L["path"], body, lead_alts(), [org_schema(lang)],
                og_image=SHARE_PIC, ads=True)


def privacy_page(lang):
    P = PRIVACY[lang]
    c = SITE["contacts"]
    fill = dict(legal=COMPANY[lang]["short"], address=html.escape(T[lang]["address"]),
                phone=html.escape(c["phone"]), tg=c["telegram"].lstrip("@"))
    secs = "".join(f"<h2>{a}</h2><p>{b.format(**fill)}</p>" for a, b in P["sections"])
    body = f"""<section class="wrap block page-head privacy"><h1>{P['h1']}</h1><p class="muted">{P['updated']}</p>{secs}</section>"""
    return page(lang, P["title"], P["desc"], PREFIX[lang] + P["path"], body, privacy_alts())


# ---------- service pages (commercial queries) ----------

SVC = {x["id"]: x for x in SERVICES}
CALC_TOPICS = {"meta-ads", "leads", "niches", "instagram", "smm"}   # their articles link to the ad calculator


def svc_path(lang, sid):
    return PREFIX[lang] + SVC[sid][lang]["path"]


def svc_alts(sid):
    return {l: svc_path(l, sid) for l in LANGS}


def hub_alts():
    return {l: PREFIX[l] + HUB[l]["path"] for l in LANGS}


OFFER = {x["id"]: x for x in offers.OFFERS if x["ready"]}   # landing pages: offers.py + offers/<id>.json


def offer_path(lang, oid):
    return PREFIX[lang] + OFFER[oid][lang]["path"]


def offer_for(slug):
    """The landing page an article belongs to: industries first, then services. slug: the Russian address of the article."""
    for kind in ("niche", "service"):
        for x in OFFER.values():
            if x["kind"] == kind and re.search(x["match"], slug):
                return x["id"]
    return ""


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
    text = re.sub(r"\{offer:([\w-]+)\}", lambda m: offer_path(lang, m.group(1)), text)
    return text.replace("{lead}", contact_link(lang))


def svc_tail(lang, faq, faq_h, sid=""):
    """sid: on the pages of ads, SMM and video the general steps give way to the first month by weeks."""
    t = T[lang]
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t["process"])
    why = "".join(f'<div class="why"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["why"])
    faq_html = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)
    how = "" if sid == "smm" else month_block(lang) if sid in ("target", "video") else f'<section class="band"><div class="wrap block"><h2>{t["process_h"]}</h2><ol class="steps">{steps}</ol></div></section>'
    return f"""{how}{report_block(lang) if sid in ("target", "smm") else ""}{reviews_strip(lang) if sid else ""}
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
{svc_tail(lang, x['faq'], H['faq_h'], sid)}
{f'<section class="wrap block"><h2>{H["articles_h"]}</h2><div class="cards">{"".join(card(a) for a in arts)}</div></section>' if arts else ''}
"""
    service = {"@context": "https://schema.org", "@type": "Service", "name": x["h1"], "serviceType": x["name"],
               "description": x["desc"], "url": BASE + path, "areaServed": {"@type": "City", "name": "Tashkent"},
               "provider": {"@type": "Organization", "@id": ORG_ID, "name": SITE["name"], "url": BASE + "/"}}
    crumbs = crumbs_schema([(SITE["name"], p + "/"), (H["crumb"], p + H["path"]), (x["name"], path)])
    return page(lang, x["title"], x["desc"], path, body, svc_alts(sid), [service, faq_schema(x["faq"]), crumbs],
                og_image=SHARE_PIC)


OFFER_CARD = {4: "strategy", 5: "crm"}   # cards of the home page -> landing pages


def home_chips(lang):
    if not OFFER:
        return ""
    N = niches.HUB[lang]
    return f'<h3 class="h-sm">{N["h1"]}</h3><div class="chips wraps">{offer_chips(lang, "niche")}</div>'


OFFER_WORDS = {
    "uz": {"cases": "Shu yo‘nalishdagi keyslar", "read": "Buyurtmadan oldin o‘qing", "niche": "Boshqa sohalar", "service": "Boshqa xizmatlar", "review": "Mijoz fikri", "note": "Raqamlar — mijozlarimiz reklama kabinetlari va ochiq keyslardan. Bu va’da emas: natija taklif, narx va sotuv bo‘limiga bog‘liq."},
    "ru": {"cases": "Кейсы по теме", "read": "Прочитайте до заказа", "niche": "Другие ниши", "service": "Другие услуги", "review": "Отзыв клиента", "note": "Цифры взяты из рекламных кабинетов наших клиентов и открытых кейсов. Это не обещание: результат зависит от предложения, цены и отдела продаж."},
    "en": {"cases": "Related cases", "read": "Read before you order", "niche": "Other industries", "service": "Other services", "review": "Client review", "note": "The figures come from our clients’ ad accounts and public case pages. They are not a promise: results depend on your offer, price and sales team."},
}


OFFER_OF = {}   # key of an article -> its landing page, filled in main()


def offer_name(lang, oid):
    return html.escape(OFFER[oid][lang]["name"])


def offer_chips(lang, kind, but=""):
    return "".join(f'<a class="chip" href="{offer_path(lang, x["id"])}">{offer_name(lang, x["id"])}</a>' for x in OFFER.values() if x["kind"] == kind and x["id"] != but)


def offer_page(lang, oid, by_key):
    """A landing page of one service or one industry: its own offer, numbers, work, cases and questions."""
    o, t, W = OFFER[oid], T[lang], OFFER_WORDS[lang]
    x, p, cta, path = o[lang], PREFIX[lang], contact_link(lang), offer_path(lang, oid)
    hub = HUB[lang] if o["kind"] == "service" else niches.HUB[lang]
    hub_name = hub["crumb"] if o["kind"] == "service" else hub["nav"]
    vis, crumb = crumbs(lang, [(hub_name, p + hub["path"]), (x["name"], path)])
    ticks = "".join(f"<li>{html.escape(nb(i))}</li>" for i in x["ticks"])
    facts = "".join(f"<div><b>{html.escape(nb(a))}</b><span>{html.escape(nb(b))}</span></div>" for a, b in x["facts"])
    incl = "".join(f'<div class="svc"><h3>{html.escape(nb(a))}</h3><p>{html.escape(nb(b))}</p></div>' for a, b in x["incl"])
    body_html, _ = markdown(svc_fill(x["body"], lang, by_key))
    cases = [by_key[k] for k in o["cases"] if k in by_key]
    used = re.findall(r"\{a:([\w-]+)\}", x["body"])
    arts = [by_key[k] for k in dict.fromkeys(([o["article"]] if o.get("article") else []) + used) if k in by_key and by_key[k].kind != "case"][:3]
    v = next((v for v in reviews.VIDEOS if v["id"] == o["review"]), None)
    review = (f'<section class="soft"><div class="wrap block o-rev"><div class="vrow">{video_card(lang, v)}</div><div><h2>{W["review"]}</h2><blockquote>{html.escape(v["quote"][lang])}</blockquote>'
              f'<p><b>{html.escape(v["who"][lang])}</b><br>{html.escape(v["role"][lang])}</p><p><a class="more-link" href="{p}{reviews.PAGE[lang]["path"]}">{reviews.PAGE[lang]["all"]} →</a></p></div></div></section>') if v else ""
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in x["faq"])
    other = "niche" if o["kind"] == "service" else "service"
    svcs = "".join(f'<a class="chip" href="{svc_path(lang, s["id"])}">{html.escape(s[lang]["name"])}</a>' for s in SERVICES)
    chips = {"service": svcs + offer_chips(lang, "service", oid), "niche": offer_chips(lang, "niche", oid)}
    body = f"""
<section class="hero"><div class="wrap">
  <p class="kicker">{html.escape(x['kicker'])}</p>
  <h1>{html.escape(nb(x['h1']))}</h1>
  <p class="lead">{html.escape(nb(x['lead']))}</p>
  <ul class="ticks">{ticks}</ul>
  <div class="actions svc-actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a><a class="btn ghost" href="{"#cases" if cases else p + t["cases_path"]}">{t['hero_cta2']}</a></div>
</div></section>
<section class="wrap block o-facts">{vis}<div class="c-nums">{facts}</div>{f'<p class="t-note">{W["note"]}</p>' if oid != "google" else ""}</section>
<section class="wrap block tight"><h2>{html.escape(nb(x['incl_h']))}</h2><div class="grid3">{incl}</div></section>
<section class="wrap block svc-text"><div class="prose">{body_html}</div></section>
{f'<section class="wrap block" id="cases"><div class="head"><h2>{W["cases"]}</h2><a href="{p}{t["cases_path"]}">{t["cases_all"]} →</a></div><div class="cards">{"".join(card(c) for c in cases)}</div></section>' if cases else ''}
{review}
<section class="wrap block faq"><h2>{HUB[lang]['faq_h']}</h2>{faq}</section>
{f'<section class="wrap block tight"><h2>{W["read"]}</h2><div class="cards">{"".join(card(a) for a in arts)}</div></section>' if arts else ''}
<section class="wrap block tight"><h2 class="h-sm">{W[o['kind']]}</h2><div class="chips wraps">{chips[o['kind']]}</div><h2 class="h-sm">{niches.HUB[lang]['h1'] if other == 'niche' else HUB[lang]['list_h']}</h2><div class="chips wraps">{chips[other]}</div></section>
<section class="final"><div class="wrap"><h2>{t['final_h']}</h2><p>{t['final_p']}</p><a class="btn" href="{cta}" data-lead>{t['cta']}</a></div></section>
"""
    service = {"@context": "https://schema.org", "@type": "Service", "name": x["h1"], "serviceType": x["name"], "description": x["desc"], "url": BASE + path,
               "areaServed": [{"@type": "City", "name": "Tashkent"}, {"@type": "Country", "name": "Uzbekistan"}],
               "provider": {"@type": "Organization", "@id": ORG_ID, "name": SITE["name"], "url": BASE + "/"}}
    return page(lang, x["title"], x["desc"], path, body, {l: offer_path(l, oid) for l in LANGS}, [service, faq_schema(x["faq"]), crumb], og_image=SHARE_PIC)


def start_block(lang):
    """Where to begin: the owner's own words, who to hire, and when it is too early to come to us."""
    S, N, p = proof.START[lang], niches.HUB[lang], PREFIX[lang]
    rows = ""
    for x in S["pain"]:
        art = KEYS[lang].get(x["key"])
        service = f'<a href="{svc_path(lang, x["svc"])}">{html.escape(SVC[x["svc"]][lang]["name"])}</a>' if x["svc"] else ""
        rows += (f'<li><h3>{html.escape(x["q"])}</h3><p>{html.escape(x["a"])}</p><p class="links">{service}'
                 + (f'<a href="{art.path}">{S["read"]} →</a>' if art else "") + "</p></li>")
    early = "".join(f"<li>{html.escape(x)}</li>" for x in S["early"])
    return f"""<section class="soft"><div class="wrap block"><h2>{S['pain_h']}</h2><ul class="pains">{rows}</ul></div></section>
<section class="wrap block"><h2>{S['vs_h']}</h2>{data_table(S['vs_th'], S['vs'], 'stack vs')}{key_link(lang, S['vs_key'], S['vs_link'])}
<div class="early"><h3>{S['early_h']}</h3><ul>{early}</ul><p>{html.escape(S['early_p'])}</p>{key_link(lang, S['early_key'], S['early_link'])}</div></section>
<section class="wrap block tight"><div class="tools"><a href="{p}{N['path']}"><b>{N['nav']}</b><span>{N['h1']}</span></a><a href="{p}{useful.PAGE[lang]['path']}"><b>{useful.PAGE[lang]['nav']}</b><span>{useful.PAGE[lang]['free']}</span></a></div></section>"""


def services_hub(lang, by_key):
    t, H = T[lang], HUB[lang]
    p, cta = PREFIX[lang], contact_link(lang)
    cards = "".join(
        f'<div class="svc"><h3><a href="{svc_path(lang, s["id"])}">{html.escape(s[lang]["name"])}</a></h3>'
        f'<p>{html.escape(s[lang]["card"])}</p><p class="svc-more"><a href="{svc_path(lang, s["id"])}">{H["more"]} →</a></p></div>'
        for s in SERVICES)
    cards += "".join(
        f'<div class="svc"><h3><a href="{offer_path(lang, o["id"])}">{offer_name(lang, o["id"])}</a></h3><p>{html.escape(o[lang]["card"])}</p>'
        f'<p class="svc-more"><a href="{offer_path(lang, o["id"])}">{H["more"]} →</a></p></div>' for o in sorted(OFFER.values(), key=lambda o: o["id"] == "targetolog") if o["kind"] == "service")
    linked = set(HOME_CARD.values()) | {i for i, o in OFFER_CARD.items() if o in OFFER}
    cards += "".join(f'<div class="svc"><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t["services"]) if i not in linked)
    cases = [by_key[k] for k in ("keys-teh", "keys-icomfort", "keys-chorsu-gold") if k in by_key]
    body = f"""
<section class="hero"><div class="wrap">
  <p class="kicker">{H['kicker']}</p>
  <h1>{html.escape(H['h1'])}</h1>
  <p class="lead">{html.escape(H['lead'])}</p>
  <div class="actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a><a class="btn ghost" href="{p}{t['cases_path']}">{t['hero_cta2']}</a></div>
</div></section>
<section class="wrap block"><h2>{H['list_h']}</h2><div class="grid3 svcs">{cards}</div></section>
{start_block(lang)}
{f'<section class="wrap block"><div class="head"><h2>{H["cases_h"]}</h2><a href="{p}{t["cases_path"]}">{t["cases_all"]} →</a></div><div class="cards">{"".join(card(c) for c in cases)}</div></section>' if cases else ''}
{clients_block(lang)}
{svc_tail(lang, t['faq'], t['faq_h'])}
"""
    crumbs = crumbs_schema([(SITE["name"], p + "/"), (H["crumb"], p + H["path"])])
    return page(lang, H["title"], H["desc"], p + H["path"], body, hub_alts(), [org_schema(lang), faq_schema(t["faq"]), crumbs],
                og_image=SHARE_PIC)


def rubric_path(lang, slug):
    return f"{PREFIX[lang]}/rubric/{slug}/"


def crumbs(lang, items):
    """Visible path and its twin for search engines. items: [(name, path)], the last one is the page itself."""
    all_items = [(SITE["name"], PREFIX[lang] + "/")] + items
    vis = " <i>/</i> ".join(f'<a href="{b}">{html.escape(a)}</a>' for a, b in all_items[:-1])
    return f'<nav class="crumbs">{vis}</nav>', crumbs_schema(all_items)


def topic_chips(lang, by_topic, current="", limit=None, count=False):
    ids = [x for x in TOPIC_ORDER if by_topic.get(x)][:limit]
    return "".join(f'<a class="chip{" on" if x == current else ""}" href="{topic_path(lang, x)}">{topic_short(x, lang)}{f" <small>{len(by_topic[x])}</small>" if count else ""}</a>' for x in ids)


def num(n, lang):
    s = f"{n:,}"
    return s if lang == "en" else s.replace(",", "\u00a0")


def blog_hub(lang, posts, by_topic):
    """Front page of the blog: search, where to start, new articles, topics. The full lists live on the topic pages."""
    t, u, p = T[lang], UI[lang], PREFIX[lang]
    total = sum(len(v) for v in by_topic.values())
    start = [x for x in (KEYS[lang].get(k) for k in START) if x]
    seen = {x.key for x in start[:5]}
    fresh = [x for x in posts if x.kind != "case" and x.key not in seen]
    # New articles come in batches on neighbouring subjects: show one per topic
    new, used = [], set()
    for x in fresh:
        if x.topic not in used:
            used.add(x.topic); new.append(x)
        if len(new) == 6:
            break
    seen |= {x.key for x in new}
    ids = [x for x in TOPIC_ORDER if by_topic.get(x)]
    rest = {x: [a for a in by_topic[x] if a.key not in seen] for x in ids}
    big = "".join(topic_section(lang, x, rest[x], len(by_topic[x])) for x in ids[:8])
    small = "".join(topic_section(lang, x, rest[x], len(by_topic[x]), True) for x in ids[8:])
    body = f"""<section class="wrap block page-head blog-head"><h1>{u['blog_h1']}</h1><p class="lead">{u['blog_p']} {u['count'].format(n=num(total, lang))}.</p>
{search_form(lang, True)}
<nav class="chips" aria-label="{u['topics_h']}">{topic_chips(lang, by_topic)}</nav>
<h2 class="h-sm">{u['start_h']}</h2>
<div class="feature">{card(start[0], True)}<div class="feature-list">{"".join(card(x) for x in start[1:5])}</div></div>
{tool_cards(lang, len(glossary_terms(lang, by_topic)))}
<h2 class="h-sm">{u['fresh_h']}</h2>{cards(new)}
{big}
<div class="t-grid">{small}</div>
</section>
{audit_band(lang)}"""
    schema = {"@context": "https://schema.org", "@type": "Blog", "name": u["blog_title"], "url": f"{BASE}{p}/blog/", "inLanguage": lang, "publisher": {"@id": ORG_ID}}
    return page(lang, u["blog_title"], u["blog_p"], f"{p}/blog/", body, {l: f"{PREFIX[l]}/blog/" for l in LANGS}, [schema], og_image=start[0].pics[0])


def topic_section(lang, tid, items, total, as_text=False):
    u = UI[lang]
    path = topic_path(lang, tid)
    head = f'<div class="head"><h2><a href="{path}">{topic_name(tid, lang)}</a></h2><a href="{path}">{u["topic_all_n"].format(n=num(total, lang))} →</a></div>'
    inner = f'<ul class="lines">{"".join(line(x) for x in items[:5])}</ul>' if as_text else cards(items[:4], "four")
    return f'<section class="{"t-text" if as_text else "t-sec"}">{head}{inner}</section>'


def audit_band(lang):
    t = T[lang]
    return f'<section class="final"><div class="wrap"><h2>{t["final_h"]}</h2><p>{t["final_p"]}</p><a class="btn" href="{contact_link(lang)}" data-lead>{t["cta"]}</a></div></section>'


def pager(lang, path, n, total):
    """Numbered pages: first, last, neighbours and every tenth, so any page is a few clicks away."""
    if total < 2:
        return ""
    u = UI[lang]
    show = {1, total, n} | {i for i in range(n - 2, n + 3) if 1 <= i <= total} | set(range(10, total, 10))
    out, prev = [], 0
    for i in sorted(show):
        if i - prev > 1:
            out.append("<i>…</i>")
        out.append(f'<b aria-current="page">{i}</b>' if i == n else f'<a href="{path(i)}">{i}</a>')
        prev = i
    a = f'<a class="p-step" href="{path(n - 1)}" rel="prev">← {u["prev"]}</a>' if n > 1 else ""
    b = f'<a class="p-step" href="{path(n + 1)}" rel="next">{u["next"]} →</a>' if n < total else ""
    return f'<nav class="pager" aria-label="{u["pager"]}">{a}{"".join(out)}{b}</nav>'


def topic_pages(lang, tid, items, by_topic):
    """All pages of a topic: [(path, html)]. Page 1 also has an introduction and the main articles."""
    u, name, out = UI[lang], topic_name(tid, lang), []
    total = max(1, -(-len(items) // PER_PAGE))
    rubric = topics.BY_ID[tid][1]
    alts = {l: topic_path(l, tid) for l in LANGS}
    path = lambda i: topic_path(lang, tid, i)
    for n in range(1, total + 1):
        chunk = items[(n - 1) * PER_PAGE: n * PER_PAGE]
        vis, crumb = crumbs(lang, [(T[lang]["nav_blog"], f"{PREFIX[lang]}/blog/"), (RUBRIC_NAMES[rubric][lang], rubric_path(lang, rubric)), (name, path(1))])
        title = full_title(UI[lang]["list_title"].format(t=name)) if n == 1 else full_title(f"{name}: {u['page'].format(n=n)}")
        desc = TOPIC_TEXT[tid][lang] + ("" if n == 1 else f" {u['page_of'].format(n=n, total=total)}.")
        intro, start = "", ""
        if n == 1:
            intro = f'<p class="lead">{TOPIC_TEXT[tid][lang]} {u["count"].format(n=num(len(items), lang))}.</p>'
            main = MAIN[lang].get(tid, [])[:6]
            if len(items) > 12 and main:
                start = f'<div class="start"><h2 class="h-sm">{u["start_h"]}</h2><ul class="lines cols">{"".join(line(x) for x in main)}</ul></div>'
        head = f"<h1>{name}</h1>" if n == 1 else f'<h1>{name}</h1><p class="muted">{u["page_of"].format(n=n, total=total)}</p>'
        body = f"""<section class="wrap block page-head">{vis}{head}{intro}
{search_form(lang, True) if n == 1 else ''}<nav class="chips" aria-label="{u['topics_h']}">{topic_chips(lang, by_topic, tid)}</nav>
{start}{f'<h2 class="h-sm">{u["list_h"]}</h2>' if start else ''}{cards(chunk)}
{pager(lang, path, n, total)}
<p class="az"><a href="{index_path(lang, tid)}">{u['index_link']}</a></p></section>
{audit_band(lang)}"""
        out.append((path(n), page(lang, title, desc, path(n), body, alts, [crumb], hreflang=n == 1, og_image=chunk[0].pics[0] if chunk else None)))
    return out


def topic_index(lang, tid, items):
    """Every article of a topic on one light page, by alphabet: for readers who know what they need and for search robots."""
    u, name, path = UI[lang], topic_name(tid, lang), index_path(lang, tid)
    groups = {}
    for x in sorted(items, key=lambda x: re.sub(r"[^\w]", "", x.title.lower().replace("ё", "е"))):
        m = re.search(r"\w", x.title)
        ch = m.group(0).upper().replace("Ё", "Е") if m else "#"
        groups.setdefault("0–9" if ch.isdigit() else ch, []).append(x)
    letters = "".join(f'<a href="#l{i}">{a}</a>' for i, a in enumerate(groups))
    lists = "".join(f'<h2 id="l{i}">{a}</h2><ul class="lines cols">{"".join(line(x) for x in v)}</ul>' for i, (a, v) in enumerate(groups.items()))
    vis, crumb = crumbs(lang, [(T[lang]["nav_blog"], f"{PREFIX[lang]}/blog/"), (name, topic_path(lang, tid)), (u["index_link"], path)])
    h1 = u["index_h"].format(t=name)
    body = f'<section class="wrap block page-head index">{vis}<h1>{h1}</h1><p class="lead">{u["index_p"]} {u["count"].format(n=num(len(items), lang))}.</p><p class="letters">{letters}</p>{lists}</section>'
    return page(lang, h1, f'{h1}. {TOPIC_TEXT[tid][lang]}', path, body, {l: index_path(l, tid) for l in LANGS}, [crumb])


def rubric_page(lang, slug, by_topic):
    """A big section: its topics, six articles each."""
    t, u, name, path = T[lang], UI[lang], RUBRIC_NAMES[slug][lang], rubric_path(lang, slug)
    ids = [x for x in TOPIC_ORDER if topics.BY_ID[x][1] == slug and by_topic.get(x)]
    total = sum(len(by_topic[x]) for x in ids)
    n = 6 if len(ids) > 3 else 9
    secs = "".join(
        f'<section class="t-sec"><div class="head"><h2><a href="{topic_path(lang, x)}">{topic_name(x, lang)}</a></h2><a href="{topic_path(lang, x)}">{u["topic_all_n"].format(n=num(len(by_topic[x]), lang))} →</a></div>'
        f'<p class="muted">{TOPIC_TEXT[x][lang]}</p>{cards(by_topic[x][:n])}</section>' for x in ids)
    vis, crumb = crumbs(lang, [(t["nav_blog"], f"{PREFIX[lang]}/blog/"), (name, path)])
    chips = "".join(f'<a class="chip" href="{topic_path(lang, x)}">{topic_name(x, lang)}</a>' for x in ids)
    body = f"""<section class="wrap block page-head">{vis}<h1>{name}</h1><p class="lead">{u['count'].format(n=num(total, lang))}.</p>
<nav class="chips wraps" aria-label="{u['topics_h']}">{chips}</nav>{secs}</section>
{audit_band(lang)}"""
    desc = f"{name}. {u['topics_h']}: " + ", ".join(topic_short(x, lang) for x in ids) + "."
    return page(lang, full_title(u["list_title"].format(t=name)), desc, path, body, {l: rubric_path(l, slug) for l in LANGS}, [crumb], og_image=by_topic[ids[0]][0].pics[0])


def cases_page(lang, posts):
    """Cases by niche: a visitor looks for a business like their own."""
    t, p = T[lang], PREFIX[lang]
    items = {x.key: x for x in posts if x.kind == "case"}
    path = p + t["cases_path"]
    groups, used = [], set()
    for gid, name, keys in tools.CASE_GROUPS:
        found = [items[k] for k in keys if k in items]
        used |= {x.key for x in found}
        if found:
            groups.append((gid, name[lang], found))
    rest = [x for k, x in items.items() if k not in used]
    if rest:
        groups.insert(-1, ("other", {"uz": "Boshqa sohalar", "ru": "Другие ниши", "en": "Other industries"}[lang], rest))
    chips = "".join(f'<a class="chip" href="#{g}">{n} <small>{len(v)}</small></a>' for g, n, v in groups)
    secs = "".join(f'<section class="t-sec" id="{g}"><h2>{n}</h2>{cards(v)}</section>' for g, n, v in groups)
    vis, crumb = crumbs(lang, [(t["nav_cases"], path)])
    body = f'<section class="wrap block page-head">{vis}<h1>{t["cases_h"]}</h1><p class="lead">{t["cases_desc"]}</p><nav class="chips wraps">{chips}</nav>{secs}</section>{reviews_strip(lang)}{clients_block(lang)}{audit_band(lang)}'
    first = groups[0][2][0] if groups else None
    return page(lang, t["cases_title"], t["cases_desc"], path, body, {l: PREFIX[l] + T[l]["cases_path"] for l in LANGS}, [crumb], og_image=first.pics[0] if first else None)


# ---------- industries: one page that leads to the articles about each niche ----------

CPL = {i: (a, lo, hi) for i, a, lo, hi, _ in tools.CPL_BY_NICHE}
NICHE = {x["article"]: x for x in niches.NICHES}


def usd(v, lang):
    return "$" + (f"{v:.2f}" if lang == "en" else f"{v:.2f}".replace(".", ","))


def niche_alts():
    return {l: PREFIX[l] + niches.HUB[l]["path"] for l in LANGS}


def niches_page(lang):
    N, t, p = niches.HUB[lang], T[lang], PREFIX[lang]
    def item(x):
        a = KEYS[lang].get(x["article"])
        if not a:
            return ""
        facts = []
        if x["cpl"]:
            facts.append(f'<span><b>{usd(CPL[x["cpl"]][0], lang)}</b> {N["cpl"].lower()}, {N["avg"]}</span>')
        n = sum(k in KEYS[lang] for k in x["cases"])
        if n:
            facts.append("<span>" + (N["cases"](n) if callable(N["cases"]) else N["cases"].format(n=n)) + "</span>")
        return (f'<div class="svc niche"><h3><a href="{a.path}">{html.escape(x[lang]["name"])}</a></h3><p>{html.escape(x[lang]["line"])}</p>'
                f'{f"""<p class="n-facts">{"".join(facts)}</p>""" if facts else ""}<p class="svc-more">{N["more"]} →</p></div>')
    def own(o):
        """A card of an industry that has its own page."""
        facts = []
        if o["cpl"]:
            facts.append(f'<span><b>{usd(CPL[o["cpl"]][0], lang)}</b> {N["cpl"].lower()}, {N["avg"]}</span>')
        n = sum(k in KEYS[lang] for k in o["cases"])
        if n:
            facts.append("<span>" + (N["cases"](n) if callable(N["cases"]) else N["cases"].format(n=n)) + "</span>")
        return (f'<div class="svc niche"><h3><a href="{offer_path(lang, o["id"])}">{offer_name(lang, o["id"])}</a></h3><p>{html.escape(o[lang]["card"])}</p>'
                f'{f"""<p class="n-facts">{"".join(facts)}</p>""" if facts else ""}<p class="svc-more">{N["more"]} →</p></div>')
    pages = [o for o in OFFER.values() if o["kind"] == "niche"]
    covered = {o.get("article") for o in pages}
    main = "".join(own(o) for o in pages) + "".join(item(x) for x in niches.NICHES if not x.get("more") and x["article"] not in covered)
    other = "".join(item(x) for x in niches.NICHES if x.get("more") and x["article"] not in covered)
    src = KEYS[lang].get(tools.CPL_KEY)
    note = html.escape(N["note"]).replace("{link}", f'<a href="{src.path}">{html.escape(N["link"])}</a>' if src else html.escape(N["link"]))
    vis, crumb = crumbs(lang, [(N["nav"], p + N["path"])])
    body = f"""<section class="wrap block page-head">{vis}<h1>{html.escape(N['h1'])}</h1><p class="lead">{html.escape(N['lead'])}</p>
<div class="grid3 svcs">{main}</div><p class="t-note">{note}</p>
{f'<h2 class="h-sm">{N["other_h"]}</h2><div class="grid3 svcs">{other}</div>' if other else ''}</section>
{audit_band(lang)}"""
    return page(lang, N["title"], N["desc"], p + N["path"], body, niche_alts(), [org_schema(lang), crumb], og_image=SHARE_PIC)


def niche_box(lang, key):
    """Our numbers and cases at the top of an article about marketing for one industry."""
    x = NICHE.get(key)
    if not x or (not x["cpl"] and not x["cases"]):
        return ""
    N, t = niches.HUB[lang], T[lang]
    facts = ""
    if x["cpl"]:
        a, lo, hi = CPL[x["cpl"]]
        facts = f'<div><small>{N["box_cpl"]}</small><b>{usd(a, lang)}</b></div>' + (f'<div><small>{N["box_range"]}</small><b>{usd(lo, lang)} – {usd(hi, lang)}</b></div>' if lo else "")
    page_id = next((o["id"] for o in OFFER.values() if o.get("article") == key), "")
    to = offer_path(lang, page_id) if page_id else svc_path(lang, x["svc"])
    # The titles of these cases name the client's sales or the time of work: in the box only the name of the case
    name = lambda c: c.title.split(":")[0] if c.key in ("keys-express-school", "keys-global-avenue", "keys-itops", "keys-dizayn-interyera") else c.title
    links = "".join(f'<li><a href="{KEYS[lang][k].path}">{html.escape(nb(name(KEYS[lang][k])))}</a></li>' for k in x["cases"] if k in KEYS[lang])
    return (f'<aside class="nbox"><h2>{N["box_h"] if facts else N["box_cases"]}</h2>{f"""<div class="n-row">{facts}</div>""" if facts else ""}{f"""<p>{N["box_cases"]}</p>""" if facts and links else ""}{f"<ul>{links}</ul>" if links else ""}'
            f'<div class="actions"><a class="btn small" href="{contact_link(lang)}" data-lead>{t["cta"]}</a><a class="n-svc" href="{to}">{N["box_btn_svc"]} →</a></div></aside>')


def useful_alts():
    return {l: PREFIX[l] + useful.PAGE[l]["path"] for l in LANGS}


def useful_page(lang):
    U, p = useful.PAGE[lang], PREFIX[lang]
    own = {"calc": p + tools.CALC[lang]["path"], "glossary": p + tools.GLOSSARY[lang]["path"]}
    def item(x):
        post = KEYS[lang].get(x["key"])
        path = own.get(x["key"]) or (post.path if post else "")
        return "" if not path else f'<a href="{path}"><b>{html.escape(x["name"][lang])}</b><span>{html.escape(x["line"][lang])}</span></a>'
    chips = "".join(f'<a class="chip" href="#{g["id"]}">{html.escape(g["name"][lang])}</a>' for g in useful.GROUPS)
    secs = "".join(f'<section class="t-sec" id="{g["id"]}"><h2>{html.escape(g["name"][lang])}</h2><div class="tools three">{"".join(item(x) for x in g["items"])}</div></section>' for g in useful.GROUPS)
    vis, crumb = crumbs(lang, [(U["nav"], p + U["path"])])
    body = f'<section class="wrap block page-head">{vis}<h1>{html.escape(U["h1"])}</h1><p class="lead">{html.escape(U["lead"])} {html.escape(U["free"])}</p><nav class="chips wraps">{chips}</nav>{secs}</section>{audit_band(lang)}'
    return page(lang, U["title"], U["desc"], p + U["path"], body, useful_alts(), [org_schema(lang), crumb], og_image=SHARE_PIC)


# ---------- useful pages: ad calculator and glossary ----------

def tool_alts(texts):
    return {l: PREFIX[l] + texts[l]["path"] for l in LANGS}


def tool_cards(lang, n_terms):
    p, C, G, U = PREFIX[lang], tools.CALC[lang], tools.GLOSSARY[lang], useful.PAGE[lang]
    return (f'<div class="tools three"><a href="{p}{C["path"]}"><b>{C["nav"]}</b><span>{C["h1"].split(": ")[-1].capitalize()}</span></a>'
            f'<a href="{p}{G["path"]}"><b>{G["nav"]}</b><span>{G["count"].format(n=num(n_terms, lang))}</span></a>'
            f'<a href="{p}{U["path"]}"><b>{U["nav"]}</b><span>{U["free"]}</span></a></div>')


CALC_JS = r"""<script>(function(){var f=document.getElementById('calc'),N=%s,t=%s,q=function(n){return f.elements[n]};
var en=document.documentElement.lang==='en';
function n(v){return Math.round(v).toString().replace(/\B(?=(\d{3})+$)/g,en?',':'\u00a0')}
function d(x){x=x.toString();return en?x:x.replace('.',',')}
function m(v){v=Math.round(v*100)/100;return '$'+(v<100?d(v%%1?v.toFixed(2):v):n(v))}
function set(id,v){document.getElementById(id).textContent=v}
function run(){var k=q('niche').value,own=k==='own',r=own?[+q('cpl').value]:N[k],b=Math.max(0,+q('budget').value||0),c=Math.min(100,Math.max(0,+q('conv').value||0))/100,o=Math.max(0,+q('check').value||0);
document.getElementById('c-own').hidden=!own;if(!r[0]||r[0]<=0){['c-leads','c-sales','c-cac'].forEach(function(i){set(i,'—')});['c-range','c-money'].forEach(function(i){document.getElementById(i).hidden=true});return}
var l=b/r[0],s=l*c;set('c-leads',n(l));set('c-sales',s<10?d(Math.round(s*10)/10):n(s));set('c-cac',s?m(b/s):'—');
var g=document.getElementById('c-range');g.hidden=!r[1];if(r[1])g.textContent=t.h+': '+t.r.replace('{a}',n(b/r[2])).replace('{b}',n(b/r[1]));
document.getElementById('c-money').hidden=!(o&&s);if(o&&s){set('c-rev',m(s*o));set('c-back',m(s*o/b))}}
f.addEventListener('input',run);f.addEventListener('submit',function(e){e.preventDefault()});run()})()</script>"""


def calc_page(lang, by_key):
    C, p = tools.CALC[lang], PREFIX[lang]
    money = lambda v: "$" + (f"{v:.2f}".replace(".", ",") if lang != "en" else f"{v:.2f}")
    opts = "".join(f'<option value="{i}"{" selected" if i == "clinic" else ""}>{x[lang]}</option>' for i, _, _, _, x in tools.CPL_BY_NICHE) + f'<option value="own">{C["own"]}</option>'
    field = lambda name, label, value, extra="", top="": f'<label{extra}>{label}<input name="{name}" type="number" inputmode="decimal" min="0"{top} step="any" value="{value}"></label>'
    avg = {i: a for i, a, _, _, _ in tools.CPL_BY_NICHE}["clinic"]
    out = lambda i, label, v: f'<div><span>{label}</span><b id="{i}">{v}</b></div>'
    form = (f'<form id="calc" class="calc"><div class="c-in"><label>{C["niche"]}<select name="niche">{opts}</select></label>'
            + field("cpl", C["own_cpl"], "1", ' id="c-own" hidden') + field("budget", C["budget"], 500) + field("conv", C["conv"], 5, top=' max="100"') + field("check", C["check"], "")
            + f'</div><div class="c-out" aria-live="polite">{out("c-leads", C["leads"], num(round(500 / avg), lang))}<p id="c-range" hidden></p>{out("c-sales", C["sales"], num(round(500 / avg * .05), lang))}{out("c-cac", C["cac"], money(avg / .05))}'
            f'<div id="c-money" hidden>{out("c-rev", C["rev"], "")}{out("c-back", C["back"], "")}</div>'
            f'<a class="btn" href="{contact_link(lang)}" data-lead>{T[lang]["cta"]}</a></div></form>')
    head = "".join(f"<th>${num(b, lang)}</th>" for b in tools.CALC_BUDGETS)
    rows = "".join(f"<tr><td>{x[lang]}</td><td>{money(a)}</td>" + "".join(f"<td>{num(round(b / a), lang)}</td>" for b in tools.CALC_BUDGETS) + "</tr>" for _, a, _, _, x in tools.CPL_BY_NICHE)
    src = by_key.get(tools.CPL_KEY)
    link = f'<a href="{src.path}">{C["link"]}</a>' if src else C["link"]
    how = "".join(f"<li>{x.format(link=link)}</li>" for x in C["how"])
    vis, crumb = crumbs(lang, [(T[lang]["nav_blog"], p + "/blog/"), (C["nav"], p + C["path"])])
    js = CALC_JS % (json.dumps({i: [a, lo, hi] for i, a, lo, hi, _ in tools.CPL_BY_NICHE}), json.dumps({"h": C["range_h"], "r": C["range"]}, ensure_ascii=False))
    body = f"""<section class="wrap block page-head">{vis}<h1>{C['h1']}</h1><p class="lead">{C['p']}</p>{form}
<div class="prose calc-more"><h2>{C['table_h']}</h2><p>{C['table_p']}</p><div class="table"><table><thead><tr><th>{C['th_niche']}</th><th>{C['th_cpl']}</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>
<h2>{C['how_h']}</h2><ul>{how}</ul></div></section>{js}
{audit_band(lang)}"""
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": C["h1"], "url": BASE + p + C["path"], "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
           "inLanguage": lang, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": ORG_ID}}
    return page(lang, C["title"], C["desc"], p + C["path"], body, tool_alts(tools.CALC), [app, crumb], og_image=SHARE_PIC)


TERM = {
    "ru": (r"^Что такое (.+?)(?=[:,?.—–(]| – |$)", r"^([^:,?—–(]{2,45}?)(?: —|:|,)? что это\b"),
    "uz": (r"^([^:?,—–(]{2,45}?) nima(?=[?:,\s—–.]|$)",),
    "en": (r"^What (?:is|are) (?:an? |the )?(.+?)(?=[:,?—–(]|\.(?!\w)|$)",),
}
# "X and how to use it", "X va…": only X is the term. Uzbek "if…" and "for…" phrases are questions, not terms.
TERM_TAIL = {"ru": r"\s+(?:и (?:как|зачем|кому|нужен|нужна|чем|почему|в чём|какой|для|есть ли)\b.*|простыми словами.*)$", "uz": r"\s+(?:va|bu|o‘zi|kim va)$", "en": r"\s+(?:and (?:how|why|does|when|what|who|do|where|the rules|a declaration)\b.*|in simple terms.*)$"}
TERM_BAD = {"ru": r"^(?:как|почему|где|сколько) ", "uz": r"(?:sa|sangiz|uchun|paytida|biznesga|sababi|nega.*|sotuvchi|beruvchi|egasi)$|\bnega\b|\b(?:kechiksa|qilsa)\b", "en": r"^(?:difference|standard|best) "}


def glossary_terms(lang, by_topic):
    """[(term, article)] from the articles that explain one term."""
    out = {}
    for tid, group in by_topic.items():
        if tid in tools.GLOSSARY_SKIP:
            continue
        for x in group:
            m = next((m for m in (re.match(r, x.title, re.I) for r in TERM[lang]) if m), None)
            if not m:
                continue
            term = re.sub(TERM_TAIL[lang], "", m.group(1).strip(), flags=re.I).strip()
            if 2 <= len(term) <= 45 and not re.search(TERM_BAD[lang], term, re.I):
                if not re.match(r"[a-z]+[A-Z0-9.]", term):      # eBay, iMovie, my.gov.uz keep their own spelling
                    term = term[0].upper() + term[1:]
                out.setdefault(term.lower(), (term, x))
    return sorted(out.values(), key=lambda v: re.sub(r"[^\w ]", "", v[0].lower().replace("ё", "е")))


def glossary_page(lang, by_topic):
    G, p = tools.GLOSSARY[lang], PREFIX[lang]
    terms, groups = glossary_terms(lang, by_topic), {}
    for term, x in terms:
        ch = term[0].upper().replace("Ё", "Е")
        groups.setdefault("0–9" if ch.isdigit() else ch, []).append((term, x))
    letters = "".join(f'<a href="#l{i}">{a}</a>' for i, a in enumerate(groups))
    lists = "".join(f'<section class="gl"><h2 id="l{i}">{a}</h2><ul>{"".join(f"<li><a href={chr(34)}{x.path}{chr(34)}>{html.escape(w)}</a></li>" for w, x in v)}</ul></section>' for i, (a, v) in enumerate(groups.items()))
    vis, crumb = crumbs(lang, [(T[lang]["nav_blog"], p + "/blog/"), (G["nav"], p + G["path"])])
    body = f'<section class="wrap block page-head index">{vis}<h1>{G["h1"]}</h1><p class="lead">{G["desc"]} {G["count"].format(n=num(len(terms), lang))}.</p>{search_form(lang, True)}<p class="letters">{letters}</p>{lists}</section>{audit_band(lang)}'
    return page(lang, G["title"], G["desc"], p + G["path"], body, tool_alts(tools.GLOSSARY), [crumb], og_image=SHARE_PIC)


def post_alts(post, by_key):
    return {l: by_key[l][post.key].path for l in LANGS if post.key in by_key[l]}


def article_body(post):
    """The text with small copies for its pictures and one more photo in the middle of a long article."""
    text = re.sub(r'<img src="([^"]+)" alt="([^"]*)" loading="lazy" decoding="async"[^>]*>',
                  lambda m: own_pic(m.group(1), html.unescape(m.group(2))).big(), post.body)
    heads = [m.start() for m in re.finditer(r'<h2 id=', text)]
    tip, lang = "", post.lang
    own = OFFER_OF.get(post.key)
    if post.kind != "case" and own:
        tip = (offer_path(lang, own), OFFER[own][lang]["h1"])
    elif post.kind != "case" and post.topic in CALC_TOPICS:
        tip = (PREFIX[lang] + tools.CALC[lang]["path"], tools.CALC[lang]["tip"])
    elif post.kind != "case" and TOPIC_SVC.get(post.topic):
        tip = (svc_path(lang, TOPIC_SVC[post.topic]), SVC[TOPIC_SVC[post.topic]][lang]["name"])
    if tip and len(heads) >= 4:
        text = text[:heads[2]] + f'<p class="tip"><a href="{tip[0]}">{tip[1]} →</a></p>\n' + text[heads[2]:]
        heads = [m.start() for m in re.finditer(r'<h2 id=', text)]
    if len(post.pics) > 1 and '<figure class="illus">' not in text and len(heads) >= 5 and post.words >= 600:
        at = heads[len(heads) // 2]
        text = text[:at] + f'<figure class="illus photo">{post.pics[1].big()}</figure>\n' + text[at:]
    return text


CASE_WORDS = {
    "uz": {"want": "Menga ham shunday kerak", "want_h": "Biznesingiz uchun ham shunday qilaylikmi?", "svc": "Xizmat: {s}", "niche": "Shu soha uchun marketing"},
    "ru": {"want": "Хочу так же", "want_h": "Хотите так же для своего бизнеса?", "svc": "Услуга: {s}", "niche": "Маркетинг для этой ниши"},
    "en": {"want": "I want the same", "want_h": "Want the same for your business?", "svc": "Service: {s}", "niche": "Marketing for this industry"},
}


def article(post, by_key, around):
    t, u, lang = T[post.lang], UI[post.lang], post.lang
    cta, p = contact_link(lang), PREFIX[lang]
    case = post.kind == "case"
    toc = ""
    if len(post.toc) >= 3:
        # Closed on a phone, open in the side column of a wide screen
        toc = (f'<details class="toc"><summary>{u["toc"]} <small>{u["toc_n"].format(n=len(post.toc))}</small></summary><ol>'
               + "".join(f'<li><a href="#{i}">{html.escape(x)}</a></li>' for i, x in post.toc)
               + "</ol></details><script>if(innerWidth>1040)document.querySelector('.toc').open=true</script>")
    if case:
        path = [(t["nav_cases"], p + t["cases_path"]), (post.title, post.path)]
    else:
        path = [(t["nav_blog"], f"{p}/blog/"), (topic_name(post.topic, lang), topic_path(lang, post.topic)), (post.title, post.path)]
    vis, crumb = crumbs(lang, path)
    updated = f'<span>{u["updated"]}: <time datetime="{post.updated.isoformat()}">{fmt_date(post.updated, lang)}</time></span>' if post.updated and post.updated != post.date else ""
    svc, own = TOPIC_SVC.get(post.topic), OFFER_OF.get(post.key)
    side = (f'<div class="side-cta"><b>{u["side_h"]}</b><p>{u["side_p"]}</p><a class="btn small" href="{cta}" data-lead>{t["cta"]}</a>'
            + (f'<a class="side-svc" href="{offer_path(lang, own)}">{offer_name(lang, own)} →</a>' if own else f'<a class="side-svc" href="{svc_path(lang, svc)}">{SVC[svc][lang]["name"]} →</a>' if svc else "")
            + (f'<a class="side-svc" href="{p}{tools.CALC[lang]["path"]}">{tools.CALC[lang]["tip"]} →</a>' if post.topic in CALC_TOPICS and post.kind != "case" else "") + "</div>")
    strip, cta_h, cta_more = "", t["post_cta_h"], ""
    if case and post.key in cases_data.CASES:
        K, W = cases_data.CASES[post.key], CASE_WORDS[lang]
        numbers = "".join(f"<div><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in K["stats"].get(lang, []))
        first = SVC[K["svc"][0]][lang]["name"]
        art = KEYS[lang].get(K["niche_article"])
        strip = (f'<div class="c-top"><p class="c-facts">{html.escape(K["facts"][lang])}</p>{f"""<div class="c-nums">{numbers}</div>""" if numbers else ""}'
                 f'<div class="actions"><a class="btn small" href="{cta}" data-lead>{W["want"]}</a><a class="btn small ghost" href="{svc_path(lang, K["svc"][0])}">{W["svc"].format(s=first)}</a></div></div>')
        cta_h, cta_more = W["want_h"], f'<a class="n-svc" href="{art.path}">{W["niche"]} →</a>' if art else ""
    prev, nxt = around
    steps = "".join(f'<a class="{c}" href="{x.path}"><small>{lab}</small>{html.escape(nb(x.title))}</a>' for c, x, lab in (("pn-prev", prev, u["prev_post"]), ("pn-next", nxt, u["next_post"])) if x)
    more = f'<div class="near"><h2 class="h-sm">{u["more_links"]}</h2><ul class="lines cols">{"".join(line(x) for x in post.near)}</ul></div>' if post.near else ""
    hero = post.pics[0]
    body = f"""
<article class="wrap post">
  <div class="post-head">{vis}
  <h1>{html.escape(nb(post.title))}</h1>
  <p class="stand">{html.escape(post.description)}</p>
  <p class="by"><a href="{p}{EDITORIAL[lang]['path']}">{u['editors']}</a><time datetime="{post.date.isoformat()}">{fmt_date(post.date, lang)}</time>{updated}<span>{post.minutes} {t['min_read']}</span></p></div>
  <figure class="hero-pic">{hero.big(True)}</figure>
  {strip}
  <div class="side">{toc}{side}</div>
  <div class="prose">{niche_box(lang, post.key)}{article_body(post)}</div>
  <div class="post-end">
  <p class="share"><button type="button" data-share>{u['share']}</button><button type="button" data-copy data-done="{u['copied']}">{u['copy']}</button><a href="{tg_url()}" target="_blank" rel="noopener nofollow">{u['found_error']}</a></p>
  <aside class="post-cta"><h2>{cta_h}</h2><p>{t['post_cta_p']}</p><div class="actions"><a class="btn" href="{cta}" data-lead>{t['cta']}</a>{cta_more}</div></aside></div>
</article>
<section class="wrap block after"><div class="head"><h2>{t['cases_h'] if case else u['read_next']}</h2><a href="{path[-2][1]}">{html.escape(path[-2][0])} →</a></div>{cards(post.next)}{more}
{f'<nav class="prevnext">{steps}</nav>' if steps else ''}</section>
"""
    iso = lambda d: d.isoformat() + "T09:00:00+05:00"
    w, h = hero.size
    schema = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": post.title,
        "description": post.description,
        "image": {"@type": "ImageObject", "url": BASE + hero.src, "width": w, "height": h},
        "datePublished": iso(post.date),
        "dateModified": iso(post.updated or post.date),
        "inLanguage": lang,
        "articleSection": post.label,
        "wordCount": post.words,
        "mainEntityOfPage": BASE + post.path,
        "author": {"@type": "Organization", "name": SITE["name"], "url": BASE + p + EDITORIAL[lang]["path"]},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": SITE["name"], "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/logo.png"}},
    }
    head = (f'<meta property="article:published_time" content="{iso(post.date)}">\n<meta property="article:modified_time" content="{iso(post.updated or post.date)}">\n'
            f'<meta property="article:section" content="{html.escape(post.label)}">')
    return page(lang, full_title(post.title), post.description, post.path, body, post_alts(post, by_key), [schema, crumb], "article", hero, head)


# ---------- company and editorial pages ----------

def company_page(lang, total):
    C, u, t, p = COMPANY[lang], UI[lang], T[lang], PREFIX[lang]
    phone = SITE["contacts"]["phone"]
    tel = f'<a href="tel:{re.sub(r"[^0-9+]", "", phone)}">{phone}</a>'
    rows = "".join(f"<tr><th>{html.escape(a)}</th><td>{html.escape(b)}</td></tr>" for a, b in C["rows"]) + f'<tr><th>{u["phone"]}</th><td>{tel}</td></tr>'
    links = "".join(f'<li><a href="{a}">{b}</a></li>' for a, b in (
        (p + HUB[lang]["path"], t["nav_services"]), (p + t["cases_path"], t["nav_cases"]), (p + reviews.PAGE[lang]["path"], reviews.PAGE[lang]["nav"]), (p + EDITORIAL[lang]["path"], u["editorial_link"]), (p + PRIVACY[lang]["path"], PRIVACY[lang]["link"])))
    vis, crumb = crumbs(lang, [(u["company_link"], p + C["path"])])
    body = f"""<section class="wrap block page-head company">{vis}<h1>{C['h1']}</h1><p class="lead">{C['p']}</p>
<div class="co-grid"><div><h2>{C['table_h']}</h2><table class="req" id="req"><tbody>{rows}</tbody></table>
<p><button class="btn small" type="button" data-copy="req" data-done="{C['copied']}">{C['copy']}</button></p>
<h2>{C['bank_h']}</h2><p>{C['bank'].format(phone=tel)}</p></div>
<div class="co-side"><div class="svc"><h2>{C['client_h']}</h2><p>{C['client']}</p><a class="btn small" href="{contact_link(lang)}" data-lead>{C['client_btn']}</a></div>
<div class="svc"><h2>{C['ads_h']}</h2><p>{C['ads'].format(n=num(total, lang))}</p><a class="btn small" href="{tg_url()}" target="_blank" rel="noopener">{C['ads_btn']}</a></div>
<div class="svc"><h2>{C['links_h']}</h2><ul class="lines">{links}</ul></div></div></div></section>
{contact_block(lang)}{location_block(lang)}"""
    return page(lang, C["title"], C["desc"], p + C["path"], body, company_alts(), [org_schema(lang), crumb], og_image=SHARE_PIC)


def editorial_page(lang):
    E, p = EDITORIAL[lang], PREFIX[lang]
    fill = dict(company=p + COMPANY[lang]["path"], tg=tg_url(), tgname=SITE["contacts"]["telegram"].lstrip("@"))
    secs = "".join(f"<h2>{a}</h2><p>{b.format(**fill)}</p>" for a, b in E["sections"])
    vis, crumb = crumbs(lang, [(T[lang]["nav_blog"], p + "/blog/"), (E["h1"], p + E["path"])])
    body = f'<section class="wrap block page-head privacy">{vis}<h1>{E["h1"]}</h1><p class="lead">{E["desc"]}</p>{secs}</section>'
    return page(lang, E["title"], E["desc"], p + E["path"], body, editorial_alts(), [crumb])


def rss(lang, posts):
    p = PREFIX[lang]
    items = "".join(
        f"<item><title>{html.escape(x.title)}</title><link>{BASE}{x.path}</link><guid>{BASE}{x.path}</guid>"
        f"<pubDate>{datetime.combine(x.date, datetime.min.time()).strftime('%a, %d %b %Y 09:00:00 +0500')}</pubDate>"
        f"<category>{html.escape(x.label)}</category><description>{html.escape(x.description)}</description></item>"
        for x in posts[:50]
    )
    return (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{SITE["name"]}</title>'
            f'<link>{BASE}{p}/blog/</link><atom:link href="{BASE}{p}/rss.xml" rel="self" type="application/rss+xml"/><description>{html.escape(UI[lang]["blog_p"])}</description>'
            f"<language>{lang}</language>{items}</channel></rss>")


def sitemaps(posts, by_topic):
    """{file name: xml}: the main pages, then the articles of each language, newest first. sitemap.xml lists these files."""
    urlset = lambda rows: ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                           + "\n".join(f"<url><loc>{BASE}{u}</loc>{f'<lastmod>{d.isoformat()}</lastmod>' if d else ''}</url>" for u, d in rows) + "\n</urlset>\n")
    newest = lambda items: max((x.updated or x.date for x in items), default=None)
    main = []
    for l in LANGS:
        p = PREFIX[l]
        main += [(p + "/", None), (p + "/blog/", newest(posts[l])), (p + T[l]["cases_path"], None), (p + LEAD[l]["path"], None), (p + HUB[l]["path"], None),
                 (p + niches.HUB[l]["path"], None), (p + reviews.PAGE[l]["path"], None), (p + useful.PAGE[l]["path"], None),
                 *[(svc_path(l, x["id"]), None) for x in SERVICES], *[(offer_path(l, x), None) for x in OFFER], (p + tools.CALC[l]["path"], None), (p + tools.GLOSSARY[l]["path"], None), (p + COMPANY[l]["path"], None), (p + EDITORIAL[l]["path"], None), (p + PRIVACY[l]["path"], None)]
        for tid in TOPIC_ORDER:
            if by_topic[l].get(tid):
                main += [(topic_path(l, tid), newest(by_topic[l][tid])), (index_path(l, tid), newest(by_topic[l][tid]))]
        main += [(rubric_path(l, r), None) for r, _ in RUBRICS if any(topics.BY_ID[x][1] == r for x in by_topic[l])]
    files = {"main.xml": (urlset(main), None)}
    for l in LANGS:
        rows = [(x.path, x.updated or x.date) for x in posts[l]]
        files[f"{l}.xml"] = (urlset(sorted(rows, key=lambda r: r[1], reverse=True)), newest(posts[l]))
    index = ('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
             + "\n".join(f"<sitemap><loc>{BASE}/sitemaps/{f}</loc>{f'<lastmod>{d.isoformat()}</lastmod>' if d else ''}</sitemap>" for f, (_, d) in files.items()) + "\n</sitemapindex>\n")
    return index, {f: x for f, (x, _) in files.items()}


def write(rel, text):
    f = DIST / rel.lstrip("/")
    if rel.endswith("/"):
        f = f / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    if ROOT_PATH and f.suffix == ".html":
        text = re.sub(r'(href|src)="/(?!/)', rf'\1="{ROOT_PATH}/', text)
    f.write_text(text, encoding="utf-8")


def main_articles(tid, items, central, texts):
    """Six articles a topic page opens with: the hand-picked ones, then those other articles lead to, one of a kind («Стоимость лида для…» once)."""
    here, out, kinds = {x.key: x for x in items}, [], set()
    for k in [k for k in topics.MAIN_KEYS.get(tid, []) if k in here] + sorted(here, key=lambda k: (-central.get(k, 0), k)):
        title = texts[k]["t"].lower()
        words = re.findall(r"\w+", title)
        kind = {" ".join(words[:2])} | {w for w in words[:1] if re.match(r"[a-z]", w)} | set(re.findall(r"скачать|бесплатно|10 примеров|регистрация", title))
        if here[k] not in out and (not kind & kinds or k in topics.MAIN_KEYS.get(tid, [])):
            out.append(here[k]); kinds |= kind
        if len(out) == 6:
            break
    return out


def link_posts(posts, by_key, by_topic):
    """Topics, pictures and links between articles. All of it is worked out on the Russian texts, which every article has."""
    ru = by_key["ru"]
    for lang in LANGS:
        for x in posts[lang]:
            if x.kind != "case":
                src = ru.get(x.key, x)
                x.topic = src.topic if src.topic in topics.BY_ID else topics.TOPIC_OF.get(x.key) or topics.guess(src.title, ", ".join(src.tags), src.rubric)
                by_topic[lang].setdefault(x.topic, []).append(x)
    base = {k: by_key["uz"].get(k) for k in by_key["uz"]}
    base.update(ru)
    chosen = photos.assign([(k, x.title, ", ".join(x.tags), x.topic or "case", x.photo, x.own)
                            for k, x in sorted(base.items(), key=lambda i: (i[1].date, i[1].weight, i[0]))])
    texts = {k: {"t": x.title, "g": ", ".join(x.tags), "d": x.description, "topic": x.topic} for k, x in base.items() if x.kind != "case"}
    found = {}
    for lang in LANGS:
        have = frozenset(k for k in texts if k in by_key[lang])
        if have not in found:
            found[have] = related.build({k: texts[k] for k in have})
        pick, near, _ = found[have]
        central = {}
        for k in near:
            for o in near[k][:8]:
                if texts[o]["topic"] == texts[k]["topic"]:
                    central[o] = central.get(o, 0) + 1
        MAIN[lang] = {tid: main_articles(tid, items, central, texts) for tid, items in by_topic[lang].items()}
        cases = [x for x in posts[lang] if x.kind == "case"]
        group = lambda x: cases_data.CASES.get(x.key, {}).get("group")
        for i, x in enumerate(cases):
            rest = cases[i + 1:] + cases[:i]
            x.next = ([y for y in rest if group(y) and group(y) == group(x)][:3] + rest)
            x.next = list(dict.fromkeys(x.next))[:6]
        for k in have:
            x = by_key[lang][k]
            x.next = [by_key[lang][o] for o in pick[k]]
            x.near = [by_key[lang][o] for o in near[k] if o not in pick[k]][:6]
        for x in posts[lang]:
            cover = f"/img/cases/num/{x.key}-{lang}.jpg"
            if x.kind == "case" and not x.own and cover in OWN_PICS:
                x.own, x.own_alt = cover, x.title
            x.pics = [own_pic(x.own, getattr(x, "own_alt", "") or x.title)] if x.own else [pool_pic(p, lang) for p in chosen.get(x.key, [])]
            if not x.pics:
                x.pics = [SHARE_PIC]
        # One picture once under an article: an article with a repeated picture moves from the cards to the list of links
        for k in have:
            x = by_key[lang][k]
            seen, keep, rest = {x.pics[0].src}, [], []
            for y in x.next + x.near:
                (rest if y.pics[0].src in seen or len(keep) == 6 else keep).append(y)
                seen.add(y.pics[0].src)
            x.next, x.near = keep, rest


# The five articles the blog opens with: what clients ask most often
START = ["target-reklama-narxi-ozbekistonda", "lid-narxi-sohalar-boyicha", "instagram-kontent-reja", "oyiga-nechta-reels-kerak", "smm-xizmati-narxi", "shaxsiy-brend-qayerdan-boshlash"]
SHARE_PIC = Pic("/share.jpg", size=(1200, 630), alt=SITE["name"])
KEYS, MAIN = {}, {}


def main():
    try:
        posts = load_posts()
    except ValueError as e:
        sys.exit(f"BUILD FAILED: {e}")
    by_key = {lang: {p.key: p for p in posts[lang]} for lang in LANGS}
    by_topic = {lang: {} for lang in LANGS}
    KEYS.update(by_key)
    link_posts(posts, by_key, by_topic)
    for k in {k for l in LANGS for k in by_key[l]}:
        x = by_key["ru"].get(k)
        if x and x.kind != "case":
            OFFER_OF[k] = offer_for(x.slug)
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "static", DIST)
    (DIST / ".nojekyll").write_text("")
    host = re.sub(r"^https?://", "", BASE).split("/")[0]
    if not host.endswith(".github.io"):
        # GitHub Pages reads the custom domain from this file.
        (DIST / "CNAME").write_text(host + "\n")
    for lang in LANGS:
        p, items = PREFIX[lang], posts[lang]
        topic_ids = [x for x in TOPIC_ORDER if by_topic[lang].get(x)]
        js = app_js(lang, topic_ids)
        _JS_VERSION[lang] = asset_version(js.encode())
        write(f"/js/{lang}.js", js)
        place = {tid: i for i, tid in enumerate(topic_ids)}
        top = set(START) | {x.key for v in MAIN[lang].values() for x in v}
        write(f"/search/{lang}.json", json.dumps([[x.title, x.slug, place.get(x.topic, len(topic_ids))] + ([1] if x.key in top else []) for x in items], ensure_ascii=False, separators=(",", ":")))
    for lang in LANGS:
        p, items = PREFIX[lang], posts[lang]
        write(f"{p}/", home(lang, items, by_topic[lang]))
        write(f"{p}/blog/", blog_hub(lang, items, by_topic[lang]))
        for r in sorted({topics.BY_ID[x][1] for x in by_topic[lang]}):
            write(rubric_path(lang, r), rubric_page(lang, r, by_topic[lang]))
        order = {}
        for tid, group in by_topic[lang].items():
            for path, text in topic_pages(lang, tid, group, by_topic[lang]):
                write(path, text)
            write(index_path(lang, tid), topic_index(lang, tid, group))
            for i, x in enumerate(group):
                order[x.key] = (group[i + 1] if i + 1 < len(group) else None, group[i - 1] if i else None)
        write(f"{p}{T[lang]['cases_path']}", cases_page(lang, items))
        write(f"{p}/rss.xml", rss(lang, items))
        write(p + LEAD[lang]["path"], lead_page(lang))
        write(p + PRIVACY[lang]["path"], privacy_page(lang))
        write(p + COMPANY[lang]["path"], company_page(lang, sum(len(g) for g in by_topic[lang].values())))
        write(p + EDITORIAL[lang]["path"], editorial_page(lang))
        write(p + tools.CALC[lang]["path"], calc_page(lang, by_key[lang]))
        write(p + tools.GLOSSARY[lang]["path"], glossary_page(lang, by_topic[lang]))
        write(p + HUB[lang]["path"], services_hub(lang, by_key[lang]))
        write(p + reviews.PAGE[lang]["path"], reviews_page(lang))
        write(p + niches.HUB[lang]["path"], niches_page(lang))
        write(p + useful.PAGE[lang]["path"], useful_page(lang))
        for v in reviews.VIDEOS:
            write(f"/video/{v['id']}.{lang}.vtt", subtitles(v, LANGS.index(lang)))
        for sv in SERVICES:
            write(svc_path(lang, sv["id"]), service_page(lang, sv["id"], by_key[lang]))
        for oid in OFFER:
            write(offer_path(lang, oid), offer_page(lang, oid, by_key[lang]))
        for x in items:
            write(x.path, article(x, by_key, order.get(x.key, (None, None))))
    index, files = sitemaps(posts, by_topic)
    write("/sitemap.xml", index)
    for name, text in files.items():
        write(f"/sitemaps/{name}", text)
    write("/robots.txt", f"User-agent: *\nDisallow: /search/\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    nf = "".join(f'<h2>{UI[l]["nf_h"]}</h2><p>{UI[l]["nf_p"]}</p><div class="chips wraps">{topic_chips(l, by_topic[l], limit=8)}</div>' for l in LANGS)
    write("/404.html", page("uz", "404 — " + SITE["name"], T["uz"]["notfound"], "/404.html",
                            f'<section class="wrap block page-head nf"><h1>404</h1>{search_form("uz", True)}{nf}</section>', {}, robots="noindex"))
    keys = {lang: set(by_key[lang]) for lang in LANGS}
    every = set().union(*keys.values())
    missing = [f"{k} (no {', '.join(l for l in LANGS if k not in keys[l])})" for k in sorted(every) if any(k not in keys[l] for l in LANGS)]
    print("OK: " + ", ".join(f"{len(posts[l])} {l}" for l in LANGS) + f" posts -> {DIST}")
    if photos.LOST:
        print(f"WARNING: photos without files in static/p: {', '.join(photos.LOST[:10])}")
    if missing:
        # Most articles about signing in to apps have no English version on purpose: only the count and the freshest names
        fresh = sorted(missing, key=lambda m: max(by_key[l][m.split(" ")[0]].date for l in LANGS if m.split(" ")[0] in by_key[l]), reverse=True)
        print(f"WARNING: posts missing a language version: {len(missing)}; newest: " + "; ".join(fresh[:12]))


if __name__ == "__main__":
    main()
