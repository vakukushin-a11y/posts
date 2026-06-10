@echo off
chcp 65001 >nul
echo ============================================
echo   Трикотажный Гуру - Генератор постов
echo ============================================
echo.

set ROUTERAI_API_KEY=sk-cWf4nd9mab6mSsObU1feKPrciutIcmMq

echo Запуск сервера...
echo Открой в браузере: http://127.0.0.1:5000
echo.
echo Первый запуск может занять до 30 секунд
echo (генерация постов через нейросеть)
echo.
echo Для остановки нажми Ctrl+C
echo ============================================
echo.

python run.py

pause
