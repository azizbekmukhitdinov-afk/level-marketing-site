#!/usr/bin/env python3
"""Ad landing pages for niches: static/<slug>/index.html, made from the /agentlik/ page (same style, form and script).

Run `python3 landings.py`, then build.py. The CSS and the form script are read from static/agentlik/index.html on every run,
so a fix in the phone check there reaches these pages after a rerun. Pages are noindex: they are for ads only."""
import re
from pathlib import Path

ROOT = Path(__file__).parent / "static"
SRC = (ROOT / "agentlik" / "index.html").read_text()
CSS = re.search(r"<style>(.*?)</style>", SRC, re.S).group(1).replace("url(manrope.woff2)", "url(/agentlik/manrope.woff2)")
JS = re.search(r"<script>(.*?)</script>\s*</body>", SRC, re.S).group(1)

EXTRA = """
@font-face{font-family:Manrope;src:url(/agentlik/manrope-cyr.woff2) format("woff2");font-weight:600 800;font-display:swap;unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
.hero{text-align:left;padding:72px 0 56px}.hero .w{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
.hero h1{font-size:52px;margin:0 0 22px}.hero .sub{font-size:19px;margin:0 0 30px}
.hero .pill{margin:0 0 22px;font-size:15px;padding:9px 18px}
.pic{position:relative;max-width:420px;width:100%;margin:0 auto}
.pic img{width:100%;height:auto;border-radius:28px;border:1px solid rgba(141,255,74,.35)}
.chip{position:absolute;display:flex;gap:12px;align-items:center;background:#fbfaf5;color:#0c1420;border-radius:16px;padding:11px 16px;box-shadow:0 12px 34px rgba(0,0,0,.45);font-size:14px;line-height:1.3}
.chip i{flex:none;width:30px;height:30px;border-radius:9px;background:var(--neon);font:800 16px/30px Manrope,system-ui,sans-serif;text-align:center}
.chip b{display:block;font-weight:800}.chip span{color:#5b6570;font-size:12.5px}
.c1{left:-34px;top:5%}.c2{right:-26px;bottom:9%}.stamp{left:24px;bottom:-20px;background:var(--neon);font-weight:800;font-size:17px;transform:rotate(-4deg);padding:12px 20px;border-radius:12px}
.proof{max-width:960px;margin:0 auto}.proof .stats{grid-template-columns:repeat(3,1fr)}
.proof p.t{max-width:760px;margin:24px auto 0;text-align:center;font-size:18px;line-height:1.6;color:#cfd3d7}.proof p.t b{color:#fff}
.note{text-align:center;color:var(--mut);font-size:13.5px;margin-top:12px}
@media(max-width:820px){.hero .w{grid-template-columns:1fr;gap:40px}.pic{max-width:330px}.c1{left:-10px}.c2{right:-10px}}
@media(max-width:640px){.hero{padding:36px 0 44px}.hero .btn{text-align:center}.hero h1{font-size:34px}.hero .sub{font-size:17px;margin-bottom:24px}.proof .stats{gap:8px}.proof .stat{padding:18px 4px}.proof .stat b{font-size:21px}.proof .stat span{font-size:12.5px}.proof p.t{font-size:16px}}
.logo{filter:none}.top .btn{display:inline-flex;align-items:center;min-height:44px}
@media(hover:none){.btn:hover{transform:none;box-shadow:none}}
/* Phones: buttons jump to the form at once (a smooth scroll over the whole page took 1.3 s), the page is a fifth shorter */
@media(max-width:820px){html{scroll-behavior:auto}.top{background:#060608}.chip{box-shadow:0 6px 16px rgba(0,0,0,.4)}}
@media(max-width:640px){
.top .w{height:60px}#form{scroll-margin-top:60px}
section{padding:18px 0}.h{margin-bottom:18px}.k{margin-bottom:6px}
.hero{padding:24px 0 36px}.hero .pill{margin-bottom:16px;min-height:44px}.hero h1{margin-bottom:16px}.hero .sub{margin-bottom:20px}.hero .w{gap:28px}.pic{max-width:310px}
.chip{font-size:13px;padding:9px 13px;gap:10px;white-space:nowrap}.chip i{width:26px;height:26px;font-size:14px;line-height:26px}.chip span{font-size:12px}.stamp{font-size:15px;padding:10px 16px}
.steps{gap:8px}.step{padding:14px 16px;gap:14px}.step i{width:32px;height:32px;border-radius:10px;font-size:14px;line-height:30px}
.step b{font-size:16.5px;margin-bottom:2px}.step span{display:block;font-size:14.5px;line-height:1.45}
.stats{gap:8px}.stat{padding:16px 8px}.stat span{margin-top:6px;font-size:13px}.proof .stat{padding:16px 2px}.proof .stat b{font-size:min(21px,5.3vw)}.proof p.t{margin-top:18px}
.offer{padding:24px 20px}.offer .pill{margin-top:18px}
.vid{gap:16px}.vid video{width:225px;height:400px}
.who{padding:16px;gap:14px}.who i{width:48px;height:48px;font-size:20px;line-height:48px}
.trust{padding:30px 0 0;margin-top:18px}.box{padding:24px 18px}footer{margin-top:24px;padding:24px 0}
}
"""

