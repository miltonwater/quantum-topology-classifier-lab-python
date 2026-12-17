from TVShow import TVShow


def main() -> None:
    """Test the TVShow class."""
    show1: TVShow = TVShow("Stranger Things",
                           3,
                           "Fantasy",
                           [5, 4, 2, 5],
                           ["SciFi", "Kids", "Gore"])
    show2: TVShow = TVShow("Brooklyn Nine Nine",
                           8,
                           "Comedy",
                           [],
                           ["Crime", "TerryCrews"])
    # Expect Stranger Things 4.0
    print(show1.get_title(), show1.get_average_rating())
    # Expect 3 Fantasy
    print(show1.get_num_seasons(), show1.get_genre())
    # Expect True:
    print(show1.is_tagged("Kids"))
    # Expect False:
    print(show1.is_tagged("Crime"))

    # Expect Brooklyn Nine Nine -1
    print(show2.get_title(), show2.get_average_rating())
    # 8 Comedy
    print(show2.get_num_seasons(), show2.get_genre())
    # Expect False:
    print(show2.is_tagged("Kids"))
    # Expect True:
    print(show2.is_tagged("Crime"))

    # Expect False
    print(show1.is_tagged("Waffles"))
    show1.add_hashtag("Waffles")
    # Expect True
    print(show1.is_tagged("Waffles"))

    # Expect -1
    print(show2.get_average_rating())
    show2.add_rating(5)
    # Expect 5.0
    print(show2.get_average_rating())


if __name__ == "__main__":
    main()
