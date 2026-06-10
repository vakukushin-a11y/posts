История чата — Генератор постов о трикотажной моде
===================================================

Цель проекта
------------
Создать Flask-сайт, который собирает новости из российских
fashion-источников и генерирует готовые посты для соцсетей
через RouterAI (LLM). Посты на русском языке для Telegram/Instagram.

Что сделано в этом чате
-----------------------
1. Создан Flask-сайт с парсингом новостей.
2. Добавлена интеграция RouterAI через OpenAI-совместимый SDK
   (llm_client.py).
3. Настроен секретный ввод API-ключа (getpass, env var, страница /settings).
4. LLM-генерация работает (~6 сек на пост DeepSeek).
5. Создан start.bat для быстрого запуска.
6. Найдены российские fashion-сайты (profashion.ru, intermoda.ru).
7. Переписан scraper.py: источники заменены на profashion.ru + intermoda.ru.
8. Убран принудительный русский язык — LLM теперь пишет на языке новости.

Запуск
------
  start.bat
  или
  $env:ROUTERAI_API_KEY = "sk-..."
  python run.py

Проблемы
--------
- Первый запрос к сайту может длиться 30+ сек (LLM генерирует 5 постов).
- Flask-процесс в фоне (Start-Job) может умирать между вызовами.
  Решение: start.bat (отдельное окно) или держать терминал открытым.
- Путь к проекту содержит кириллицу:
  C:\Users\va_ku\OneDrive\Трикотажный Гуру\Генератор постов
- Port 5000 должен быть свободен.

Файлы проекта
-------------
  app.py         — Flask-приложение
  run.py         — точка входа
  scraper.py     — парсинг profashion.ru + intermoda.ru
  generator.py   — генерация постов
  llm_client.py  — клиент RouterAI
  start.bat      — bat-файл для запуска
  static/        — CSS
  templates/     — HTML
  README.md      — инструкция

API-ключ
--------
  sk-cWf4nd9mab6mSsObU1feKPrciutIcmMq
  (RouterAI, https://routerai.ru/api/v1)
  Модель: deepseek/deepseek-v4-pro