COMMON_STATS = [("200+", "проектов за плечами"), ("$700 000+", "рекламного бюджета в управлении"),
                ("800 000+", "обращений с рекламы"), ("20 000+", "запущенных рекламных креативов")]
STEPS = [("Разбор бизнеса и план", "Смотрим продажи, расходы и цели, составляем план на месяц."),
         ("Клиент и конкуренты", "Изучаем, как выбирает ваш клиент и что ему уже предлагают рядом."),
         ("Предложение и съёмка", "Готовим предложение, которое отличает вас, снимаем ролики."),
         ("Реклама и путь до продажи", "Следим за ценой заявки и смотрим, где заявки теряются до оплаты.")]

PAGES = {
    "avtoshkola": dict(
        niche="Avtomaktab", title="Маркетинг для автошкол", desc="Level Marketing берёт на себя весь маркетинг автошколы: съёмка, соцсети, реклама в Instagram, Facebook, Google и TikTok.",
        h1="Хорошо учить водить&nbsp;— <em>мало.</em> Выбрать должны именно вас",
        sub="Level Marketing берёт на себя весь маркетинг автошколы: съёмку, соцсети и рекламу в Instagram, Facebook, Google и TikTok.",
        alt="Выпускница автошколы с ключами от машины", chips=[("?", "Есть места в вечерней группе?", "Новое сообщение"), ("✓", "Ученик записан", "Категория B")], stamp="Группа набрана",
        ph="Реклама автошколы в Ташкенте", stats=[("3 500", "обращений с рекламы"), ("49 центов", "цена обращения в лучший период"), ("5 млн+", "охват роликов")],
        proof="Лучше всего сработали <b>выпускники с правами в руках</b> и ролики с прямыми ответами: за сколько дней можно получить права и сколько это стоит.",
        doh="Что берём на себя", do=[("Съёмка", "Машины, уроки, инструкторы и ученики в день получения прав. Так, чтобы хотелось сесть за руль."),
            ("Соцсети", "Reels, Stories, посты и оформление профиля. Человек заходит и сразу видит цену, адрес и как записаться."),
            ("Реклама в Instagram и Facebook", "Показываем ролики тем, кто живёт рядом с вашими филиалами, и считаем цену каждой заявки."),
            ("Google и TikTok", "В Google вас находят те, кто уже ищет автошколу. В TikTok вас видят те, кому скоро за руль.")],
        offer="Покажем, что можем сделать для вашей автошколы. На 2027 год берём два проекта.", bizph="Название автошколы и город"),
    "chastnaya-shkola": dict(
        niche="Xususiy maktab", title="Маркетинг для частных школ", desc="Level Marketing берёт на себя весь маркетинг частной школы: съёмка, соцсети, реклама в Instagram, Facebook, Google и TikTok.",
        h1="Хорошо учить детей&nbsp;— <em>мало.</em> Родители должны выбрать вашу школу",
        sub="Level Marketing берёт на себя весь маркетинг частной школы: съёмку, соцсети и рекламу в Instagram, Facebook, Google и TikTok.",
        alt="Учитель и ученица у доски", chips=[("?", "Можно записать сына в 1 класс?", "Новое сообщение"), ("✓", "Экскурсия подтверждена", "Суббота, вся семья")], stamp="Класс набран",
        ph="Реклама частной международной школы", stats=[("13 000", "обращений родителей"), ("$2", "средняя цена обращения"), ("46 центов", "цена обращения с лучшего ролика")],
        proof="Лучшим был <b>ролик-репортаж о школе</b>, а не баннер: больше 1 000 обращений, в шесть раз дешевле. Родитель хочет сначала увидеть школу изнутри и задать вопрос.",
        doh="Что берём на себя", do=[("Съёмка", "Уроки, учителя, дети и обычный школьный день. Родитель видит школу до того, как приедет."),
            ("Соцсети", "Reels, Stories, посты и ответы на главные вопросы: сколько детей в классе, на каких языках уроки, чем кормят."),
            ("Реклама в Instagram и Facebook", "Приглашаем родителей на экскурсию и в переписку, считаем цену каждого обращения."),
            ("Google и TikTok", "В Google вас находят родители, которые уже выбирают школу. TikTok знакомит с вами тех, кто только начинает искать.")],
        offer="Покажем, что можем сделать для вашей школы. На 2027 год берём два проекта.", bizph="Название школы и город"),
    "uchebnyy-centr": dict(
        niche="O‘quv markaz", title="Маркетинг для учебных центров", desc="Level Marketing берёт на себя весь маркетинг учебного центра: съёмка, соцсети, реклама в Instagram, Facebook, Google и TikTok.",
        h1="Давать хорошие знания&nbsp;— <em>мало.</em> Ученик должен выбрать ваш центр",
        sub="Level Marketing берёт на себя весь маркетинг учебного центра: съёмку, соцсети и рекламу в Instagram, Facebook, Google и TikTok.",
        alt="Ученица делает записи в тетради", chips=[("?", "Когда старт новой группы?", "Новое сообщение"), ("✓", "Пробный урок подтверждён", "Сегодня, 18:00")], stamp="Группа набрана",
        ph="Реклама учебного центра: языки, математика, IT", stats=[("17 000", "заявок с рекламы"), ("$1", "средняя цена заявки"), ("50 центов", "цена заявки с лучшего ролика")],
        proof="Сработала <b>цена в первой фразе ролика</b> и акция, которую не надо пересчитывать: «платишь за месяц, учишься шесть».",
        doh="Что берём на себя", do=[("Съёмка", "Уроки, преподаватели и ученики с их результатами. Так, чтобы захотелось прийти на пробный урок."),
            ("Соцсети", "Reels, Stories, посты и оформление профиля. Цена, расписание и запись видны сразу."),
            ("Реклама в Instagram и Facebook", "Ведём родителей и учеников на пробный урок и считаем цену каждой заявки."),
            ("Google и TikTok", "В Google вас находят те, кто уже ищет курсы. В TikTok вас видят школьники и студенты.")],
        offer="Покажем, что можем сделать для вашего учебного центра. На 2027 год берём два проекта.", bizph="Название центра и город"),
}


