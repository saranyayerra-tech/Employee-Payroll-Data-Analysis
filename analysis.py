import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Project folder
folder = Path(__file__).resolve().parent

# STEP 2: Read employee dataset
df = pd.read_csv(folder / "employee_payroll.csv")

print("EMPLOYEE PAYROLL DATA")
print(df.head())

# STEP 3: Remove duplicate records
df = df.drop_duplicates()

# STEP 4: Calculate overtime payment
df["OvertimePay"] = (
    df["OvertimeHours"] * df["OvertimeRate"]
)

# STEP 5: Calculate gross salary
df["GrossSalary"] = (
    df["BasicSalary"]
    + df["Allowances"]
    + df["OvertimePay"]
)

# STEP 6: Calculate net salary
df["NetSalary"] = (
    df["GrossSalary"] - df["Deductions"]
)

# STEP 7: Display salary details
print("\nSALARY DETAILS")

print(df[[
    "EmployeeName",
    "Department",
    "GrossSalary",
    "NetSalary"
]])

# STEP 8: Payroll summary
print("\nPAYROLL SUMMARY")

print("Total Employees:", len(df))
print("Total Gross Salary:", df["GrossSalary"].sum())
print("Total Net Salary:", df["NetSalary"].sum())
print("Average Net Salary:", df["NetSalary"].mean())

# STEP 9: Department analysis
print("\nDEPARTMENT WISE ANALYSIS")

department = df.groupby("Department").agg(
    TotalEmployees=("EmployeeID", "count"),
    AverageSalary=("NetSalary", "mean"),
    TotalPayroll=("NetSalary", "sum")
)

print(department.round(2))

# STEP 10: Top 5 highest paid employees
print("\nTOP 5 HIGHEST PAID EMPLOYEES")

top5 = df.nlargest(5, "NetSalary")

print(top5[[
    "EmployeeName",
    "Department",
    "NetSalary"
]])

# STEP 11: Create output folder
output = folder / "output"
output.mkdir(exist_ok=True)

# STEP 12: Save reports
df.to_csv(output / "cleaned_payroll_data.csv", index=False)

department.to_csv(output / "department_summary.csv")

top5.to_csv(output / "top_5_paid_employees.csv", index=False)

# STEP 13: Create bar chart
plt.figure(figsize=(9, 5))

department["TotalPayroll"].plot(kind="bar")

plt.title("Department Wise Payroll")
plt.xlabel("Department")
plt.ylabel("Total Net Payroll")

plt.tight_layout()
plt.savefig(output / "department_payroll.png")
plt.show()

# STEP 14: Create salary distribution chart
plt.figure(figsize=(9, 5))

plt.hist(df["NetSalary"], bins=8)

plt.title("Employee Salary Distribution")
plt.xlabel("Net Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig(output / "salary_distribution.png")
plt.show()

print("\nPROJECT EXECUTED SUCCESSFULLY!")
print("Check the output folder.")
