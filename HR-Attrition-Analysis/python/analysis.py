import pandas as pd
import os

data_path = os.path.join(os.path.dirname(__file__), "..", "dataset", "WA_Fn-UseC_-HR-Employee-Attrition.csv")
screenshots_dir = os.path.join(os.path.dirname(__file__), "..", "screenshots")
df = pd.read_csv(data_path)

print("Dataset Loaded Successfully!\n")
print(df.head())
print("\nShape:", df.shape)
print("\nColumns:", list(df.columns))
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print(df['EmployeeCount'].unique())
print(df['Over18'].unique())
print(df['StandardHours'].unique())
# Data Cleaning: remove constant columns with no analytical value
cols_to_drop = ['EmployeeCount', 'Over18', 'StandardHours']
df = df.drop(columns=cols_to_drop)
print(f"\nDropped constant columns: {cols_to_drop}")
print("New shape after cleaning:", df.shape)
print("\nAttrition Distribution:")
print(df['Attrition'].value_counts())

attrition_rate = (df['Attrition'].value_counts(normalize=True) * 100)
print("\nAttrition Rate (%):")
print(attrition_rate)
overtime_attrition = df.groupby('OverTime')['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)
print("\nAttrition Rate by OverTime:")
print(overtime_attrition)
jobrole_attrition = df.groupby('JobRole')['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
).sort_values(ascending=False)

print("\nAttrition Rate by Job Role:")
print(jobrole_attrition)
high_risk = df[(df['JobRole'] == 'Sales Representative') & (df['OverTime'] == 'Yes')]
high_risk_rate = (high_risk['Attrition'] == 'Yes').mean() * 100
print(f"\nHigh-Risk Segment (Sales Rep + Overtime): {high_risk_rate:.2f}% attrition")
print(f"Number of employees in this segment: {len(high_risk)}")
import matplotlib.pyplot as plt
plt.figure(figsize=(6,6))
df['Attrition'].value_counts().plot(kind='pie', autopct='%1.1f%%', labels=['No','Yes'])
plt.title('Employee Attrition Distribution')
plt.ylabel('')
plt.savefig(os.path.join(screenshots_dir, "attrition_distribution.png"), bbox_inches='tight')
plt.show()
overtime_attrition.plot(kind='bar', color=['steelblue','orange'])
plt.title('Attrition Rate by OverTime')
plt.xlabel('OverTime')
plt.ylabel('Attrition Rate (%)')
plt.xticks(rotation=0)
plt.savefig(os.path.join(screenshots_dir, "attrition_by_overtime.png"), bbox_inches='tight')
plt.show()
plt.figure(figsize=(8,6))
jobrole_attrition.plot(kind='barh', color='teal')
plt.title('Attrition Rate by Job Role')
plt.xlabel('Attrition Rate (%)')
plt.ylabel('Job Role')
plt.gca().invert_yaxis()
plt.savefig(os.path.join(screenshots_dir, "attrition_by_jobrole.png"), bbox_inches='tight')
plt.show()
plt.figure(figsize=(6,5))
df.boxplot(column='MonthlyIncome', by='Attrition')
plt.title('Monthly Income vs Attrition')
plt.suptitle('')  # removes the default ugly auto-title pandas adds
plt.xlabel('Attrition')
plt.ylabel('Monthly Income')
plt.savefig(os.path.join(screenshots_dir, "income_vs_attrition.png"), bbox_inches='tight')
plt.show()
