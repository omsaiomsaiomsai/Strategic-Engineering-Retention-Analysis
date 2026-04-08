import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv('Employee_Attrition_DataSet.csv')

# 2. Data Cleaning for Analysis
df['Attrition_Numeric'] = df['Attrition'].map({'Yes': 1, 'No': 0})
df['OverTime_Numeric'] = df['OverTime'].map({'Yes': 1, 'No': 0})

# 3. CALCULATE KEY STATS (For your Resume)
avg_attrition = df['Attrition_Numeric'].mean() * 100
ot_impact = df.groupby('OverTime')['Attrition_Numeric'].mean() * 100
dept_impact = df.groupby('Department')['Attrition_Numeric'].mean() * 100

print("-" * 30)
print(f"OVERALL ATTRITION RATE: {avg_attrition:.2f}%")
print(f"ATTRITION (WITH OVERTIME): {ot_impact['Yes']:.2f}%")
print(f"ATTRITION (WITHOUT OVERTIME): {ot_impact['No']:.2f}%")
print("-" * 30)
print("TOP DEPARTMENTS BY LEAVERS:")
print(dept_impact.sort_values(ascending=False))
print("-" * 30)

# 4. VISUAL 1: Correlation Heatmap (The 'Why')
plt.figure(figsize=(12, 8))
# Selecting specific columns for a cleaner heatmap
cols = ['Age', 'JobLevel', 'YearsAtCompany', 'MonthlyIncome',
        'JobSatisfaction', 'WorkLifeBalance', 'DistanceFromHome', 'Attrition_Numeric']
sns.heatmap(df[cols].corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Analysis: Key Churn Drivers')
plt.savefig('attrition_heatmap.png') # This saves the image to your folder
plt.show()

# 5. VISUAL 2: Sentiment vs Attrition
plt.figure(figsize=(8, 6))
sns.barplot(x='JobSatisfaction', y='Attrition_Numeric', data=df, palette='magma')
plt.title('Impact of Job Satisfaction Sentiment on Attrition')
plt.savefig('sentiment_chart.png') # Saves the image
plt.show()




# --- PREDICTIVE 'DANGER ZONE' ANALYSIS ---

# Define a 'High Risk' group: Engineers who work Overtime and have low Satisfaction
high_risk_group = df[
    (df['Department'] == 'Engineering') &
    (df['OverTime'] == 'Yes') &
    (df['JobSatisfaction'] <= 2)
]

# Calculate the probability of this specific group leaving
risk_probability = high_risk_group['Attrition_Numeric'].mean() * 100

print("-" * 30)
print(f"PREDICTIVE INSIGHT: 'THE DANGER ZONE'")
print(f"Probability of resignation for Engineers + Overtime + Low Satisfaction: {risk_probability:.2f}%")
print("-" * 30)

# Compare this to the company average (which you found was 9.03%)
print(f"This group is {risk_probability / 9.03:.1f}x more likely to quit than the average employee.")
