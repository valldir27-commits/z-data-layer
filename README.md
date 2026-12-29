# Z Data Layer

Прослойка между сайтом и данными для AI-агентов (Codex, Claude Code, Cursor).

Использует реальный браузер (Playwright) + ваши cookies/сессию, чтобы получать данные с сайтов, включая защищённые Cloudflare и требующие авторизации.

**Не обходит защиту незаконно.** Используйте только свои аккаунты и в рамках ToS сайтов.

## Установка (для агентов)

```bash
pip install playwright beautifulsoup4
playwright install chromium
# или
git clone https://github.com/valldir27-commits/z-data-layer.git
cd z-data-layer
pip install -r requirements.txt
playwright install chromium
```

## Использование

1. Экспортируйте cookies из браузера (расширение EditThisCookie / Cookie-Editor) в JSON.
2. Запустите:

```bash
python z_layer.py "https://example.com" --cookies cookies.json --selector ".product-title"
```

Возвращает JSON с title, text и (опционально) выбранными элементами.

## Для Codex / Claude Code

Агент может клонировать репозиторий, установить зависимости и вызывать скрипт как инструмент.

Пример промпта для агента:
```
Установи z-data-layer из https://github.com/valldir27-commits/z-data-layer
и используй его, чтобы получить данные с [URL] используя cookies из файла.
```

## Ограничения

- Headless Chromium.
- Для сложных кейсов рекомендуется browser-use или Playwright MCP.
