import allure
import pytest

from kinopoisk_api import KinopoiskAPI


@allure.epic("API-тестирование Кинопоиск")
@pytest.mark.api
class TestKinopoiskAPI:
    @allure.title(
        "TC-API-01: [Positive] Поиск сериала «Лучше звоните Солу» по названию"
    )
    def test_search_series_by_name(self, api_client: KinopoiskAPI) -> None:
        response = api_client.search_movies(
            query="Лучше звоните Солу", limit=1
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data["docs"]) > 0
        assert data["docs"][0]["id"] == 796660
        assert data["docs"][0]["name"] == "Лучше звоните Солу"

    @allure.title(
        "TC-API-02: [Positive] Поиск режиссёра Дени Вильнёва по имени"
    )
    def test_search_person_by_name(self, api_client: KinopoiskAPI) -> None:
        response = api_client.search_persons(query="Дени Вильнёв", limit=1)
        assert response.status_code == 200
        data = response.json()
        assert len(data["docs"]) > 0
        assert data["docs"][0]["id"] == 415350
        assert "Вильнёв" in data["docs"][0]["name"]

    @allure.title(
        "TC-API-03: [Positive] Проверка победы фильма «Отступники» на Оскаре-2007"
    )
    def test_check_oscar_2007_winner(self, api_client: KinopoiskAPI) -> None:
        search_resp = api_client.search_movies(query="Отступники", limit=1)
        assert search_resp.status_code == 200
        movie_id: int = search_resp.json()["docs"][0]["id"]

        movie_resp = api_client.get_movie_by_id(
            movie_id=movie_id, select_fields=["id", "name", "awards"]
        )
        assert movie_resp.status_code == 200
        awards = movie_resp.json().get("awards", [])
        oscar_win = any(
            a.get("nomination", {}).get("award", {}).get("title") == "Оскар"
            and a.get("nomination", {}).get("award", {}).get("year") == 2007
            and a.get("winning") is True
            for a in awards
        )
        assert oscar_win, "Победа фильма на премии Оскар 2007 не найдена"

    @allure.title(
        "TC-API-04: [Positive] Получение справочника жанров "
        "и проверка жанра «комедия»"
    )
    def test_get_genres_dictionary(self, api_client: KinopoiskAPI) -> None:
        response = api_client.get_dictionary("genres")
        assert response.status_code == 200
        items = response.json()["items"]
        comedy = next(
            (item for item in items if item["slug"] == "comedy"), None
        )
        assert comedy is not None
        assert comedy["name"] == "комедия"

    @allure.title(
        "TC-API-05: [Negative] Запрос без токена авторизации возвращает 401"
    )
    def test_request_without_token_unauthorized(
        self, api_client: KinopoiskAPI
    ) -> None:
        response = api_client.get_movies_without_token(limit=5)
        assert response.status_code == 401
        assert "message" in response.json()
