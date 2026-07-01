HR Employee Attrition Analysis

Project Overview

This project analyzes employee attrition behavior using the IBM HR Analytics Employee Attrition dataset. The goal is to identify which factors (overtime, job role, income, department) are most strongly associated with employees leaving the company, and to pinpoint the highest-risk employee segments for targeted HR intervention.

This project goes beyond descriptive counts — all analysis uses attrition rate (%) rather than raw counts, so findings are comparable across segments of different sizes.

Tools & Technologies


Python (Pandas, Matplotlib)
SQL (Microsoft SQL Server / T-SQL)
Power BI


Dataset Information


Dataset: IBM HR Analytics Employee Attrition & Performance
Source: Kaggle (IBM sample dataset)
Records: 1,470 employees
Features: 35 columns covering demographics, job role, compensation, work-life balance, and attrition status


Data Quality Findings


No missing values (all 35 columns: 0 nulls) — this dataset is genuinely clean
No duplicate rows
3 constant columns identified and removed: EmployeeCount (all = 1), Over18 (all = 'Y'), StandardHours (all = 80) — these carry no analytical value since every employee has the same value
Final cleaned shape: 1,470 rows × 32 columns



Note: In the SQL database, Attrition and OverTime are stored as text (Yes/No), consistent with the original CSV and Python analysis.



Project Workflow


Data loading and exploration (Python)
Data cleaning — identify and remove constant columns
Attrition rate analysis by key factors (Python + SQL)
High-risk segment identification
Visualization (Python/Matplotlib)
Interactive dashboard (Power BI)


Key Findings

MetricValueTotal Employees1,470Employees Who Left237Overall Attrition Rate16.12%Highest Risk RoleSales Representative (39.76%)Lowest Risk RoleResearch Director (2.5%)Attrition — No Overtime10.44%Attrition — With Overtime30.53%Highest Risk SegmentSales Rep + Overtime (66.67%)

Business Insights

1. Overtime is the strongest single predictor of attrition.
Employees working overtime churn at 30.53% — nearly 3x the rate of employees without overtime (10.44%). This suggests burnout or work-life imbalance is a leading driver of attrition.

2. Sales Representatives are the highest-risk job role.
At 39.76% attrition, Sales Representatives leave at more than double the company average (16.12%). This is likely driven by performance pressure, high targets, and competitive external job markets for sales talent.

3. The highest-risk segment: Sales Representatives working overtime.
Combining the two strongest attrition predictors, Sales Representatives who also work overtime show a 66.67% attrition rate — meaning 2 out of every 3 employees in this segment leave the company. This is 4x the overall company average.


Note: This finding is based on a sample of 24 employees, so the true rate carries some uncertainty — but the direction is strongly consistent with the individual OverTime and JobRole findings.



4. Lower monthly income is associated with higher attrition.
Employees who left had a lower median monthly income than retained employees (confirmed via boxplot analysis). Compensation competitiveness, particularly for junior and sales roles, may be a factor.

Dashboard (Power BI)

File: dashboards/HR_Attrition_Analysis.pbix

KPI Cards:


Total Employees: 1,470
Employees Left: 237
Attrition Rate %: 16.12%
High Risk Segment %: 66.67% (Sales Rep + Overtime)


Charts:


Attrition Rate % by OverTime (column chart)
Attrition Rate % by Job Role (horizontal bar chart, sorted highest to lowest)


Interactive Slicers:


Department (Human Resources / Research & Development / Sales)
OverTime (Yes / No)
JobRole (all 9 roles)


All KPI cards and charts respond dynamically to slicer selections.

SQL Analysis

File: sql/hr_attrition_queries.sql

4 T-SQL queries covering:


Overall attrition rate (cross-verified against Python output: 1,470 / 237 / 16.12%)
Attrition rate by OverTime (10.44% vs 30.53%)
Attrition rate by JobRole (Sales Representative highest at 39.76%)
High-risk segment filter (Sales Representative + OverTime = Yes → 66.67%)


All SQL results exactly match Python outputs — cross-tool verification confirms data pipeline consistency.

Project Structure

HR-Attrition-Analysis/
│
├── dataset/          # IBM HR Attrition CSV
├── python/           # analysis.py — cleaning, analysis, 4 charts
├── sql/              # hr_attrition_queries.sql — 4 T-SQL queries
├── dashboards/       # HR_Attrition_Analysis.pbix — Power BI dashboard
├── screenshots/      # 4 exported chart PNGs
└── README.md

Python Charts Generated


attrition_distribution.png — Pie chart: overall Yes/No split
attrition_by_overtime.png — Bar chart: attrition rate by OverTime
attrition_by_jobrole.png — Horizontal bar: attrition rate by Job Role
income_vs_attrition.png — Boxplot: Monthly Income distribution by Attrition


Author

Uday Kumar Manjhi

Skills Demonstrated

Python • Pandas • Matplotlib • SQL (T-SQL / SQL Server) • Power BI • DAX Measures • Exploratory Data Analysis • Data Cleaning • Business Intelligence • HR Analytics