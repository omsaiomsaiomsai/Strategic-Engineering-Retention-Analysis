📁 Project DAX Documentation

1. Predictive Risk Analysis
Measure: Danger Zone Probability

Danger Zone Probability = CALCULATE([Attrition Rate], 'Employee_Attrition_DataSet'[Department] = "Engineering", 'Employee_Attrition_DataSet'[OverTime] = "Yes", 'Employee_Attrition_DataSet'[JobSatisfaction] <= 2)


2. Financial Impact Modeling
Measure: Total Attrition Cost

Total Attrition Cost = SUMX(FILTER('Employee_Attrition_DataSet', 'Employee_Attrition_DataSet'[Attrition] = "Yes"), 'Employee_Attrition_DataSet'[MonthlyIncome] * 12 * 1.5)

Measure: Potential Turnover Loss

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


3. Prescriptive Analytics (Manager Recommendations)
Measure: Manager Advice

Manager Advice = 
VAR Satisfaction = SELECTEDVALUE('Employee_Attrition_DataSet'[JobSatisfaction])
VAR OT = SELECTEDVALUE('Employee_Attrition_DataSet'[OverTime])
VAR Income = SELECTEDVALUE('Employee_Attrition_DataSet'[MonthlyIncome])

RETURN
SWITCH( TRUE(),
    Satisfaction <= 2 && OT = "Yes", "🚨 HIGH ALERT: This employee is overworked and unhappy. Focus the 'Stay Interview' on workload reduction and mental health support.",
    Satisfaction <= 2 && Income < 8000, "💰 PAY RISK: Satisfaction is low and salary is below segment average. Discuss compensation or performance bonuses.",
    OT = "Yes", "🕒 BURNOUT RISK: Frequent overtime detected. Discuss flexible hours or hiring additional support.",
    "✅ MONITOR: Currently stable, but conduct a standard career growth discussion."
)


4. Dynamic UI Elements
Measure: Dynamic Subtitle Text

Dynamic Subtitle Text = 
VAR Loss = [Potential Turnover Loss]
VAR FormattedLoss = 
    IF(
        Loss >= 100000, 
        FORMAT(Loss / 100000, "₹#0.0 L"), 
        FORMAT(Loss, "₹#,##0")
    )
RETURN 
"💡 PREDICTIVE INSIGHT: Employees in this segment are 2.2x more likely to resign than average (9.03%). Target them for 'Stay Interviews' to prevent " & FormattedLoss & " in turnover losses."

Measure: Dynamic Page Subtitle

Dynamic Page Subtitle = 
VAR EmpID = SELECTEDVALUE('Employee_Attrition_DataSet'[EmployeeID], "No Employee Selected")
VAR Dept = SELECTEDVALUE('Employee_Attrition_DataSet'[Department], "N/A")
RETURN 
"Currently analyzing data for " & EmpID & " | Department: " & Dept

