import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.main_page import MainPage
from pages.movie_page import MoviePage


@allure.epic("UI-тестирование Кинопоиска")
@pytest.mark.ui
class TestKinopoiskUI:
    @allure.title(
        "TC-UI-01: Переход в карточку фильма из выпадающих подсказок поиска"
    )
    def test_open_movie_from_search_suggest(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)
        movie_page = MoviePage(driver)

        main_page.open()
        main_page.select_first_suggest("Драйв")
        assert "Драйв" in movie_page.get_title()

    @allure.title(
        "TC-UI-02: Запуск воспроизведения трейлера на странице фильма"
    )
    def test_open_trailer_on_movie_page(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)
        movie_page = MoviePage(driver)

        main_page.open()
        main_page.select_first_suggest("Дюна")
        movie_page.open_trailer()
        assert movie_page.is_trailer_player_opened()

    @allure.title(
        "TC-UI-03: Просмотр рецензии зрителей к фильму «Форрест Гамп»"
    )
    def test_view_forrest_gump_review(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)
        movie_page = MoviePage(driver)

        main_page.open()
        main_page.select_first_suggest("Форрест Гамп")
        assert "Форрест Гамп" in movie_page.get_title()
        assert movie_page.is_review_displayed(), (
            "Блок с рецензией зрителей не отображается"
        )

    @allure.title(
        "TC-UI-04: Поиск контента по названию через клавишу Enter"
    )
    @pytest.mark.parametrize("query", ["Игра престолов", "Интерстеллар"])
    def test_search_content_with_enter(
        self, driver: WebDriver, query: str
    ) -> None:
        main_page = MainPage(driver)

        main_page.open()
        main_page.search_with_enter(query)
        assert query.lower() in main_page.get_first_result_text().lower()

    @allure.title(
        "TC-UI-05: Переход в раздел каталога 'Фильмы' "
        "и открытие списка '250 лучших фильмов'"
    )
    def test_navigate_to_movies_catalog(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)

        main_page.open()
        main_page.go_to_top_250_movies()
        assert (
            "top250" in driver.current_url
            or "250 лучших фильмов" in driver.title
        )
