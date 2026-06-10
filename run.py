import sys, os
sys.stdout.reconfigure(encoding='utf-8')

api_key = os.environ.get("ROUTERAI_API_KEY", "").strip()

if api_key:
    from llm_client import get_client
    get_client(api_key=api_key)
    os.environ["_LLM_KEY_SET"] = "1"
    print("✓ RouterAI API-key принят (модель: deepseek/deepseek-v4-pro)")
else:
    print("ℹ API-ключ не задан. Используется шаблонная генерация.")
    print("  Укажи ключ: $env:ROUTERAI_API_KEY = \"sk-...\"")

from app import app
print("Запуск сервера на http://127.0.0.1:5000")
app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
