-- Add a new task
INSERT INTO Tasks (title, description, priority)
VALUES ('Complete Project', 'Design storage architecture', 'High');

-- Display all tasks
SELECT * FROM Tasks;

-- Update task status
UPDATE Tasks
SET status = 'Completed'
WHERE id = 1;

-- Update task priority
UPDATE Tasks
SET priority = 'Low'
WHERE id = 1;

-- Delete a task
DELETE FROM Tasks
WHERE id = 1;
