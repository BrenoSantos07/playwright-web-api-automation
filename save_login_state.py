import os
import re

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright


load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://example-qa-portal.example.com")
ROLE_NAME = os.getenv("ROLE_NAME", "admin_geral")
ROLE_SLUG = re.sub(r"[^a-z0-9]+", "_", ROLE_NAME.lower()).strip("_")
SESSION_FILE = f"reports/.auth_state_{ROLE_SLUG}.json"


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto(f"{BASE_URL}/analytics/home")

    print(f"\nFaca login manualmente para a role '{ROLE_NAME}'.")
    print("Depois pressione ENTER aqui no terminal para salvar a sessao.")
    input()

    os.makedirs("reports", exist_ok=True)
    context.storage_state(path=SESSION_FILE)
    print(f"Sessao salva em: {SESSION_FILE}")

    browser.close()
