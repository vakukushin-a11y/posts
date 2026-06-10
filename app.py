import os
import sys
import getpass
import threading
from flask import Flask, render_template, request, session, redirect, url_for
from scraper import fetch_all_news
from generator import generate_posts
from llm_client import get_client

app = Flask(__name__)
app.secret_key = os.urandom(32).hex()

POSTS_PER_PAGE = 12
TONES = ["inspirational", "informative", "trendy", "minimalist"]


def set_api_key(key):
    key = key.strip()
    if not key:
        return False
    try:
        get_client(api_key=key)
        return True
    except Exception:
        return False


def has_api_key():
    if os.environ.get("_LLM_KEY_SET") == "1":
        return True
    return session.get("api_key_set", False)


def get_posts():
    articles = fetch_all_news()
    use_llm = has_api_key()
    posts = generate_posts(articles, count=POSTS_PER_PAGE, use_llm=use_llm)
    return posts


@app.route("/")
def index():
    posts = get_posts()
    return render_template("index.html", posts=posts, tones=TONES, has_api_key=has_api_key())


@app.route("/refresh")
def refresh():
    posts = get_posts()
    return render_template("index.html", posts=posts, tones=TONES, refreshed=True, has_api_key=has_api_key())


@app.route("/regenerate")
def regenerate():
    posts = get_posts()
    return render_template("index.html", posts=posts, tones=TONES, refreshed=True, has_api_key=has_api_key())


@app.route("/settings", methods=["GET", "POST"])
def settings():
    message = None
    message_type = None

    if request.method == "POST":
        api_key = request.form.get("api_key", "").strip()
        if api_key:
            session["api_key"] = api_key
            success = set_api_key(api_key)
            if success:
                session["api_key_set"] = True
                os.environ["_LLM_KEY_SET"] = "1"
                message = "API-ключ успешно сохранён! Посты теперь генерируются через RouterAI."
                message_type = "success"
            else:
                message = "Ошибка: не удалось подключиться с этим API-ключом."
                message_type = "error"
        else:
            session.pop("api_key", None)
            session.pop("api_key_set", None)
            os.environ.pop("_LLM_KEY_SET", None)
            message = "API-ключ удалён. Посты будут генерироваться по шаблону."
            message_type = "info"

    return render_template("settings.html", message=message, message_type=message_type, has_key=has_api_key())


@app.route("/about")
def about():
    return render_template("about.html")


def ask_api_key_terminal():
    key = os.environ.get("ROUTERAI_API_KEY")
    if key:
        return key
    try:
        if not sys.stdin.isatty():
            return ""
        key = getpass.getpass("Введите API-ключ RouterAI (или Enter для шаблонной генерации): ")
        return key.strip()
    except Exception:
        return ""


if __name__ == "__main__":
    terminal_key = ask_api_key_terminal()
    if terminal_key:
        try:
            set_api_key(terminal_key)
            os.environ["_LLM_KEY_SET"] = "1"
            print("✓ API-ключ RouterAI принят")
        except Exception:
            print("✗ Ошибка подключения. Используется шаблонная генерация.")

    print("Запуск: используй run.py")
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
