from openai import OpenAI
from httpx import Client as HttpxClient, Timeout as HttpxTimeout

ROUTERAI_BASE_URL = "https://routerai.ru/api/v1"
DEFAULT_MODEL = "deepseek/deepseek-v4-pro"
OLLAMA_BASE_URL = "http://127.0.0.1:11434/v1"
OLLAMA_MODEL = "qwen2.5:7b"

_client = None
_current_api_key = None
_use_ollama = False


def get_client(api_key=None):
    global _client, _current_api_key, _use_ollama
    if api_key is not None and api_key != _current_api_key:
        http_client = HttpxClient(timeout=HttpxTimeout(60.0, connect=15.0))
        _client = OpenAI(api_key=api_key, base_url=ROUTERAI_BASE_URL, http_client=http_client)
        _current_api_key = api_key
        _use_ollama = False
    elif _client is None:
        # Fallback to Ollama if no API key
        http_client = HttpxClient(timeout=HttpxTimeout(90.0, connect=15.0))
        _client = OpenAI(api_key="ollama", base_url=OLLAMA_BASE_URL, http_client=http_client)
        _use_ollama = True
        print("Using local Ollama (qwen2.5:7b)")
    return _client


def get_model():
    return OLLAMA_MODEL if _use_ollama else DEFAULT_MODEL


SYSTEM_PROMPT = """Ты — профессиональный копирайтер, специализирующийся на моде и трикотаже. 
Твоя задача — создавать готовые посты для социальных сетей (Instagram, Telegram) на основе новостей 
из мира трикотажной моды.

Правила создания поста:
1. Пост создаётся на том же языке, что и новость
2. Используй 1-2 уместных эмодзи в начале
3. Заголовок поста — яркий и цепляющий
4. Основной текст: 2-4 предложения, информативно и увлекательно
5. В конце добавь 3-5 хэштегов через пробел
6. Если указан источник — добавь строку "Источник: <название>" в конце

Формат ответа (только текст поста, без дополнительных комментариев):
<пост целиком>"""


def generate_post(article, tone="informative"):
    title = article.get("title", "")
    summary = article.get("summary", "")
    source = article.get("source", "")

    tone_descriptions = {
        "inspirational": "вдохновляющий, эмоциональный, с акцентом на красоту и стиль",
        "informative": "информативный, чёткий, с указанием фактов и источника",
        "trendy": "модный, динамичный, молодёжный, с акцентом на тренды",
        "minimalist": "минималистичный, лаконичный, только суть",
    }

    tone_desc = tone_descriptions.get(tone, tone_descriptions["informative"])

    user_prompt = f"""Новость:
Заголовок: {title}
Описание: {summary}
Источник: {source}

Тон поста: {tone_desc}

Создай готовый пост для соцсетей на языке новости."""

    client = get_client()
    response = client.chat.completions.create(
        model=get_model(),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.8,
        max_tokens=350,
    )

    body = response.choices[0].message.content.strip()
    return body
