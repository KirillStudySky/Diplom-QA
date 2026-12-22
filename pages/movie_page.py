from typing import Tuple

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import Config


class MoviePage:
    MOVIE_TITLE: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "h1[itemprop='name'], h1 span",
    )
    TRAILER_BUTTON: Tuple[str, str] = (
        By.XPATH,
        "//button[contains(., 'Трейлер')] | //a[contains(., 'Трейлер')]",
    )
    TRAILER_PREVIEW_PLAY: Tuple[str, str] = (
        By.XPATH,
        "//*[contains(text(), 'Трейлер')]/following::img[1] "
        "| //*[contains(text(), 'Трейлер')]/following:"
        ":a[contains(@href, '/video/')][1]",
    )

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, Config.TIMEOUT)

    @allure.step("Получить заголовок на странице фильма/сериала")
    def get_title(self) -> str:
        title_el = self.wait.until(
            EC.visibility_of_element_located(self.MOVIE_TITLE)
        )
        return title_el.text

    @allure.step("Перейти в раздел трейлеров и запустить воспроизведение")
    def open_trailer(self) -> None:
        btn = self.wait.until(EC.element_to_be_clickable(self.TRAILER_BUTTON))
        btn.click()

        preview = self.wait.until(
            EC.element_to_be_clickable(self.TRAILER_PREVIEW_PLAY)
        )
        preview.click()

    @allure.step("Проверить, что плеер трейлера открылся")
    def is_trailer_player_opened(self) -> bool:
        self.wait.until(EC.url_contains("/video/"))
        player_container = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "video, iframe, [id*='player'], [class*='player']",
                )
            )
        )
        return (
            "/video/" in self.driver.current_url
            and player_container is not None
        )

    @allure.step(
        "Перейти в раздел 'Рецензии зрителей' и проверить наличие текста отзыва"
    )
    def is_review_displayed(self) -> bool:
        for ratio in (0.4, 0.7, 0.9):
            self.driver.execute_script(
                f"window.scrollTo(0, document.body.scrollHeight * {ratio});"
            )
            review_links = self.driver.find_elements(
                By.XPATH, "//a[contains(@href, '/reviews/')]"
            )
            if review_links:
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});",
                    review_links[0],
                )
                self.driver.execute_script(
                    "arguments[0].click();",
                    review_links[0],
                )
                break

        self.wait.until(EC.url_contains("/reviews/"))
        review = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".brand_words, [itemprop='reviewBody']")
            )
        )
        return review.is_displayed() and len(review.text.strip()) > 0
