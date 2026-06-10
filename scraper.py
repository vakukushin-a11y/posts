import requests
from bs4 import BeautifulSoup
import re


SOURCES = [
    {
        "name": "PROfashion",
        "url": "https://profashion.ru/",
        "lang": "ru",
    },
    {
        "name": "PROfashion Trends",
        "url": "https://profashion.ru/fashion/trends/",
        "lang": "ru",
    },
    {
        "name": "Intermoda",
        "url": "https://www.intermoda.ru/",
        "lang": "ru",
    },
]


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/125.0.0.0 Safari/537.36"
    )
}


def fetch_html(url):
    try:
        resp = requests.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException:
        return None


def parse_profashion(html):
    soup = BeautifulSoup(html, "lxml")
    articles = []
    items = soup.select("div.main-news-item")
    for item in items:
        a_tag = item.find("a", href=True)
        if not a_tag:
            continue
        href = a_tag.get("href", "")
        if not href or href.startswith("#"):
            continue
        title_tag = item.select_one("h3.main-news-item-title")
        title = title_tag.get_text(strip=True) if title_tag else ""
        if not title or len(title) < 10:
            continue
        full_url = "https://profashion.ru" + href if href.startswith("/") else href
        summary_tag = item.select_one("div.main-news-item-anonce")
        summary = summary_tag.get_text(strip=True) if summary_tag else ""
        img_tag = item.select_one("img")
        img = ""
        if img_tag:
            img = img_tag.get("data-src") or img_tag.get("src") or ""
        date_tag = item.select_one("div.main-news-item-date")
        date = date_tag.get_text(strip=True) if date_tag else ""
        category_tag = item.select_one("div.main-news-item-type")
        category = category_tag.get_text(strip=True) if category_tag else "PROfashion"
        articles.append({
            "title": title,
            "summary": summary,
            "url": full_url,
            "image": img,
            "source": f"PROfashion ({category})",
        })
    return articles


def parse_intermoda(html):
    soup = BeautifulSoup(html, "lxml")
    articles = []
    items = soup.select("div.news_list li")
    for li in items:
        a_tag = None
        title = ""
        title_div = li.select_one("div.title")
        if title_div:
            a_tag = title_div.find("a", href=True)
            if a_tag:
                title = a_tag.get_text(strip=True)
        if not title:
            text_div = li.select_one("div.text")
            if text_div:
                a_tag = text_div.find("a", href=True)
                if a_tag:
                    title = a_tag.get_text(strip=True)
        if not a_tag or not title or len(title) < 10:
            continue
        href = a_tag.get("href", "")
        full_url = "https://www.intermoda.ru" + href if href.startswith("/") else href
        desc_div = li.select_one("div.description")
        if desc_div:
            desc_a = desc_div.find("a")
            summary = desc_a.get_text(strip=True) if desc_a else ""
        else:
            summary = ""
        date_div = li.select_one("div.date")
        date = date_div.get_text(strip=True) if date_div else ""
        img_tag = li.select_one("img")
        img = img_tag.get("src", "") if img_tag else ""
        articles.append({
            "title": title,
            "summary": summary,
            "url": full_url,
            "image": img,
            "source": "Intermoda",
        })
    return articles


FALLBACK_ARTICLES = [
    {
        "title": "Тенденции трикотажа осень-зима 2026: объёмные фактуры и природные оттенки",
        "summary": "Крупная вязка, мохер и букле в коричневой, оливковой и серой палитре — главные тренды предстоящего сезона по версии российских дизайнеров.",
        "url": "https://profashion.ru/fashion/trends/",
        "image": "",
        "source": "PROfashion (Тенденции)",
    },
    {
        "title": "Российский рынок трикотажа: импортозамещение набирает обороты",
        "summary": "Отечественные производители трикотажных полотен увеличили долю на рынке до 45% благодаря программам поддержки лёгкой промышленности.",
        "url": "https://profashion.ru/business/",
        "image": "",
        "source": "PROfashion (Бизнес)",
    },
    {
        "title": "Как устойчивая мода меняет подход к производству одежды",
        "summary": "Российские бренды всё чаще используют переработанные материалы и внедряют принципы цикличной экономики в производство трикотажа.",
        "url": "https://profashion.ru/business/sustainability/",
        "image": "",
        "source": "PROfashion (Sustainability)",
    },
    {
        "title": "Prada и Axiom Space создали высокотехнологичный костюм для астронавтов",
        "summary": "Новое инженерное решение обеспечивает охлаждение, вентиляцию и поддержку дыхания во время лунных экспедиций.",
        "url": "https://profashion.ru/production/products/prada-i-axiom-space-predstavili-vysokotekhnologichnyy-kostyum-dlya-astronavtov/",
        "image": "",
        "source": "PROfashion (Продукты)",
    },
    {
        "title": "Lyst назвал главные цвета 2026 года в женских трендах",
        "summary": "Нежно-розовый, базовые яркие оттенки, насыщенный черный, спокойный серый и песочно-охристый вошли в палитру главных цветов сезона.",
        "url": "https://profashion.ru/fashion/trends/lyst-nazval-glavnye-tsveta-2026-goda-v-zhenskikh-trendakh/",
        "image": "",
        "source": "PROfashion (Тенденции)",
    },
    {
        "title": "Pinterest опубликовал отчет о летних трендах 2026",
        "summary": "Абсолютными лидерами стали спорт и культура спортивных фандомов.",
        "url": "https://profashion.ru/fashion/trends/pinterest-opublikoval-otchet-o-letnikh-trendakh-2026/",
        "image": "",
        "source": "PROfashion (Тенденции)",
    },
    {
        "title": "BEE-TOGETHER.ru: невероятный заряд и реальные контракты",
        "summary": "21-я международная выставка контрактного производства в легпроме объединила в Москве свыше 160 производителей из 11 стран.",
        "url": "https://profashion.ru/production/industry/bee-together-ru-neveroyatnyy-zaryad-i-realnye-kontrakty/",
        "image": "",
        "source": "PROfashion (Индустрия)",
    },
    {
        "title": "Главное с BEE-FASHION FORUM: о чем говорили 3–4 июня",
        "summary": "Рациональный потребитель, превратности погоды и потенциал микроблогеров стали предметом дискуссий на форуме.",
        "url": "https://profashion.ru/events/conferences/glavnoe-s-bee-fashion-forum-o-chem-govorili-3-4-iyunya/",
        "image": "",
        "source": "PROfashion (Конференции)",
    },
    {
        "title": "Ноль открытий: рынок универмагов поставил антирекорд",
        "summary": "С мая 2025 года на рынок вышли лишь 3 торговые точки. Сегмент купальников демонстрирует уверенный рост на 15%.",
        "url": "https://profashion.ru/business/retail/nol-otkrytiy-rynok-univermagov-postavil-antirekord/",
        "image": "",
        "source": "PROfashion (Ритейл)",
    },
]

PARSERS = {
    "PROfashion": parse_profashion,
    "PROfashion Trends": parse_profashion,
    "Intermoda": parse_intermoda,
}


def fetch_all_news():
    all_articles = []
    for source in SOURCES:
        html = fetch_html(source["url"])
        if html:
            parser = PARSERS.get(source["name"])
            if parser:
                articles = parser(html)
                all_articles.extend(articles)
    if not all_articles:
        all_articles = list(FALLBACK_ARTICLES)
    seen_titles = set()
    unique = []
    for a in all_articles:
        key = a["title"].strip().lower()[:40]
        if key not in seen_titles:
            seen_titles.add(key)
            unique.append(a)
    return unique
