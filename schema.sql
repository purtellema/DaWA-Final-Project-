DROP TABLE IF EXISTS ratings CASCADE;
DROP TABLE IF EXISTS seasons CASCADE;
DROP TABLE IF EXISTS shows CASCADE;
DROP TABLE IF EXISTS users CASCADE;
DROP TABLE IF EXISTS genres CASCADE;

CREATE TABLE genres (
    genre_id SERIAL PRIMARY KEY,
    genre_name VARCHAR(50) NOT NULL UNIQUE);

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    dob DATE NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    favorite_genre_id INTEGER REFERENCES genres(genre_id));

CREATE TABLE shows (
    show_id SERIAL PRIMARY KEY,
    show_name VARCHAR(150) NOT NULL,
    genre_id INTEGER NOT NULL REFERENCES genres(genre_id),
    first_aired DATE,
    last_aired DATE,
    rating_count INTEGER NOT NULL DEFAULT 0);

CREATE TABLE seasons (
    season_id SERIAL PRIMARY KEY,
    show_id INTEGER NOT NULL REFERENCES shows(show_id) ON DELETE CASCADE,
    season_number INTEGER NOT NULL CHECK (season_number >= 1),
    episode_count INTEGER NOT NULL CHECK (episode_count >= 1),
    first_aired DATE,
    last_aired DATE,
    CONSTRAINT unique_show_season UNIQUE (show_id, season_number));

CREATE TABLE ratings (
    rating_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    season_id INTEGER NOT NULL REFERENCES seasons(season_id) ON DELETE CASCADE,
    score INTEGER NOT NULL CHECK (score >= 1 AND score <= 10),
    review_text TEXT,
    rated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_user_season_rating UNIQUE (user_id, season_id));



INSERT INTO genres (genre_name) VALUES
('Drama'),
('Comedy'),
('Sci-Fi'),
('Crime'),
('Fantasy'),
('Animation');


INSERT INTO users (first_name, last_name, dob, email, favorite_genre_id) VALUES
('Maya', 'Lin', '2003-04-12', 'maya.lin@example.com', 3),
('Jordan', 'Patel', '2002-11-28', 'jordan.patel@example.com', 1),
('Elena', 'Rostova', '2004-01-19', 'elena.rostova@example.com', 4),
('Marcus', 'Vance', '2001-08-05', 'marcus.vance@example.com', 2),
('Devon', 'Brooks', '2003-06-30', 'devon.brooks@example.com', 5),
('Chloe', 'Kim', '2002-09-14', 'chloe.kim@example.com', 6),
('Liam', 'OConnor', '2003-12-03', 'liam.oconnor@example.com', 1),
('Sofia', 'Alvarez', '2004-02-22', 'sofia.alvarez@example.com', NULL);



INSERT INTO shows (show_name, genre_id, first_aired, last_aired, rating_count) VALUES
('Severance', 3, '2022-02-18', NULL, 0),
('The Bear', 1, '2022-06-23', NULL, 0),
('Breaking Bad', 4, '2008-01-20', '2013-09-29', 0),
('Abbott Elementary', 2, '2021-12-07', NULL, 0),
('Arcane', 6, '2021-11-06', '2024-11-23', 0),
('Succession', 1, '2018-06-03', '2023-05-28', 0),
('Stranger Things', 5, '2016-07-15', '2025-12-31', 0),
('Dark', 3, '2017-12-01', '2020-06-27', 0);



INSERT INTO seasons (show_id, season_number, episode_count, first_aired, last_aired) VALUES
(1, 1, 9, '2022-02-18', '2022-04-08'),
(1, 2, 10, '2025-01-17', '2025-03-21'),
(2, 1, 8, '2022-06-23', '2022-06-23'),
(2, 2, 10, '2023-06-22', '2023-06-22'),
(3, 1, 7, '2008-01-20', '2008-03-09'),
(3, 2, 13, '2009-03-08', '2009-05-31'),
(4, 1, 13, '2021-12-07', '2022-04-12'),
(4, 2, 22, '2022-09-21', '2023-04-19'),
(5, 1, 9, '2021-11-06', '2021-11-20'),
(5, 2, 9, '2024-11-09', '2024-11-23'),
(6, 1, 10, '2018-06-03', '2018-08-05'),
(6, 2, 10, '2019-08-11', '2019-10-13'),
(7, 1, 8, '2016-07-15', '2016-07-15'),
(7, 2, 9, '2017-10-27', '2017-10-27'),
(8, 1, 10, '2017-12-01', '2017-12-01'),
(8, 2, 8, '2019-06-21', '2019-06-21');



INSERT INTO ratings (user_id, season_id, score, review_text) VALUES
(1, 1, 10, 'One of the sharpest sci-fi concepts on TV with an unforgettable finale.'),
(2, 1, 9, 'Slow burn at first, then impossible to stop watching.'),
(3, 1, 9, 'Incredible set design and tension throughout.'),
(4, 2, 8, 'Expands the world nicely while keeping the mystery tight.'),
(5, 2, 9, 'Strong follow-up season with great character payoffs.'),
(2, 3, 9, 'Stressful in the best way possible. Episode 7 is a masterpiece.'),
(4, 3, 8, 'Fast-paced kitchen drama with grounded characters.'),
(7, 3, 10, 'Authentic dialogue and fantastic ensemble acting.'),
(1, 4, 10, 'Forks alone makes this one of the best seasons of television.'),
(6, 4, 9, 'Every character gets room to grow.'),
(3, 5, 9, 'Tight seven-episode setup that hooks you immediately.'),
(7, 5, 8, 'Dark humor mixed with escalating stakes.'),
(8, 5, 9, 'Great pilot and strong character transformation.'),
(2, 6, 9, 'Introduces iconic characters and raises the tension.'),
(3, 6, 10, 'Phenomenal writing from start to finish.'),
(4, 7, 8, 'Warm, funny mockumentary that finds its voice right away.'),
(6, 7, 9, 'Easy comfort watch with sharp comedic timing.'),
(8, 7, 8, 'Love the cast chemistry.'),
(4, 8, 9, 'Even funnier in season two with higher stakes for the school.'),
(5, 8, 8, 'Consistent laughs across all 22 episodes.'),
(1, 9, 10, 'Every frame looks like a painting and the story hits hard.'),
(5, 9, 9, 'Exceeded every expectation for an animated adaptation.'),
(6, 9, 10, 'Unmatched soundtrack and emotional pacing.'),
(6, 10, 9, 'Ambitious, visually stunning conclusion.'),
(1, 11, 8, 'Takes a few episodes to click, then becomes addictive.'),
(7, 11, 9, 'Razor-sharp dialogue and brutal family dynamics.'),
(2, 12, 10, 'Peak television—every episode feels like an event.'),
(5, 13, 9, 'Nostalgic 80s atmosphere with genuine mystery.'),
(8, 14, 8, 'Builds nicely on the first season.'),
(1, 15, 9, 'Complex time-travel puzzle that actually rewards paying attention.'),
(3, 16, 9, 'Raises the stakes across every timeline without losing emotional weight.'),
(7, 16, 8, 'Mind-bending twists that reward rewatching earlier episodes.');


UPDATE shows s
SET rating_count = (
    SELECT COUNT(*)
    FROM ratings r
    JOIN seasons ss ON r.season_id = ss.season_id
    WHERE ss.show_id = s.show_id
);



