# MOVIE RECOMMENDATION APPLICATION
#### Video Demo: <URL HERE>
#### Discription:

The Movie Recommendation Application is designed to simplify the task of choosing a movie to watch and avoid decision paralysis. Instead of spending extensive time scrolling through streaming app libraries, this program recommends three movies from a curated list. Currently, the list is populated from ["ESSENTIAL SCI-FI MOVIES TO WATCH NOW"](https://editorial.rottentomatoes.com/guide/essential-sci-fi-movies-of-all-time/) on Rotten Tomatoes. However, it could be easily expanded with other movie lists depending on user preferences.

When the program is used for the first time, it calls the **project_data.py** file. This file utilizes the requests and BeautifulSoup libraries to access and extract relevant information from the aforementioned link. The main function calls the `requests.get()` function to retrieve data from the website. It utilizes a loop to call the `get_film()` function to find data for each movie using BeautifulSoup. For each movie, **project_data.py** creates a dictionary containing key information such as rank, name, year, Rotten Tomatoes score (RT_score), cast, director, critics' consensus, and synopsis. These dictionaries are then added to a list containing all the movie data. Once all information has been retrieved from the link, **project_data.py** saves the list to a CSV file named **"movie_library.csv"**.

The project.py main function first calls `get_films_from_file()` that reads **"movie_library.csv"** into a list of films using **csv.DictReader**. Main calls `get_watched_films_from_file()` and `get_past_recommendations_from_file()` to get a list of previously watched films from **"watched_films.csv"** and a list of past recommendations from **"recommended_films.csv"** created in the previous session.

If the **"watched_films.csv"** file doesn't exist (indicating the first time the program is used), `get_watched_films_from_file()` creates an empty list called `watched_films[]`. If **"watched_films.csv"** exists, `main()` displays the content of the `past_recommendations[]` using a for-loop. Then it calls `get_watched_past_recommendations()` to prompt the user to enter movies they watched from `past_recommendations[]`. If the user enters any input in the command line after being prompted, the `get_watched_past_recommendations()` function compares each `past_recommendations[]` movie with the entered text. If there are matches, it eliminates seen movies from `films[]`, adding them to the list of `watched_films[]` (if it doesn't exist, it will be created). In the end, `get_watched_past_recommendations()` clears the list of `past_recommendations[]`.

If **"watched_films.csv"** doesn't exist, `get_past_recommendations_from_file()` returns a `FileNotFoundError` to `main()`. `main()` then passes this step. This step is not implemented within the `get_past_recommendations_from_file()` function to show anyone working with the program in the future all the code that displays anything to a user.

