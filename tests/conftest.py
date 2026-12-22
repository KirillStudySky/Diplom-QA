from typing import Generator

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver

from config import Config
from kinopoisk_api import KinopoiskAPI


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox", "edge"],
        help=(
            "Выбор браузера для UI-тестов: chrome, firefox или edge "
            "(по умолчанию: chrome)"
        ),
    )


@pytest.fixture(scope="function")
def driver(
    request: pytest.FixtureRequest,
) -> Generator[WebDriver, None, None]:
    browser_name: str = request.config.getoption("--browser")
    allure.dynamic.parameter("Browser", browser_name)
    browser: WebDriver

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option(
            "excludeSwitches", ["enable-automation"]
        )
        options.add_experimental_option("useAutomationExtension", False)
        options.add_argument(
            "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        )
        browser = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        browser = webdriver.Firefox(options=options)
    elif browser_name == "edge":
        options = EdgeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        browser = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser_name}")

    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture(scope="session")
def api_client() -> KinopoiskAPI:
    return KinopoiskAPI(base_url=Config.API_BASE_URL, token=Config.API_TOKEN)
