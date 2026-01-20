ELECT 
    Job_Role,
    COUNT(*) AS Demand
FROM jobs
GROUP BY Job_Role
ORDER BY Demand DESC;

-- 2. City-wise Job Demand
SELECT 
    City,
    COUNT(*) AS Job_Count
FROM jobs
GROUP BY City
ORDER BY Job_Count DESC;

-- 3. Average Salary by Experience Level
SELECT 
    Experience_Level,
    ROUND(AVG(Salary), 0) AS Avg_Salary
FROM jobs
GROUP BY Experience_Level
ORDER BY Avg_Salary DESC;

-- 4. Company-wise Hiring
SELECT 
    Company,
    COUNT(*) AS Openings
FROM jobs
GROUP BY Company
ORDER BY Openings DESC;

-- 5. Skill Demand (basic keyword check)
SELECT 
    CASE
        WHEN Skills LIKE '%Python%' THEN 'Python'
        WHEN Skills LIKE '%SQL%' THEN 'SQL'
        WHEN Skills LIKE '%Power BI%' THEN 'Power BI'
        WHEN Skills LIKE '%Excel%' THEN 'Excel'
        ELSE 'Other'
    END AS Skill,
    COUNT(*) AS Demand
FROM jobs
GROUP BY Skill
ORDER BY Demand DESC;