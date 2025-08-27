import requests
from bs4 import BeautifulSoup

url = "https://yummyanime.tv"   # сюда твой сайт
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0"
}

resp = requests.get(url, headers=headers)
soup = BeautifulSoup(resp.text, "html.parser")

# Ищем все блоки с фильмами
movies = soup.find_all("a", class_="movie-item__link")

for movie in movies:
    ongoing = movie.find("div", class_="movie-item__label ongoing")
    ongoing = ongoing.text.strip()[0] if ongoing else "все"
    title = movie.find("div", class_="movie-item__title").text.strip()  # название
    rating = movie.find("div", class_="movie-item__rating")         # рейтинг (может быть пустым)
    rating = rating.text.strip() if rating else "Нет рейтинга"

    print(title)
    print(f"Серий вышло: {ongoing}")
    print(f"Рейтинг: {rating}")
    print("-" * 40)

comments = soup.find_all("div", class_="comment-item__main text clearfix")

for comment in comments:

    print(comment.text if comment else "")
    print("*" * 40)