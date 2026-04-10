import csv
import random
import project_data


def get_films_from_file(file):

    try:

        films = []
        with open(file) as csvfile:

            reader = csv.DictReader(csvfile)

            for row in reader:

                films.append({"rank": row["rank"], "name": row["name"], "year": row["year"], "RT_score": row["RT_score"], "critics_consensus": row["critics_consensus"], "synopsis": row["synopsis"], "cast": row["cast"], "director": row["director"]})

        return films

### If the program is used for the first time, it will call project_data file to scrape
### Rotten Tomatos for movie data

    except FileNotFoundError:

        project_data.scrap_the_site()

        films = []
        with open("users/movie_library.csv") as csvfile:

            reader = csv.DictReader(csvfile)

            for row in reader:

                films.append({"rank": row["rank"], "name": row["name"], "year": row["year"], "RT_score": row["RT_score"], "critics_consensus": row["critics_consensus"], "synopsis": row["synopsis"], "cast": row["cast"], "director": row["director"]})

        return films


def get_watched_films_from_file(file):

    watched_films = []
    try:

        with open(file) as csvfile:

            reader = csv.DictReader(csvfile)

            for row in reader:

                watched_films.append({"rank": row["rank"], "name": row["name"], "year": row["year"], "RT_score": row["RT_score"], "critics_consensus": row["critics_consensus"], "synopsis": row["synopsis"], "cast": row["cast"], "director": row["director"]})

        return watched_films

    except FileNotFoundError:

        return watched_films


def get_past_recommendations_from_file(file):


    try:

        past_recommendations = []

        with open(file) as csvfile:

            reader = csv.DictReader(csvfile)

            for row in reader:

                past_recommendations.append({"rank": row["rank"], "name": row["name"], "year": row["year"], "RT_score": row["RT_score"], "critics_consensus": row["critics_consensus"], "synopsis": row["synopsis"], "cast": row["cast"], "director": row["director"]})

        return past_recommendations

    except FileNotFoundError:

         return FileNotFoundError


def get_watched_past_recommendations(past_movie_recommendations, seen_movies, movies):

### This function gets input by the user of the movies that were watched from past recommendation. It adds the movies to a watched movie list
### and removes them from film list

    seen = str(input("From the movie list above, enter the name(s) of the movie(s) that you have seen:\n")).casefold()

    for movie in past_movie_recommendations:

            if movie['name'] in seen:

                seen_movies.append(movie)
                movies.remove(movie)

    return seen_movies, movies



def generate_and_show_options(movies, movie_recommendations):


### This function generates three or less random movie recommendations from the movie list and shows them to a user


    if len(movie_recommendations) == 0:

        random_movies = random.choices(movies, k=3)

        for movie in sorted(random_movies, key=lambda movie: int(movie['rank'])):

            print(f"#{movie['rank']} {movie['name'].title()}")

        return random_movies


    elif len(movie_recommendations) == 2:

        random_movies = []
        random_movie = random.choice(movies)
        random_movies.append(random_movie)

        for movie in sorted(random_movies, key=lambda movie: int(movie['rank'])):

            print(f"#{movie['rank']} {movie['name'].title()}")

        return random_movies


    else:

        random_movies = random.choices(movies, k=2)

        for movie in sorted(random_movies, key=lambda movie: int(movie['rank'])):

            print(f"#{movie['rank']} {movie['name'].title()}")

        return random_movies





def get_watched_films(random_movies, movie_recommendations, seen_movies, movies):

### This function takes input from the user of movies they have seen from the randomly generated list and adds it to
### watched movies list and removes them from the movie list

    seen = str(input("From the movie list above, enter the name(s) of the movie(s) that you have seen:\n")).casefold()

    if len(random_movies) == 1:

        for movie in random_movies:

            if movie['name'] in seen:

                seen_movies.append(movie)
                movies.remove(movie)

            else:

                movie_recommendations.append(movie)

        for movie in movie_recommendations:

            if movie['name'] in seen:

                seen_movies.append(movie)
                movies.remove(movie)
                movie_recommendations.remove(movie)

            else:

                pass

    else:

        for movie in random_movies:

            if movie['name'] in seen:
                seen_movies.append(movie)
                movies.remove(movie)

            else:
                movie_recommendations.append(movie)

        for movie in movie_recommendations:

            if movie['name'] in seen:

                seen_movies.append(movie)
                movies.remove(movie)
                movie_recommendations.remove(movie)

            else:

                pass

    return seen_movies, movie_recommendations, movies



def save_films_to_file(watched_movies, movie_recommendations, movies):


    with open("users/watched_films.csv", "w") as file:

        fieldnames = ["rank", "name", "year", "RT_score", "critics_consensus", "synopsis", "cast", "director"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for movie in watched_movies:
            writer.writerow({"rank": movie["rank"], "name": movie["name"], "year": movie["year"], "RT_score": movie["RT_score"], "critics_consensus": movie["critics_consensus"], "synopsis": movie["synopsis"], "cast": movie["cast"], "director": movie["director"]})


    with open("users/recommended_films.csv", "w") as file:

        fieldnames = ["rank", "name", "year", "RT_score", "critics_consensus", "synopsis", "cast", "director", "watch_status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for movie in movie_recommendations:
            writer.writerow({"rank": movie["rank"], "name": movie["name"], "year": movie["year"], "RT_score": movie["RT_score"], "critics_consensus": movie["critics_consensus"], "synopsis": movie["synopsis"], "cast": movie["cast"], "director": movie["director"]})


    with open("users/movie_library.csv", "w") as file:

        fieldnames = ["rank", "name", "year", "RT_score", "critics_consensus", "synopsis", "cast", "director", "watch_status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for movie in movies:
            writer.writerow({"rank": movie["rank"], "name": movie["name"], "year": movie["year"], "RT_score": movie["RT_score"], "critics_consensus": movie["critics_consensus"], "synopsis": movie["synopsis"], "cast": movie["cast"], "director": movie["director"]})


def print_todays_recommendations(movie_recommendations):

    for film in sorted(movie_recommendations, key=lambda film: int(film['rank'])):

        print(f"{film['name'].upper()} {film['year']} ranked #{film['rank']} by Rotten Toamtoes 150 Best Sci-Fi movies of all time")
        print(f"Director: {film['director'].title().lstrip('By: ')}  {film['cast'].title()}\n")
        print("Synopsis:")
        print(f"{film['synopsis'].rstrip('[More]')}\n")
        print("Critics consensus:")
        print(f"{film['critics_consensus'].rstrip('[More]')}\n\n")
        print("===================================================================\n\n")






if __name__ == "__main__":
    main()
