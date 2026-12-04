from database import read_rows


def get_games_by_publisher(publisher_name):
    """Find games published by the given company."""
    sql = """
        SELECT Game.name, Publisher.name
        FROM Game
        JOIN GamePublisher ON Game.id = GamePublisher.gameId
        JOIN Publisher ON Publisher.id = GamePublisher.publisherId
        WHERE LOWER(Publisher.name) = LOWER(?)
        ORDER BY Game.name
    """
    return read_rows(sql, (publisher_name.strip(),))


if __name__ == "__main__":
    nimi = input("Sisesta kirjastaja nimi: ")
    mangud = get_games_by_publisher(nimi)
    if not mangud:
        print("Selle kirjastaja mänge ei leitud.")
    for game, publisher in mangud:
        print(f"{game} ({publisher})")
