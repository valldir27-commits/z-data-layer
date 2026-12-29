#!/usr/bin/env python3
"""
Z Data Layer — browser session-based data extraction for AI agents.
Load cookies from JSON and extract page content or structured data.
Designed so Codex / Claude Code can install and call it easily.
"""

import argparse
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

def load_cookies(path: str) -> list:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Support both list of cookies or {"cookies": [...]}
    if isinstance(data, dict) and "cookies" in data:
        return data["cookies"]
    return data if isinstance(data, list) else []

def extract(url: str, cookies_path: str | None = None, selector: str | None = None, timeout: int = 30000) -> dict:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        if cookies_path:
            cookies = load_cookies(cookies_path)
            if cookies:
                context.add_cookies(cookies)
        page = context.new_page()
        page.goto(url, wait_until="networkidle", timeout=timeout)
        content = page.content()
        title = page.title()
        browser.close()

    soup = BeautifulSoup(content, "html.parser")
    result = {
        "url": url,
        "title": title,
        "text": soup.get_text(separator="\n", strip=True)[:50000],  # limit size
    }
    if selector:
        elements = soup.select(selector)
        result["selected"] = [el.get_text(strip=True) for el in elements[:100]]
    return result

def main():
    parser = argparse.ArgumentParser(description="Z Data Layer — extract data via browser session")
    parser.add_argument("url", help="URL to open")
    parser.add_argument("--cookies", help="Path to cookies JSON file")
    parser.add_argument("--selector", help="CSS selector to extract specific elements")
    parser.add_argument("--timeout", type=int, default=30000)
    args = parser.parse_args()

    try:
        data = extract(args.url, args.cookies, args.selector, args.timeout)
        print(json.dumps(data, ensure_ascii=False, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
