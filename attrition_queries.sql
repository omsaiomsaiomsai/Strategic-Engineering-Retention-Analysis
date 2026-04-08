-- 1. Database and table setup--

CREATE DATABASE HR_Analytics_Project;
USE HR_Analytics_Project;

CREATE TABLE Employee_Data (
    EmployeeID VARCHAR(20) PRIMARY KEY,
    Age INT,
    Department VARCHAR(50),
    JobLevel INT,
    YearsAtCompany INT,
    MonthlyIncome INT,
    JobSatisfaction INT,
    WorkLifeBalance INT,
    OverTime VARCHAR(5),
    DistanceFromHome DECIMAL(10, 2),
    PromotionLast5Years VARCHAR(5),
    PerformanceRating INT,
    TrainingHoursLastYear INT,
    Attrition VARCHAR(5)
);

select * from Employee_Data LIMIT 10;



-- 2. General Attrition Calculation--

SELECT 
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Total_Leavers,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Rate
FROM Employee_Data;



-- 3. Attrition by department--

SELECT Department, 
       COUNT(*) AS Total_Employees,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Leavers,
       ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Pct
FROM Employee_Data
GROUP BY Department
ORDER BY Attrition_Pct DESC;



-- 4. Attrition by overtime--

SELECT OverTime, 
       COUNT(*) AS Total,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Leavers,
       ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS Attrition_Pct
FROM Employee_Data
GROUP BY OverTime;







