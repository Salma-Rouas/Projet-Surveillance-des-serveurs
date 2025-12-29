CREATE DATABASE monitoring;
USE monitoring;

CREATE TABLE servers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    ip_address VARCHAR(45),
    status ENUM('UP', 'DOWN', 'HORS_SERVICE') DEFAULT 'UP',
    last_check DATETIME
);

CREATE TABLE logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    server_id INT,
    old_status VARCHAR(20),
    new_status VARCHAR(20),
    date DATETIME,
    FOREIGN KEY (server_id) REFERENCES servers(id)
);

CREATE TABLE alerts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    server_id INT,
    message TEXT,
    date DATETIME,
    sent BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (server_id) REFERENCES servers(id)
);
select*from servers;


