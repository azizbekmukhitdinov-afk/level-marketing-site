"""«Read next» links: closest articles by meaning, with a floor on incoming links so no article is left without a path to it.

Works on the Russian title, tags and description (every article has them) and is computed once per key for all languages."""
import math
import re
from collections import defaultdict

STOP = set("""что это как для или при без про над под его она они чем где когда какой какие какая сколько нужно можно пример примеры
план расчёт расчет шаги узбекистане узбекистан ташкенте бизнеса бизнес бизнесе цена виды формула таблица шаблон готовый 2026 2027 the and for
почему зачем если есть быть своих свой ваш вашего одной один два три простыми словами разница отличия отличие проверка сумах после""".split())
CAND = 18      # neighbours kept per article
SHOW = 6       # cards under an article
FLOOR = 4      # every article gets at least this many incoming «read next» links
CAP = 16       # and no article collects more than this many from the first pass


# Words whose first six letters are the same as those of another word: «маркетплейс» is not «маркетинг»
SPLIT = ("маркетпл", "персонаж", "этикетк", "контраст", "контраг", "автозап", "автомой", "директор", "новострой", "видеосвя", "инструкц", "перевозч", "перевозк", "сообществ")


def _stem(w):
    return next((s for s in SPLIT if w.startswith(s)), w[:6] if len(w) > 6 else w)


def _vec(post):
    v = defaultdict(float)
    for text, weight in ((post["t"], 3.0), (post["g"], 2.0), (post["d"], 0.7)):
        for w in re.findall(r"[a-zа-яё0-9]{2,}", text.lower().replace("ё", "е")):
            if w not in STOP:
                v[_stem(w)] += weight
    return v


def build(posts):
    """posts: {key: {"t": title, "g": tags, "d": description, "topic": id}} -> {key: [keys, best first]}"""
    keys = sorted(posts)
    vecs = {k: _vec(posts[k]) for k in keys}
    df = defaultdict(int)
    for v in vecs.values():
        for w in v:
            df[w] += 1
    n, inv, norm = len(keys), defaultdict(list), {}
    for k in keys:
        v = vecs[k]
        for w in v:
            v[w] = (1 + math.log(v[w] + 1)) * math.log(n / df[w] + 1)
        norm[k] = math.sqrt(sum(x * x for x in v.values())) or 1
        for w, x in v.items():
            inv[w].append((k, x))
    near = {}
    for k in keys:
        score = defaultdict(float)
        for w, x in vecs[k].items():
            if df[w] <= 450:
                for o, y in inv[w]:
                    score[o] += x * y
        score.pop(k, None)
        t = posts[k]["topic"]
        near[k] = sorted(score, key=lambda o: (-(score[o] / norm[o]) * (1.12 if posts[o]["topic"] == t else 1), o))[:CAND]
    by_topic = defaultdict(list)
    for k in keys:
        by_topic[posts[k]["topic"]].append(k)
    for k in keys:                       # an article with an unusual vocabulary: fill up from its own topic
        if len(near[k]) < CAND:
            pool = by_topic[posts[k]["topic"]]
            i = pool.index(k)
            for o in (pool[(i + j) % len(pool)] for j in range(1, min(len(pool), 40))):
                if o != k and o not in near[k]:
                    near[k].append(o)
                if len(near[k]) >= CAND:
                    break
    inbound, pick = defaultdict(int), {}
    for k in keys:
        chosen = [o for o in near[k] if inbound[o] < CAP][:SHOW]
        pick[k] = chosen
        for o in chosen:
            inbound[o] += 1
    for k in sorted(keys, key=lambda x: inbound[x]):   # the forgotten ones: put them into their neighbours' lists
        for o in near[k]:
            if inbound[k] >= FLOOR:
                break
            if k not in pick[o] and len(pick[o]) < SHOW + 4:
                pick[o].append(k)
                inbound[k] += 1
    return pick, near, inbound
