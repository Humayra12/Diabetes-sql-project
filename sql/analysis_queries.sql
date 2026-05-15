-- This file contains SQL queries I am writing to analyze a diabetes heathcare dataset.
-- The table is diabetes_data, and it has the following columns:
-- pregnencies, glucose, blood_pressure, skin_thickness, insulin, bmi, diabetes_pedigree_function, age, outcome.
-- Help generate SQL queries to analyze this dataset.
-- USE POSTGRESQL SYNTAX.


-- Query 1: Count the total number of rows in the diabetes_data table.
SELECT COUNT(*) AS total_rows
FROM diabetes_data;

-- Query 2: Diabetes rate by BMI category
SELECT 
    bmi_category,
    COUNT(*) AS total_patients,
    ROUND(AVG(outcome) ::numeric,3) AS diabetes_rate
FROM diabetes_data
GROUP BY bmi_category
ORDER BY diabetes_rate DESC;

-- Query 3: Average glucose level by age group
SELECT
    age_group,
    ROUND(AVG(glucose) ::numeric,2) AS avg_glucose
FROM diabetes_data
GROUP BY age_group
ORDER BY age_group;  

-- Query 4: Average blood pressure by diabetes outcome
SELECT
    outcome,
    ROUND(AVG(blood_pressure) ::numeric,2) AS avg_blood_pressure
FROM diabetes_data
GROUP BY outcome
ORDER BY outcome;   

-- Query 5: Basic dataset summary statistics
SELECT
    COUNT(*) AS total_patients,
    ROUND(AVG(glucose) ::numeric,1) AS avg_glucose,
    ROUND(AVG(bmi) ::numeric,1) AS avg_bmi,
    ROUND(AVG(age) ::numeric,1) AS avg_age,
    ROUND(AVG(bloodpressure) ::numeric,1) AS avg_bloodpressure
FROM diabetes_data;

-- Query 6: Patient count by age group
SELECT
age_group,
COUNT(*)AS patients
FROM diabetes_data
GROUP BY age_group
ORDER BY patients DESC;


-- Query 7: Patients with highest glucose levels
SELECT glucose, age, bmi, outcome
FROM diabetes_data
ORDER BY glucose DESC
LIMIT 10;

-- Query 8: Check for unrealistic glucose level
SELECT *
FROM diabetes_data
WHERE glucose <40 OR glucose >400;

SELECT *
FROM diabetes_data
WHERE bmi_category IS NULL;