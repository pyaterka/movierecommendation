from pathlib import Path
import project_data 
import project




def main():

    film_path = Path("users/movie_library.csv")
    watched_films_path = Path("users/watched_films.csv")
    past_recommendations_path = Path("users/recommended_films.csv")

    films = project.get_films_from_file(film_path)
    watched_films = project.get_watched_films_from_file(watched_films_path)

### If the program used for the first time, it skips getting past recommendations

    past_recommendations = project.get_past_recommendations_from_file(past_recommendations_path)

### THIS PART SHOULD GO INSIDE THE FUNCTION maybe not. i do want it to be here on the front page

    if past_recommendations == FileNotFoundError:
        
        past_recommendations = []

    else:

        print("Last time recommendations were:")

        for film in past_recommendations:

            print(f"#{film['rank']} {film['name'].title()}")

        watched_films, films = project.get_watched_past_recommendations(past_recommendations, watched_films, films)

        past_recommendations.clear()

    film_recommendations = []

### If user had already seen movies in recommendations, the programm will generate more recommendations
### until it gets three previusly unseen movies, each time only replacing already seen movies

    while len(film_recommendations) != 3:

        random_films = []
        random_films = project.generate_and_show_options(films, film_recommendations)
        watched_films, film_recommendations, films = project.get_watched_films(random_films, film_recommendations, watched_films, films)

    print("Today's recommendations are:\n")

    project.print_todays_recommendations(film_recommendations)

    project.save_films_to_file(watched_films, film_recommendations, films)


main()