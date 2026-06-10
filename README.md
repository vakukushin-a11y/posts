Генератор постов о трикотажной моде
====================================

Flask-сайт, который собирает новости из российских fashion-источников
и генерирует готовые посты для соцсетей (Telegram/Instagram) через
RouterAI (LLM).

Источники новостей (РФ):
  - profashion.ru
  - intermoda.ru

Запуск
------
  start.bat          — двойным кликом (если есть API-ключ в переменной)
  python run.py      — в терминале

API-ключ RouterAI:
  $env:ROUTERAI_API_KEY = "sk-..."
  python run.py

Без ключа — шаблонная генерация (без LLM).

Структура
---------
  app.py         — Flask-приложение (маршруты /, /refresh, /regenerate, /settings)
  run.py         — точка входа, устанавливает ключ и запускает сервер
  scraper.py     — парсинг profashion.ru + intermoda.ru
  generator.py   — генерация постов (LLM + fallback)
  llm_client.py  — клиент RouterAI (OpenAI-совместимый API)
  start.bat      — bat-файл для запуска
  static/        — CSS
  templates/     — HTML-шаблоны

Загрузка на GitHub
------------------
  1. Создать репозиторий на https://github.com/new
  2. В терминале в папке проекта:

       git init
       git add .
       git commit -m "initial"
       git remote add origin https://github.com/ТВОЙ_ЛОГИН/НАЗВАНИЕ_РЕПО.git
       git branch -M main
       git push -u origin main

  3. Для публикации сайта можно использовать Render, Railway, Fly.io
     — указать команду запуска: python run.py
     — установить переменную ROUTERAI_API_KEY в панели хостинга

Промпт для LLM (system prompt) — в файле llm_client.py.
