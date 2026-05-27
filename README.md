# Strategic Engineering Retention Analysis

Predictive People Analytics project using SQL, Python, and Power BI to mitigate turnover risks.

## 📌 Project Overview
This project shifts human resource analytics from **descriptive** ("what happened") to **prescriptive** ("what to do"). Using an employee attrition dataset, this end-to-end analytics solution identifies high-flight-risk employee segments, calculates the dynamic financial exposure of losing talent, and provides an interactive drill-through interface that acts as a **Decision Support System** for department managers to conduct proactive Stay Interviews.

---

## 🚀 Key Features

* **Predictive Financial Loss Engine:** Utilizes advanced DAX to dynamically calculate replacement costs ($\approx 1.5\times$ annual salary) based on filtered risk cross-sections, immediately highlighting a potential turnover loss exposure of **₹234.1 L**.
* **Interactive UX & Drill-Through Navigation:** Built a specialized navigation workflow enabling HR professionals to select a high-risk individual and jump directly to a personalized action center.
* **Prescriptive "Manager Advice" Logic:** Developed conditional text generation rules that evaluate individual employee stressors (low job satisfaction, heavy overtime, compensation gaps) to provide instant interview talking points.
* **Exploratory Data Analysis (EDA):** Visualizes the core root causes of attrition by dissecting patterns across department lines, job satisfaction scores, and employee distance from home.

---

## 📊 Dashboard Architecture & Visualizations

### 1. Executive Retention Overview
The main landing page gives an executive overview of the corporate attrition rate (9.03%) and total attrition cost, paired with a prioritized list filtering down into high-flight-risk segments. 

![Executive Dashboard Overview](01_Executive_Dashboard.png)

### 2. Employee Action Center (Drill-Through Page)
When an individual employee row is selected, users leverage the action button to transition into a granular, single-profile diagnostic view displaying their workload, tenure, satisfaction levels, and automated manager guidance text blocks.

![Employee Retention Action Plan](02_Employee_Retention_Action_Plan.png)

---

## 🛠️ Technical Stack & Implementation

* **Database Queries:** SQL (Used for extracting, filtering, and structuring corporate attrition data metrics).
* **Advanced Analytics:** Python (Utilized for descriptive statistics, correlation heatmaps, and employee sentiment parsing).
* **BI Platform:** Power BI Desktop
* **Data Modeling & Analytics Language:** DAX (Data Analysis Expressions)

### Core DAX Formulations Used:

#### Financial Exposure Calculation:
```dax
Potential Turnover Loss = 
VAR ReplacementMultiplier = 1.5
VAR HighRiskSalary = 
    SUMX(
        FILTER(
            'Employee_Attrition_DataSet', 
            'Employee_Attrition_DataSet'[JobSatisfaction] <= 2 && 'Employee_Attrition_DataSet'[OverTime] = "Yes"
        ), 
        'Employee_Attrition_DataSet'[MonthlyIncome] * 12
    )
RETURN 
HighRiskSalary * ReplacementMultiplier
