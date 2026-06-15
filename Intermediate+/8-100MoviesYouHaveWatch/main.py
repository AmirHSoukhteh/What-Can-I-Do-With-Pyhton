import requests
from bs4 import BeautifulSoup

URL = "https://www.digikala.com/mag/best-films-all-time-hollywood-favorites/"


response = requests.get(URL)
website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")

all_contents = soup.find_all(name="div", class_="post-module__content")
all_movies = all_contents[0].find_all("ul")

movie_titles = []

for movie in all_movies:
    if movie.find(name="strong") != None:
        title = movie.find(name="li").contents[1]
        movie_titles.append(title)


movies = movie_titles[::-1]

with open("movies.txt", mode="w") as file:
    k = 1
    for movie in movies:
        file.write(f"{k}: {movie}\n")
        k+=1