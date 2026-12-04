from database import read_rows


def get_games():
    return read_rows("SELECT id, name, releaseYear FROM Game ORDER BY id")


def get_game_genres():
    sql = """
        SELECT Game.name, Genre.name
        FROM Game
        JOIN GengreInGame ON Game.id = GengreInGame.gameId
        JOIN Genre ON Genre.id = GengreInGame.genreId
        ORDER BY Game.name, Genre.name
    """
    mangud = {}
    for name, genre in read_rows(sql):
        if name not in mangud:
            mangud[name] = []
        mangud[name].append(genre)
    return mangud


if __name__ == "__main__":
    genres = get_game_genres()
    for game_id, name, year in get_games():
        genre_text = ", ".join(genres.get(name, []))
        print(f"{game_id}. {name} ({year}) - {genre_text}")