def script(p):
    """The /agentlik/ script with Russian messages, the niche in the CRM notes and a honeypot name that browsers do not autofill."""
    rep = [("'Telefon raqamini to‘liq kiriting'", "'Введите номер телефона полностью'"), ("'Yuborilmoqda…'", "'Отправляем…'"),
           ("lang: 'uz'", "lang: 'ru'"), ("niche: rank + ' | Byudjet: '", f"niche: rank + ' | {p['niche']} | Byudjet: '"),
           ("hp: f.hp.value", "hp: f.elements.lm_extra.value"),
           ("fbq('track', 'Lead')", f"fbq('track', 'Lead', {{content_name: '{p['niche']}'}})"),
           ("// Same fields as /ariza/", "// Generated by landings.py from /agentlik/. Same fields as /ariza/")]
    s = JS
    for a, b in rep:
        assert s.count(a) == 1, (a, s.count(a))
        s = s.replace(a, b)
    return s


def page(slug, p):
    stat = lambda q: "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in q)
    step = lambda q: "".join(f'<li class="step"><i>{n}</i><div><b>{a}</b><span>{b}</span></div></li>' for n, (a, b) in enumerate(q, 1))
    chip = "".join(f'<div class="chip c{n}"><i>{i}</i><div><b>{a}</b><span>{b}</span></div></div>' for n, (i, a, b) in enumerate(p["chips"], 1))
    opt = lambda q: "".join(f'<option value="{v}">{t}</option>' for v, t in q)
    region = opt([("Toshkent shahri", "Город Ташкент"), ("Toshkent viloyati", "Ташкентская область"), ("Boshqa viloyat", "Другая область")])
    budget = opt([("1 000$ gacha", "До 1 000$"), ("1 000$ – 3 000$", "1 000$ – 3 000$"), ("3 000$ – 5 000$", "3 000$ – 5 000$"), ("5 000$ +", "5 000$ +")])
    turn = opt([("30 000$ gacha", "До 30 000$"), ("30 000$ - 50 000$", "30 000$ – 50 000$"), ("50 000$ - 100 000$", "50 000$ – 100 000$"), ("100 000$ - 150 000$", "100 000$ – 150 000$"), ("150 000$ +", "150 000$ +")])
    hook = re.search(r'action="([^"]+)"', SRC).group(1)
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']} — Level Marketing</title>
<meta name="description" content="{p['desc']}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{p['title']} — Level Marketing">
<meta property="og:description" content="{p['desc']}">
<meta property="og:image" content="https://levelm.uz/{slug}/og.jpg">
<meta name="theme-color" content="#060608">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/agentlik/manrope-cyr.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}{EXTRA}</style>
</head>
<body>
<header class="top"><div class="w">
  <img class="logo" src="/agentlik/logo-w.svg" alt="Level Marketing" width="95" height="28">
  <a class="btn" href="#form">Оставить заявку →</a>
