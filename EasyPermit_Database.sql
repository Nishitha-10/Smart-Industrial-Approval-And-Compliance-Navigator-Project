-- EasyPermit Database
-- Run this file in MySQL Workbench.

CREATE DATABASE IF NOT EXISTS easypermit_db;
USE easypermit_db;

-- Table 1: Applicant and officer login details
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL
);

-- Table 2: Business applications
CREATE TABLE IF NOT EXISTS applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    application_code VARCHAR(20) UNIQUE,
    user_id INT NOT NULL,
    business_name VARCHAR(150) NOT NULL,
    industry_type VARCHAR(100),
    district VARCHAR(100),
    project_size VARCHAR(20),
    status VARCHAR(50) DEFAULT 'Submitted',
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Table 3: Department approval status
CREATE TABLE IF NOT EXISTS approvals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    application_code VARCHAR(20) NOT NULL,
    department_name VARCHAR(100) NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    FOREIGN KEY (application_code)
        REFERENCES applications(application_code)
        ON DELETE CASCADE
);

-- Demo officer login
INSERT IGNORE INTO users (name, email, password, role)
VALUES ('Demo Officer', 'officer@easypermit.demo', 'Officer@123', 'officer');
