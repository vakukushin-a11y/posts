import random
from llm_client import generate_post as llm_generate_post

TONES = ["inspirational", "informative", "trendy", "minimalist"]

HASHTAGS_POOL = [
    "#трикотаж", "#knitwear", "#мода", "#fashion", "#тренды",
    "#вязание", "#knitting", "#трикотажныйгуру", "#стиль",
    "#knit", "#sweater", "#cardigan",
    "#устойчивая_мода", "#sustainablefashion",
    "#образдня", "#outfit", "#fashionblogger",
    "#fashiontrends", "#knitwearstyle",
]


def generate_post(article, tone=None, use_llm=True):
    title = article.get("title", "")
    summary = article.get("summary", "")
    source = article.get("source", "")

    if tone is None:
        tone = random.choice(TONES)

    if use_llm:
        try:
            body = llm_generate_post(article, tone)
            return {
                "title": title,
                "body": body,
                "emoji": "",
                "source": source,
                "url": article.get("url", ""),
                "image": article.get("image", ""),
                "tone": tone,
                "llm_generated": True,
            }
        except Exception:
            pass

    return _fallback_post(article, tone)


def _fallback_post(article, tone):
    title = article.get("title", "")
    summary = article.get("summary", "")
    source = article.get("source", "")

    emoji_map = {
        "пушист": "🧶✨", "трикотаж": "🧶", "свитер": "👕",
        "кардиган": "🧥", "шерсть": "🐑", "мода": "👗",
        "тренд": "🔥", "цвет": "🎨", "шоколад": "🤎",
        "устойчив": "🌱", "эко": "🌍", "космос": "🚀",
        "инновац": "💡", "полоск": "⚡", "драгоцен": "💎",
        "подиум": "🏆", "коллекц": "📸", "бренд": "🏷️", "дизайн": "✏️",
    }

    text_for_emoji = title + " " + summary
    emoji = "🧶"
    for kw, e in emoji_map.items():
        if kw.lower() in text_for_emoji.lower():
            emoji = e
            break

    hashtags = " ".join(random.sample(HASHTAGS_POOL, min(4, len(HASHTAGS_POOL))))

    templates = {
        "inspirational": [
            f"{emoji} **{title}**\n\n{summary}\n\n{hashtags}",
            f"{emoji} НОВОСТЬ: {title}\n\n{summary}\n\nИсточник: {source}\n{hashtags}",
        ],
        "informative": [
            f"📰 **{title}**\n\n{summary}\n\nИсточник: {source}\n{hashtags}",
            f"💡 ЗНАЛИ ЛИ ВЫ?\n\n{title}: {summary}\n\n{hashtags}",
        ],
        "trendy": [
            f"{emoji} **{title}**\n\n🔥 {summary}\n\n{hashtags}",
            f"🔥 **TRENDING NOW** 🔥\n\n{title}\n{summary}\n\n{hashtags}",
        ],
        "minimalist": [
            f"{emoji} {title}.\n{summary}\n\n{hashtags}",
            f"{emoji} {title}\n\n{summary}",
        ],
    }

    body = random.choice(templates.get(tone, templates["informative"]))
    return {
        "title": title,
        "body": body,
        "emoji": emoji,
        "source": source,
        "url": article.get("url", ""),
        "image": article.get("image", ""),
        "tone": tone,
        "llm_generated": False,
    }


def generate_posts(articles, count=None, use_llm=True):
    if count is None:
        count = len(articles)
    posts = []
    for i, article in enumerate(articles):
        if i >= count:
            break
        tone = TONES[i % len(TONES)]
        posts.append(generate_post(article, tone, use_llm=use_llm))
    random.shuffle(posts)
    return posts