</div></header>
<main>
<div class="hero"><div class="w">
  <div>
    <a class="pill" href="#form">2 места · набор на 2027 год</a>
    <h1>{p['h1']}</h1>
    <p class="sub">{p['sub']}</p>
    <a class="btn" href="#form">Оставить заявку →</a>
  </div>
  <div class="pic"><img src="hero.webp" fetchpriority="high" alt="{p['alt']}" width="760" height="915"><div aria-hidden="true">{chip}<div class="chip stamp">{p['stamp']}</div></div></div>
</div></div>

<div class="w">
<section><div class="proof">
  <div class="h"><p class="k">Наш опыт в нише</p><h2>{p['ph']}</h2></div>
  <div class="stats">{stat(p['stats'])}</div>
  <p class="t">{p['proof']}</p>
  <p class="note">Цифры из рекламного кабинета клиента. У вас цена будет зависеть от города, предложения и бюджета.</p>
</div></section>

<section>
  <div class="h"><p class="k">Одна команда</p><h2>{p['doh']}</h2></div>
  <ol class="steps">{step(p['do'])}</ol>
</section>

<section>
  <div class="h"><p class="k">Как работаем</p><h2>4 шага до заявок</h2></div>
  <ol class="steps">{step(STEPS)}</ol>
</section>

