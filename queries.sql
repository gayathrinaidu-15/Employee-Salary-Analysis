
-- 1. Average salary by department
SELECT Department, AVG(MonthlyIncome) AS AverageSalary
FROM employee
GROUP BY Department;

-- 2. Highest salary by department
SELECT Department, MAX(MonthlyIncome) AS HighestSalary
FROM employee
GROUP BY Department;

-- 3. Minimum and maximum salary
SELECT MIN(MonthlyIncome) AS MinimumSalary,
       MAX(MonthlyIncome) AS MaximumSalary
FROM employee;

-- 4. Average salary by job role
SELECT JobRole, AVG(MonthlyIncome) AS AverageSalary
FROM employee
GROUP BY JobRole;

-- 5. Experience-wise salary
SELECT TotalWorkingYears, AVG(MonthlyIncome) AS AverageSalary
FROM employee
GROUP BY TotalWorkingYears
ORDER BY TotalWorkingYears;

-- 6. Employee count by department
SELECT Department, COUNT(*) AS EmployeeCount
FROM employee
GROUP BY Department;

-- 7. Average salary by job level
SELECT JobLevel, AVG(MonthlyIncome) AS AverageSalary
FROM employee
GROUP BY JobLevel;

-- 8. Top 10 highest-paid employees
SELECT EmployeeNumber, MonthlyIncome, Department, JobRole
FROM employee
ORDER BY MonthlyIncome DESC
LIMIT 10;

-- 9. Additional: Employee count by job role
SELECT JobRole, COUNT(*) AS EmployeeCount
FROM employee
GROUP BY JobRole;
