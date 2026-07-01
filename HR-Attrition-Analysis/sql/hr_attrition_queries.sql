-- ============================================================
-- HR Employee Attrition Analysis - SQL Queries (T-SQL)
-- Database: Microsoft SQL Server
-- Table: dbo.EmployeeAttrition
-- Note: Attrition and OverTime stored as text (Yes/No)
-- ============================================================

-- Query 1: Overall attrition rate
-- Baseline metric — cross-verified with Python output: 1470 / 237 / 16.12%
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Rate_Pct
FROM dbo.EmployeeAttrition;

-- Query 2: Attrition rate by OverTime
-- Tests whether overtime is a predictor of attrition
-- Result: No = 10.44%, Yes = 30.53% (nearly 3x higher)
SELECT
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Rate_Pct
FROM dbo.EmployeeAttrition
GROUP BY OverTime;

-- Query 3: Attrition rate by Job Role (sorted highest to lowest)
-- Identifies which roles have the highest flight risk
-- Result: Sales Representative highest at 39.76%, Research Director lowest at 2.5%
SELECT
    JobRole,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Rate_Pct
FROM dbo.EmployeeAttrition
GROUP BY JobRole
ORDER BY Attrition_Rate_Pct DESC;

-- Query 4: High-risk segment — Sales Representatives working overtime
-- Combines the two strongest attrition predictors to find the highest-risk group
-- Result: 66.67% attrition (16 out of 24 employees left) — 4x the company average
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Rate_Pct
FROM dbo.EmployeeAttrition
WHERE JobRole = 'Sales Representative' AND OverTime = 'Yes';