<section><div class="offer"><p>{p['offer']}</p><a class="pill" href="#form">Оставить заявку</a></div></section>

<section><div class="vid">
  <div class="h"><p class="k">Отзывы</p><h2>Что говорят предприниматели, которые с нами работали</h2><p>Видео на узбекском, 43 секунды.</p></div>
  <video controls playsinline preload="none" width="270" height="480" data-poster="/agentlik/otziv.webp" aria-label="Отзывы клиентов, 43 секунды"><source src="/agentlik/otziv.mp4" type="video/mp4"></video>
</div></section>

<section><div class="stats">{stat(COMMON_STATS)}</div></section>

<section><div class="who"><i aria-hidden="true">А</i><p><b>Азиз Мухитдинов</b>, основатель Level Marketing. 6 лет в маркетинге, 3 года ведёт агентство.</p></div></section>
</div>

<section class="trust"><div class="w">
  <div class="h"><p class="k">Доверие</p><h2>Проекты, с которыми мы работали</h2><p>Образование, торговля, строительство, медицина и другие сферы.</p></div>
  <picture><source media="(max-width:640px)" srcset="/agentlik/brendlar-s.webp" width="720" height="960"><img src="/agentlik/brendlar.webp" alt="Логотипы проектов Level Marketing" width="2040" height="1618" loading="lazy" decoding="async"></picture>
</div></section>

<section id="form"><div class="w">
  <form class="box" id="lead" action="{hook}" method="post">
    <h2>Оставьте заявку</h2>
    <p class="fs">Перезвоним в рабочее время и договоримся о консультации</p>
    <input name="name" required maxlength="80" autocomplete="name" placeholder="Имя" aria-label="Имя">
    <input name="phone" type="tel" inputmode="tel" required maxlength="25" autocomplete="tel" placeholder="Телефон" aria-label="Телефон">
    <input name="biz" required maxlength="160" autocomplete="organization" placeholder="{p['bizph']}" aria-label="{p['bizph']}">
    <select name="region" required aria-label="Где вы находитесь?"><option value="" disabled selected>Где вы находитесь?</option>{region}</select>
    <select name="budget" required aria-label="Бюджет на маркетинг в месяц"><option value="" disabled selected>Бюджет на маркетинг в месяц</option>{budget}</select>
    <select name="turnover" required aria-label="Оборот бизнеса в месяц"><option value="" disabled selected>Оборот бизнеса в месяц</option>{turn}</select>
    <input class="hp" name="lm_extra" tabindex="-1" autocomplete="off" aria-hidden="true">
    <button class="btn" type="submit">Отправить заявку →</button>
    <p class="err" role="alert" hidden>Заявка не отправилась. Попробуйте ещё раз или позвоните: <a href="tel:+998874259090">+998 87 425 90 90</a></p>
    <p class="small">Нажимая кнопку, вы соглашаетесь с <a href="/ru/konfidencialnost/" target="_blank" rel="noopener">политикой конфиденциальности</a>. Для статистики рекламы на странице работает Meta Pixel.</p>
  </form>
  <div class="box ok" id="ok" role="status" tabindex="-1" hidden><h2>Заявка принята</h2><p>Свяжемся с вами в рабочее время и согласуем консультацию. Телефон: <a href="tel:+998874259090">+998 87 425 90 90</a></p></div>
</div></section>
</main>
<footer><div class="w"><img class="logo" src="/agentlik/logo-w.svg" alt="Level Marketing" width="82" height="24">Ташкент, 5-й квартал, дом 29</div></footer>
<script>{script(p)}</script>
</body>
</html>
"""


if __name__ == "__main__":
    for slug, p in PAGES.items():
        (ROOT / slug).mkdir(exist_ok=True)
        (ROOT / slug / "index.html").write_text(page(slug, p))
        print("static/%s/index.html" % slug)
