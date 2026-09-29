import os
import re

import pyotp
import pytest
from dotenv import load_dotenv
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from pages import routes


load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://example-qa-portal.example.com")
ROLE_NAME = os.getenv("ROLE_NAME", "admin_geral")
ROLE_KEY = re.sub(r"[^A-Z0-9]+", "_", ROLE_NAME.upper()).strip("_")
ROLE_SLUG = re.sub(r"[^a-z0-9]+", "_", ROLE_NAME.lower()).strip("_")


def role_env(name: str, default: str = "") -> str:
    """Busca primeiro a variavel da role atual, depois a variavel padrao."""
    return os.getenv(f"{name}_{ROLE_KEY}") or os.getenv(name, default)


EMAIL = role_env("EMAIL", "")
PASSWORD = role_env("PASSWORD", "")
TOTP_SECRET = role_env("TOTP_SECRET", "")
MFA_CODE = role_env("MFA_CODE", "")
HEADLESS = os.getenv("HEADLESS", "true").lower() in ("1", "true", "yes", "sim")
SLOW_MO = int(os.getenv("SLOW_MO", "0"))

SESSION_FILE = f"reports/.auth_state_{ROLE_SLUG}.json"
DEFAULT_SESSION_FILE = "reports/.auth_state.json"
FALLBACK_SESSION = f"storage_state_{ROLE_SLUG}.json"
DEFAULT_FALLBACK_SESSION = "storage_state.json"
DEFAULT_VIEWPORT = {"width": 1280, "height": 900}


def generate_totp_code() -> str:
    if MFA_CODE:
        return MFA_CODE
    return pyotp.TOTP(TOTP_SECRET).now()


def do_login(page: Page) -> None:
    print(f"[auth] Login automatico iniciado para role: {ROLE_NAME}")

    page.goto(f"{BASE_URL}{routes.LOGIN}")
    page.wait_for_load_state("domcontentloaded")

    if routes.LOGIN not in page.url.lower():
        print("[auth] Sessao ja autenticada")
        return

    page.get_by_role("button", name="Acessar").click()
    page.get_by_label(re.compile(r"Usu.rio \*")).fill(EMAIL)
    page.get_by_label("Senha *").fill(PASSWORD)
    page.get_by_role("button", name="Entrar").click()
    page.wait_for_load_state("networkidle", timeout=20000)

    if routes.LOGIN in page.url.lower():
        _confirm_mfa(page)

    if routes.LOGIN in page.url.lower():
        os.makedirs("reports/screenshots", exist_ok=True)
        page.screenshot(path="reports/screenshots/login_failed.png")
        raise RuntimeError(
            "Login falhou: ainda esta na pagina de login.\n"
            f"Verifique EMAIL_{ROLE_KEY}, PASSWORD_{ROLE_KEY}, "
            f"TOTP_SECRET_{ROLE_KEY} ou MFA_CODE_{ROLE_KEY} no .env\n"
            "Screenshot: reports/screenshots/login_failed.png"
        )

    print(f"[auth] Login concluido: {page.url}")


def _confirm_mfa(page: Page) -> None:
    print("[auth] MFA detectado")

    if not TOTP_SECRET and not MFA_CODE:
        raise RuntimeError(
            f"Configure TOTP_SECRET_{ROLE_KEY} ou MFA_CODE_{ROLE_KEY} no .env"
        )

    page.wait_for_selector("input[maxlength='1']", timeout=15000)
    page.locator("input[maxlength='1']").first.click()
    page.keyboard.type(generate_totp_code(), delay=120)

    confirm_button = page.get_by_role("button", name=re.compile("confirmar", re.I))
    confirm_button.wait_for(state="visible", timeout=15000)
    confirm_button.click()

    page.wait_for_url("**/analytics/**", timeout=60000)
    print("[auth] MFA confirmado")


