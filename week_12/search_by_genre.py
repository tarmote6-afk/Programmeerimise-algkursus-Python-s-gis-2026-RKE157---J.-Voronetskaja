from database import read_rows


def get_games_by_genre(genre_name):
    sql = """
        SELECT Game.name, Game.releaseYear, Genre.name
        FROM Game
        JOIN GengreInGame ON Game.id = GengreInGame.gameId
        JOIN Genre ON Genre.id = GengreInGame.genreId
        WHERE LOWER(Genre.name) = LOWER(?)
        ORDER BY Game.name
    """
    return read_rows(sql, (genre_name.strip(),))


if __name__ == "__main__":
    zanr = input("Sisesta žanr: ")
    mangud = get_games_by_genre(zanr)
    if not mangud:
        print("Selle žanri mänge ei leitud.")
    for name, year, genre in mangud:
        print(f"{name} ({year}) - {genre}")
