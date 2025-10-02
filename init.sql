CREATE DATABASE IF NOT EXISTS bugdb;
USE bugdb;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(255),
  password VARCHAR(255)
);

INSERT INTO users (username, password)
SELECT * FROM (SELECT 'admin', 'admin123') AS tmp
WHERE NOT EXISTS (
    SELECT username FROM users WHERE username = 'admin'
) LIMIT 1;

INSERT INTO users (username, password)
SELECT * FROM (SELECT 'guest', 'guest123') AS tmp
WHERE NOT EXISTS (
    SELECT username FROM users WHERE username = 'guest'
) LIMIT 1;