def _try_session(browser: Browser, session_path: str) -> BrowserContext | None:
    if not os.path.exists(session_path):
        return None

    print(f"[auth] Validando sessao da role {ROLE_NAME}: {session_path}")
    context = browser.new_context(storage_state=session_path, viewport=DEFAULT_VIEWPORT)
    page = context.new_page()

    try:
        page.goto(f"{BASE_URL}{routes.HOME}", timeout=20000)
        page.wait_for_load_state("networkidle", timeout=15000)

        if routes.LOGIN not in page.url.lower():
            print(f"[auth] Sessao valida: {session_path}")
            page.close()
            return context
    except Exception:
        pass

    print(f"[auth] Sessao expirada: {session_path}")
    page.close()
    context.close()
    return None


@pytest.fixture(scope="session")
def browser_instance() -> Browser:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO)
        yield browser
        browser.close()


@pytest.fixture(scope="session")
def authenticated_context(browser_instance: Browser) -> BrowserContext:
    os.makedirs("reports", exist_ok=True)

    for session_path in _candidate_session_paths():
        context = _try_session(browser_instance, session_path)
        if context:
            context.storage_state(path=SESSION_FILE)
            yield context
            context.close()
            return

    print("[auth] Login completo necessario")
    context = browser_instance.new_context(viewport=DEFAULT_VIEWPORT)
    page = context.new_page()
    do_login(page)
    context.storage_state(path=SESSION_FILE)
    page.close()

    yield context
    context.close()


@pytest.fixture(scope="function")
def page(authenticated_context: BrowserContext) -> Page:
    test_page = authenticated_context.new_page()
    yield test_page
    test_page.close()


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(scope="function")
def fresh_context(browser_instance: Browser) -> BrowserContext:
    context = browser_instance.new_context(viewport=DEFAULT_VIEWPORT)
    yield context
    context.close()


@pytest.fixture(scope="function")
def unauthenticated_page(fresh_context: BrowserContext) -> Page:
    test_page = fresh_context.new_page()
    yield test_page
    test_page.close()


@pytest.fixture(scope="function")
def mobile_page(browser_instance: Browser) -> Page:
    context = _responsive_context(browser_instance, {"width": 375, "height": 812})
    test_page = context.new_page()
    test_page.goto(f"{BASE_URL}{routes.HOME}")
    test_page.wait_for_load_state("networkidle")
    yield test_page
    test_page.close()
    context.close()


@pytest.fixture(scope="function")
def tablet_page(browser_instance: Browser) -> Page:
    context = _responsive_context(browser_instance, {"width": 768, "height": 1024})
    test_page = context.new_page()
    test_page.goto(f"{BASE_URL}{routes.HOME}")
    test_page.wait_for_load_state("networkidle")
    yield test_page
    test_page.close()
    context.close()


@pytest.fixture(scope="function")
def isolated_auth_page(browser_instance: Browser) -> Page:
    state_path = _session_state_path()
    if state_path is None:
        pytest.skip("Arquivo de sessao nao encontrado. Rode save_login_state.py primeiro.")

    context = browser_instance.new_context(storage_state=state_path, viewport=DEFAULT_VIEWPORT)
    test_page = context.new_page()
    test_page.goto(f"{BASE_URL}{routes.HOME}")
    test_page.wait_for_load_state("networkidle")
    yield test_page
    test_page.close()
    context.close()


def _responsive_context(browser: Browser, viewport: dict) -> BrowserContext:
    kwargs = {"viewport": viewport}
    state_path = _session_state_path()
    if state_path:
        kwargs["storage_state"] = state_path
    return browser.new_context(**kwargs)


def _session_state_path() -> str | None:
    for session_path in _candidate_session_paths():
        if os.path.exists(session_path):
            return session_path
    return None


def _candidate_session_paths() -> list[str]:
    paths = [SESSION_FILE, FALLBACK_SESSION]
    if ROLE_SLUG == "admin_geral":
        paths.extend([DEFAULT_SESSION_FILE, DEFAULT_FALLBACK_SESSION])
    return paths
