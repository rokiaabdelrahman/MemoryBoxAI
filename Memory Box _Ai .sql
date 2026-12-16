
CREATE DATABASE MemoryBoxAI;

USE MemoryBoxAI;

-- Categories
CREATE TABLE Categories (
    CategoryID INT IDENTITY(1,1) PRIMARY KEY,
    CategoryName VARCHAR(100) NOT NULL UNIQUE
);

-- Memories
CREATE TABLE Memories (
    MemoryID INT IDENTITY(1,1) PRIMARY KEY,
    Title VARCHAR(200) NOT NULL,
    Description VARCHAR(MAX),
    CategoryID INT NOT NULL,
    MemoryType VARCHAR(20) NOT NULL,
    FilePath VARCHAR(500) NOT NULL,
    CreatedAt DATETIME DEFAULT GETDATE(),

    FOREIGN KEY (CategoryID)
    REFERENCES Categories(CategoryID)
);
GO

-- Tags
CREATE TABLE Tags (
    TagID INT IDENTITY(1,1) PRIMARY KEY,
    TagName VARCHAR(100) NOT NULL UNIQUE
);

-- 4. MemoryTags
CREATE TABLE MemoryTags (
    MemoryID INT NOT NULL,
    TagID INT NOT NULL,

    PRIMARY KEY (MemoryID, TagID),

    FOREIGN KEY (MemoryID)
    REFERENCES Memories(MemoryID),

    FOREIGN KEY (TagID)
    REFERENCES Tags(TagID)
);

-- MemoryConnections
CREATE TABLE MemoryConnections (
    ConnectionID INT IDENTITY(1,1) PRIMARY KEY,
    MemoryID1 INT NOT NULL,
    MemoryID2 INT NOT NULL,
    Cost INT NOT NULL DEFAULT 1,

    FOREIGN KEY (MemoryID1)
    REFERENCES Memories(MemoryID),

    FOREIGN KEY (MemoryID2)
    REFERENCES Memories(MemoryID),

    CHECK (Cost > 0),
    CHECK (MemoryID1 < MemoryID2),

    UNIQUE (MemoryID1, MemoryID2)
);

-- Display Tables
SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE';


-- Insert Categories
INSERT INTO Categories (CategoryName)
VALUES
('Study'),
('Personal'),
('Work');

-- Insert Memories
INSERT INTO Memories
(Title, Description, CategoryID, MemoryType, FilePath)
VALUES
('AI Lecture', 'Studied BFS and DFS algorithms',
 (SELECT CategoryID FROM Categories WHERE CategoryName = 'Study'),
 'PDF', 'Files/AI_Lecture.pdf'),

('Python Project', 'Working on a Python project',
 (SELECT CategoryID FROM Categories WHERE CategoryName = 'Study'),
 'PDF', 'Files/Python_Project.pdf'),

('Birthday', 'My friend birthday party',
 (SELECT CategoryID FROM Categories WHERE CategoryName = 'Personal'),
 'Image', 'Files/Birthday.jpg'),

('Meeting', 'Team project meeting',
 (SELECT CategoryID FROM Categories WHERE CategoryName = 'Work'),
 'Image', 'Files/Meeting.png');

-- Insert Tags
INSERT INTO Tags (TagName)
VALUES
('AI'),
('Python'),
('Friends'),
('Teamwork');

-- Insert MemoryTags
INSERT INTO MemoryTags (MemoryID, TagID)
SELECT m.MemoryID, t.TagID
FROM Memories m
CROSS JOIN Tags t
WHERE m.Title = 'AI Lecture'
AND t.TagName = 'AI';

INSERT INTO MemoryTags (MemoryID, TagID)
SELECT m.MemoryID, t.TagID
FROM Memories m
CROSS JOIN Tags t
WHERE m.Title = 'Python Project'
AND t.TagName = 'Python';

INSERT INTO MemoryTags (MemoryID, TagID)
SELECT m.MemoryID, t.TagID
FROM Memories m
CROSS JOIN Tags t
WHERE m.Title = 'Birthday'
AND t.TagName = 'Friends';

INSERT INTO MemoryTags (MemoryID, TagID)
SELECT m.MemoryID, t.TagID
FROM Memories m
CROSS JOIN Tags t
WHERE m.Title = 'Meeting'
AND t.TagName = 'Teamwork';
GO

-- Insert MemoryConnections
INSERT INTO MemoryConnections (MemoryID1, MemoryID2, Cost)
SELECT m1.MemoryID, m2.MemoryID, 1
FROM Memories m1
CROSS JOIN Memories m2
WHERE m1.Title = 'AI Lecture'
AND m2.Title = 'Python Project';

INSERT INTO MemoryConnections (MemoryID1, MemoryID2, Cost)
SELECT m1.MemoryID, m2.MemoryID, 2
FROM Memories m1
CROSS JOIN Memories m2
WHERE m1.Title = 'Python Project'
AND m2.Title = 'Meeting';

INSERT INTO MemoryConnections (MemoryID1, MemoryID2, Cost)
SELECT m1.MemoryID, m2.MemoryID, 4
FROM Memories m1
CROSS JOIN Memories m2
WHERE m1.Title = 'Birthday'
AND m2.Title = 'Meeting';
GO

-- Display All Data
SELECT * FROM Categories;
SELECT * FROM Memories;
SELECT * FROM Tags;
SELECT * FROM MemoryTags;
SELECT * FROM MemoryConnections;
GO

-- Display Connections With Memory Titles
SELECT
    m1.MemoryID,
    m1.Title AS Memory1,
    m2.MemoryID,
    m2.Title AS Memory2,
    mc.Cost
FROM MemoryConnections mc
JOIN Memories m1
    ON mc.MemoryID1 = m1.MemoryID
JOIN Memories m2
    ON mc.MemoryID2 = m2.MemoryID;
GO





SELECT MemoryID, Title, MemoryType, FilePath
FROM Memories;






SELECT * FROM Memories;
SELECT * FROM Categories;
SELECT * FROM Tags;
SELECT * FROM MemoryTags;