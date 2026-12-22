from typing import Any, Dict, List, Optional

import allure
import requests
from requests import Response


class KinopoiskAPI:
    def __init__(self, base_url: str, token: str) -> None:
        self.base_url: str = base_url
        self.headers: Dict[str, str] = {
            "X-API-KEY": token,
            "Accept": "application/json",
        }

    @allure.step("API: Поиск фильмов по ключевому слову '{query}'")
    def search_movies(self, query: str, limit: int = 10) -> Response:
        params: Dict[str, Any] = {"query": query, "limit": limit}
        return requests.get(
            f"{self.base_url}/movie/search",
            headers=self.headers,
            params=params,
        )

    @allure.step("API: Получение карточки фильма по ID {movie_id}")
    def get_movie_by_id(
        self, movie_id: int, select_fields: Optional[List[str]] = None
    ) -> Response:
        params: Dict[str, Any] = {}
        if select_fields:
            params["selectFields"] = select_fields
        return requests.get(
            f"{self.base_url}/movie/{movie_id}",
            headers=self.headers,
            params=params,
        )

    @allure.step("API: Поиск персоны по имени '{query}'")
    def search_persons(self, query: str, limit: int = 1) -> Response:
        params: Dict[str, Any] = {"query": query, "limit": limit}
        return requests.get(
            f"{self.base_url}/person/search",
            headers=self.headers,
            params=params,
        )

    @allure.step("API: Получение справочника '{dict_type}'")
    def get_dictionary(self, dict_type: str) -> Response:
        return requests.get(
            f"{self.base_url}/dictionary/{dict_type}",
            headers=self.headers,
        )

    @allure.step("API: Запрос без токена авторизации")
    def get_movies_without_token(self, limit: int = 5) -> Response:
        return requests.get(
            f"{self.base_url}/movie",
            headers={"Accept": "application/json"},
            params={"limit": limit},
        )
