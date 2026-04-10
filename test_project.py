import pytest
from project import get_films_from_file
from project import get_past_recommendations_from_file
from project import get_watched_films_from_file


def main():




    test_get_films_from_file()
    test_get_past_recommendations_from_file()
    test_get_watched_films_from_file()





def test_get_films_from_file():

    assert len(get_films_from_file("Best Music.csv")) == 149

def test_get_past_recommendations_from_file():

    assert get_past_recommendations_from_file("file.csv") == FileNotFoundError

def test_get_watched_films_from_file():

    assert len(get_watched_films_from_file("file.Csv")) == 0

    assert len(get_watched_films_from_file("watched films.csv")) != 0





if __name__ == "__main__":
    main()
