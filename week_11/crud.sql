PRAGMA foreign_keys = ON;

-- Loe Nintendo avaldatud mängud.
SELECT Game.name, Game.releaseYear
FROM Game
JOIN GamePublisher ON Game.id = GamePublisher.gameID
JOIN Publisher ON Publisher.id = GamePublisher.publisherID
WHERE Publisher.name = 'Nintendo'
ORDER BY Game.name;

-- Harjuta ühe ajutise kirjega.
SAVEPOINT harjutus;

INSERT INTO Game (id, name, releaseYear, description)
VALUES (-1, 'Harjutusmäng', 2025, 'Ajutine kirje');

SELECT * FROM Game WHERE id = -1;

UPDATE Game SET releaseYear = 2026 WHERE id = -1;

SELECT * FROM Game WHERE id = -1;

DELETE FROM Game WHERE id = -1;

SELECT * FROM Game WHERE id = -1;

ROLLBACK TO harjutus;
RELEASE harjutus;
