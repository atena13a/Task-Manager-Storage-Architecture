-- Insert a new user
INSERT INTO Users (username, password_hash)
VALUES ('atena', 'sample_hash');

-- Insert a new task
INSERT INTO Tasks (user_id, title, description, priority)
VALUES (1, 'Complete Project', 'Design storage architecture', 'High');

-- Get all tasks of a user
SELECT * FROM Tasks
WHERE user_id = 1;

-- Update task status
UPDATE Tasks
SET status = 'Completed'
WHERE id = 1;

-- Delete a task
DELETE FROM Tasks
WHERE id = 1;
