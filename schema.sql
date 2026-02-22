
CREATE DATABASE IF NOT EXISTS interview_db;
USE interview_db;

CREATE TABLE Recruiters (
  recruiter_id INT PRIMARY KEY AUTO_INCREMENT,
  recruiter_code VARCHAR(20) NOT NULL UNIQUE,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(100) NOT NULL UNIQUE,
  phone VARCHAR(15) UNIQUE,
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Candidates (
  candidate_id INT PRIMARY KEY AUTO_INCREMENT,
  email VARCHAR(100) NOT NULL UNIQUE,
  phone VARCHAR(15) UNIQUE,
  full_name VARCHAR(100) NOT NULL,
  experience_years DECIMAL(3,1) CHECK (experience_years >= 0),
  status ENUM('Applied','Shortlisted','Interviewed','Rejected','Hired') DEFAULT 'Applied',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE InterviewSlots (
  slot_id INT PRIMARY KEY AUTO_INCREMENT,
  recruiter_id INT NOT NULL,
  slot_date DATE NOT NULL,
  start_time TIME NOT NULL,
  end_time TIME NOT NULL,
  is_cancelled BOOLEAN DEFAULT FALSE,
  CONSTRAINT uq_recruiter_slot UNIQUE (recruiter_id, slot_date, start_time),
  CONSTRAINT chk_time CHECK (end_time > start_time),
  FOREIGN KEY (recruiter_id) REFERENCES Recruiters(recruiter_id)
    ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Bookings (
  booking_id INT PRIMARY KEY AUTO_INCREMENT,
  slot_id INT NOT NULL UNIQUE,
  candidate_id INT NOT NULL,
  status ENUM('Booked','Completed','No-Show','Cancelled') DEFAULT 'Booked',
  notes VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (slot_id) REFERENCES InterviewSlots(slot_id) ON DELETE CASCADE,
  FOREIGN KEY (candidate_id) REFERENCES Candidates(candidate_id) ON DELETE CASCADE
);

CREATE TABLE AuditLogs (
  log_id INT PRIMARY KEY AUTO_INCREMENT,
  entity VARCHAR(50) NOT NULL,
  action VARCHAR(50) NOT NULL,
  ref_id INT NOT NULL,
  action_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
