import os
from pathlib import Path

import requests
from dotenv import load_dotenv

REQUEST_TIMEOUT = 10
POST_LIMIT = 5


def weather_api(city: str, api_key: str) -> dict:
    """Return current weather for a city."""
    response = requests.get(
        "https://api.openweathermap.org/geo/1.0/direct",
        params={"q": city, "limit": 1, "appid": api_key},
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    locations = response.json()
    if not locations:
        raise ValueError(f"Город «{city}» не найден.")

    location = locations[0]
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={
            "lat": location["lat"],
            "lon": location["lon"],
            "appid": api_key,
            "lang": "ru",
            "units": "metric",
        },
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()


def main() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    api_key = os.getenv("WEATHER_API", "").strip()
    if not api_key:
        print("Добавьте WEATHER_API в файл .env.")
        return

    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts",
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        posts = response.json()[:POST_LIMIT]
        for post in posts:
            print(f"Title of post {post['id']}: {post['title']}")
            print(post["body"], end="\n\n")

        city = input("Введите город: ").strip()
        if not city:
            print("Название города не может быть пустым.")
            return

        data = weather_api(city, api_key)
        description = data["weather"][0]["description"]
        measurements = data["main"]
        print(f"Текущая погода в {city}: {description}")
        print(f"Температура: {measurements['temp']} °C")
        print(f"Ощущается как: {measurements['feels_like']} °C")
    except requests.RequestException:
        print("Не удалось получить данные. Проверьте подключение и API-ключ.")
    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