In the next step, `main()`, using a while loop where the length of `film_recommendations[]` needs to be three, calls `generate_and_show_options()`, which in turn utilizes the random library to select three random movies, adds them to a list of `film_recommendations[]`, and displays their names on the screen. `main()` then calls `get_watched_films()` in which the user is prompted to enter the names of any of the displayed movies they have already seen. If the user has seen any of the movies or enters any input in the command line after being prompted, the `get_watched_films()` function compares each recommended movie with the entered text. If there are matches, it eliminates seen movies from `film_recommendations[]` as well as from the list of `films[]`, adding them to the list of `watched_films[]` (if it doesn't exist, it will be created). At this moment, all the code within the loop is implemented, and `main()` checks if the conditions of the loop are satisfied. If the length of `film_recommendations[]` is not three, it runs again. Within the `generate_and_show_options()` function, depending on the length of `film_recommendations[]`, `random.choices()` is called for a number of movies that are missing in `film_recommendations[]`.

When the conditions of the loop are satisfied, `print_todays_recommendations()` is called, which displays all of `film_recommendations[]` with all available details.

Finally, the main function calls `save_films_to_file()`, where using `csv.DictWriter`, `films[]`, `watched_films[]`, and `film_recommendations[]` are saved to **"movie_library.csv"**, **"watched_films.csv"**, and **"recommended_films.csv"** accordingly.

This program not only accomplishes its appointed task of recommending movies while learning what was watched and recommended to avoid repetition but also leaves room to expand its database potential by adding more good movie lists relevant to users' personal tastes. Additionally, it could enhance user engagement by collecting data on all watched movies, which could be used to study users' preferences with more advanced code.













The Movie Recommendation Application simplifies the process of choosing a movie to watch and mitigates decision paralysis. Instead of spending extensive time browsing through streaming app libraries, this program suggests three movies from a curated list. Currently, the list is sourced from ["ESSENTIAL SCI-FI MOVIES TO WATCH NOW"](https://editorial.rottentomatoes.com/guide/essential-sci-fi-movies-of-all-time/) on Rotten Tomatoes. However, the application can be easily expanded with other movie lists based on user preferences.

#### How It Works
**Initialization:** Upon first use, the application calls the **project_data.py** file. This file utilizes the requests and BeautifulSoup libraries to extract relevant information from the provided link. The main function retrieves data using the requests.get method and parses it with BeautifulSoup. For each movie, **project_data.py** creates a dictionary containing key details such as rank, name, year, Rotten Tomatoes score, cast, director, critics' consensus, and synopsis. These dictionaries are then added to a list containing all the movie data. Once complete, the data is saved to a CSV file named **movie_library.csv**.

**Data Retrieval:** The **main.py** function first calls `get_films_from_file()` to read **movie_library.csv** into a list of films using csv.DictReader. It then retrieves previously watched films and past recommendations from their respective CSV files.

**Recommendations:** If the watched films file doesn't exist (indicating the first-time use), an empty list is created. The past recommendations are displayed, and the user is prompted to enter any watched movies from the list. If matches are found, the seen movies are removed from the recommendations and added to the watched films list. Afterward, the list of past recommendations is cleared.

**Film Selection:** Using a while loop, recommendations are generated until three unique options are available. `generate_and_show_options()` utilizes the random library to select movies not already recommended. The user is then prompted to indicate any watched movies from the suggestions, updating the recommendations accordingly.

**Final Recommendations:** Once three unique recommendations are available, they are displayed with all available details using `print_todays_recommendations()`.

**Data Persistence:** The main function calls `save_films_to_file()`, which uses csv.DictWriter to save films, watched films, and recommendations to their respective CSV files.

#### Expansion and Features
- The application can easily incorporate additional movie lists based on user preferences.
- It collects data on watched movies, facilitating future analysis to refine recommendations based on user preferences.

**Dependencies**
- `requests`
- `beautifulsoup4`
- `random`


**Dependencies**
requests
beautifulsoup4
random





The Movie Recommendation Application is designed to simplify the task of choosing a movie to watch and avoid choice paralysis. Instead of spending a lot of time scrolling through streaming app libraries, this program recommends three movies from a curated list. Currently, the list is populated from "The Best Sci-Fi Movies of All Time" link at Rotten Tomatoes. However, it could be easily expanded with other movie lists depanding on preferences of the user.

When the program is used for the first time, it calls the project_data.py file. This file utilizes the requests and BeautifulSoup libraries to access and extract relevant information from the aforementioned link. Main function calls request function get to retrieve data from the website. It uses loop to call get_film function to find data for each movie using BeautifulSoup. For each movie project_data.py creates a dictionary for each movie containing key information such as rank, name, year, Rotten Tomatoes score (RT_score), cast, director, critics' consensus, and synopsis. These dictionaries are then added to a list containing all the movie data. Once all information has been retrieved from the link, project_data.py saves the list to a CSV file named "movie library.csv".

The project.py main function st first calls get_films_from_file() that reads "movie library.csv" into list of films[] using csv.DictReader. Main calls get_watched_films_from_file() and get_past_recommendations_from_file() to get a list of previously watched_films[] from "watched films.csv" and list of past_recommendations[] from "recommended films.csv" created in previous session.

If "watched films.csv" file doesnt exist (program is used for the first time), get_watched_films_from_file() creates an empty list watched_films[]. If "watched films.csv" exists, main() displays the content of the past_recommendation[] usin for-loop. Then it calls get_watched_past_recommendations() in order to promt user to enter movies they watched from past_recommendations[]. If the user enters any input in the command line after being prompted, the get_watched_past_recommendations() function compares each past_recommendations[] movie with the entered text. If there are matches it eliminates seen movies from films[], adding them to the list of watched_films[] (if it doesn't exist, it will be created). In the end get_watched_past_recommendations() clears the list of past_recommendations[].

If "watched films.csv" doesnt exists, get_past_recommendations_from_file() returns FileNotFoundError to main(). main() then passes this step. This step is not implimented withing the get_past_recommendations_from_file() function in order to show anyone working with the program in the future all the code that dispalys anything to a user.

In the next step main(), using while loop, where lenth of film_recommendations[] needs to be three, calls generate_and_show_options(), which in turn utilizes the random library to select three random movies, adds them to a list of film_recommendations[] and displays their names on the screen. main() then calls get_watched_films() in which the user is prompted to enter the names of any of the displayed movies  they have already seen.If the user has seen any of the movies or enters any input in the command line after being prompted, get_watched_films() function compares each recommended movie with the entered text. If there are matches it eliminates seen movies from film_recommendations[] as well as from the list of films[], adding them to the list of watched_films[] (if it doesn't exist, it will be created). At this moment all the code withing the loop is implimented and main() checks if conditions of the loop are satisfied. If length of film_recommendations[] is not three, it runs again. Withing generate_and_show_options() function, depanding on the lenght of film_recommendations[], random.choices() are called for n-number of movies that are missing in film_recommendations[].

When conditions of the loop are satesfied print_todays_recommendations() is called, which displays all of film_recommendations[] with all available details.

Finally, the main function calls save_films_to_file(), where using csv.DictWriter, films[], watched_films[], and film_recommendations[]  are saved to "movie library.csv", "watched films.csv" and "recommended films.csv" accordingly.

This programm is not only accomplishes its appointed task of recoomending movies while learning of what was watched and recommended in order not to repeat itself. But also leaves lots of room to expand its database potential, by adding more good movie lists relavant to the users personal tastes. As well as collecting data on all watched movies that could be used to study users likes with more advenced code.

