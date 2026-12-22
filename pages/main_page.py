from typing import Tuple

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import Config


class MainPage:
    MODAL_OVERLAY: Tuple[str, str] = (By.CSS_SELECTOR, ".ReactModal__Overlay")
    MODAL_CLOSE_BTN: Tuple[str, str] = (
        By.CSS_SELECTOR,
        ".ReactModal__Overlay button[aria-label*='Закрыть'], "
        ".ReactModal__Overlay [class*='close']",
    )
    SEARCH_INPUT: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "input[name='kp_query'], "
        "input[placeholder*='Фильмы, сериалы, персоны']",
    )
    SUGGEST_FIRST_ITEM: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "[data-tid='489c3b8d'] a, "
        "[class*='suggest'] a[href*='/film/'], "
        "[class*='suggest'] a[href*='/series/']",
    )
    MOVIES_MENU_LINK: Tuple[str, str] = (
        By.XPATH,
        "//a[contains(@href, '/lists/categories/movies/') "
        "and contains(., 'Фильмы')]",
    )
    TOP_250_LINK: Tuple[str, str] = (
        By.XPATH,
        "//a[contains(@href, 'top250') "
        "or contains(., '250 лучших фильмов')]",
    )

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, Config.TIMEOUT)

    @allure.step("Закрыть всплывающий промо-баннер, если он появился")
    def close_promo_modal_if_present(self) -> None:
        try:
            short_wait = WebDriverWait(self.driver, 3)
            overlay = short_wait.until(
                EC.visibility_of_element_located(self.MODAL_OVERLAY)
            )
            try:
                close_btn = overlay.find_element(*self.MODAL_CLOSE_BTN)
                close_btn.click()
            except Exception:
                self.driver.find_element(
                    By.TAG_NAME, "body"
                ).send_keys(Keys.ESCAPE)
            short_wait.until(
                EC.invisibility_of_element_located(self.MODAL_OVERLAY)
            )
        except TimeoutException:
            pass

    @allure.step("Открыть главную страницу Кинопоиска")
    def open(self) -> None:
        self.driver.get(Config.UI_BASE_URL)
        self.close_promo_modal_if_present()

    @allure.step(
        "Ввести запрос '{query}' и выбрать первый вариант из подсказок"
    )
    def select_first_suggest(self, query: str) -> None:
        self.close_promo_modal_if_present()
        search_field = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_INPUT)
        )
        search_field.click()
        search_field.clear()
        search_field.send_keys(query)
        first_suggest = self.wait.until(
            EC.element_to_be_clickable(self.SUGGEST_FIRST_ITEM)
        )
        first_suggest.click()

    @allure.step("Ввести запрос '{query}' в поисковую строку и нажать Enter")
    def search_with_enter(self, query: str) -> None:
        self.close_promo_modal_if_present()
        search_field = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_INPUT)
        )
        search_field.click()
        search_field.clear()
        search_field.send_keys(query)
        search_field.send_keys(Keys.ENTER)

    @allure.step("Получить текст заголовка первого найденного результата")
    def get_first_result_text(self) -> str:
        first_link = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(text(), 'Возможно, вы искали')]"
                    "/following::a[(contains(@href, '/series/') or "
                    "contains(@href, '/film/')) and "
                    "normalize-space()!=''][1]",
                )
            )
        )
        return first_link.text

    @allure.step(
        "Перейти в раздел 'Фильмы' и открыть список '250 лучших фильмов'"
    )
    def go_to_top_250_movies(self) -> None:
        self.close_promo_modal_if_present()
        movies_link = self.wait.until(
            EC.element_to_be_clickable(self.MOVIES_MENU_LINK)
        )
        movies_link.click()

        top_250 = self.wait.until(
            EC.element_to_be_clickable(self.TOP_250_LINK)
        )
        self.driver.execute_script("arguments[0].click();", top_250)
        self.wait.until(EC.url_contains("top250"))
