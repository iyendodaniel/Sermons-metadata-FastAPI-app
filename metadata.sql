CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (username, email)
VALUES 
('daniel', 'iyendodaniel4@gmail.com'),
('david', 'iyendodavid19@gmail.com');

SELECT * FROM users;



CREATE TABLE sermons (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    series VARCHAR(100),
    tags TEXT,
    date DATE NOT NULL,
    duration VARCHAR(20),
    thumbnail_url TEXT,
    audio_url TEXT,
    top_played BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
