CREATE TABLE valuations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    company_name VARCHAR(255),
    multiplier DECIMAL(5,2),
    calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
