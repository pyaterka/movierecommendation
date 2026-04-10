from bs4 import BeautifulSoup
import requests
import csv
from pathlib import Path


def scrap_the_site():

    with open("users/movie_library.csv", "w") as file:
        

        fieldnames = ["rank", "name", "year", "RT_score", "critics_consensus", "synopsis", "cast", "director"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        url = "https://editorial.rottentomatoes.com/guide/essential-sci-fi-movies-of-all-time/"
        response = requests.get(url)

        print(response.status_code)  # should be 200
        print("countdown-index-1" in response.text)  # should be True
       
        soups = BeautifulSoup(response.text, 'html.parser')
        #print(soups)
        i = 1
        film = get_film(i, soups)

        writer.writerow({
            "rank": film["rank"],
            "name": film["name"],
            "year": film["year"],
            "RT_score": film["RT_score"],
            "critics_consensus": film["critics_consensus"],
            "synopsis": film["synopsis"],
            "cast": film["cast"],
            "director": film["director"]
        })

        while i <= 150:

            try:

                film = get_film(i, soups)
                writer.writerow({
                    "rank": film.get("rank", ""),
                    "name": film.get("name", ""),
                    "year": film.get("year", ""),
                    "RT_score": film.get("RT_score", ""),
                    "critics_consensus": film.get("critics_consensus", ""),
                    "synopsis": film.get("synopsis", ""),
                    "cast": film.get("cast", ""),
                    "director": film.get("director", "")
                })
                i += 1

            except AttributeError:
                i += 1


def get_film(n, soup):

    film = {}
    n = int(n)

    movie = soup.find("div", id=f"countdown-index-{n}")

   

    countdown_index = movie.find("span", class_="indicator")
    print(countdown_index.text)

    film["rank"] = countdown_index.get_text().lstrip('#')
    film["rank"] = int(film["rank"])
    print(film["rank"])

    name = movie.find("a", class_="meta-title")
    print(name.text)

    film["name"] = name.text
    print(film["name"])


    year = movie.find("span", class_="meta-year")
    film["year"] = year.text.strip().replace("(", "").replace(")", "")
    print(film["year"])


    RT_score = movie.find("span", class_="tMeterScore")
    film["RT_score"] = RT_score.text.strip()
    print(film["RT_score"])

    meta_details = movie.find_all("p", class_="meta-detail")
    
    for meta in meta_details:
        
        title = meta.find("span", class_="title").text.strip()
        meta.find("span").decompose()
        text = meta.text.strip()
        text = " ".join(text.split())


        # normalize key
        clean_title = title.lower().replace(" ", "_").replace(":", "")

        if clean_title == "starring":
            clean_title = "cast"

        if clean_title == "directed_by":
            clean_title = "director"


        film[clean_title] = text
        print(title)
        print(film[clean_title])
    return film

"""

    critics = movie.find_all("div", "info critics-consensus")
    critics_consensus = []
    for opinions in critics:
        opinions = opinions.get_text()
        critics_consensus.append(opinions)
    film["critics_consensus"] = ' '.join(critics_consensus).strip().lstrip('Critics Consensus: ')

    info_synopsis = movie.find_all("div", "info synopsis")
    synopsis = []
    for words in info_synopsis:
        words = words.get_text()
        synopsis.append(words)
    film["synopsis"] = ' '.join(synopsis).strip().lstrip('Synopsis: ')

    info_cast = movie.find_all("div", "info cast")
    cast = []
    for names in info_cast:
        names = names.get_text().casefold().strip()
        cast.append(names)
    film["cast"] = ' '.join(cast).strip().lstrip('Starring: ')

    info_director = movie.find_all("div", "info director")
    director = []
    for names in info_director:
        names = names.get_text().casefold().strip()
        director.append(names)
    film["director"] = ' '.join(director).strip().lstrip('Directed By: ')
"""


if __name__ == "__main__":
    main()

