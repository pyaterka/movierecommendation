from pathlib import Path
import project_data 


def main():
    film_path = Path("users/movie_library.csv")

   
    watched_films_path = Path("users/watched_films.csv")
    past_recommendations_path = Path("usersrecommended_films.csv")

    if film_path.exists():
        print("exists")
    else:

        project_data.scrap_the_site()

main()