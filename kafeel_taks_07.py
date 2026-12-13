# ============================================================
#  PART A: SESSION EXERCISES (from the slides)
# ============================================================

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1) Element-wise multiplication on a NumPy array -> [2 4 6]
# Prediction: [2 4 6]
print(np.array([1, 2, 3]) * 2)

# 2) Repeating a Python list 2 times -> [1, 2, 3, 1, 2, 3]
# Prediction: [1, 2, 3, 1, 2, 3]
print([1, 2, 3] * 2)

# 3) Mean of [4, 8, 6] is 18 / 3 = 6.0
# Prediction: 6.0
a = np.array([4, 8, 6])
print(a.mean())

# 4) Boolean mask filters elements greater than 6 -> [12 8]
# Prediction: [12 8]
a = np.array([5, 12, 8])
print(a[a > 6])

# 5) DataFrame shape for 6 rows and 5 columns -> (6, 5)
# Prediction: (6, 5)
df = pd.read_csv("students.csv")
print(df.shape)

# 6) Highest value in the "python" column -> 95
# Prediction: 95
print(df["python"].max())


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------

df_ex2 = pd.read_csv("students.csv")
print(df_ex2.head())  # Bug 1 (prints bound method object instead of rows): head is a method, so call df.head()

print(df_ex2["python"].mean())  # Bug 2 (KeyError): column name in CSV is lowercase "python", not "Python"

# Bug 3 (ValueError): Python's `and` does not work on pandas Series; use `&` with parentheses around each condition
top_ex2 = df_ex2[(df_ex2["python"] >= 80) & (df_ex2["group"] == "B")]
print(top_ex2)

ranked_ex2 = df_ex2.sort_values("python", ascending=False)  # Bug 4 (NameError): boolean keyword is capitalized False, not false
print(ranked_ex2)


# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------

df_ex3 = pd.read_csv("students.csv")

# 1. Average attendance rounded to 2 decimal places
avg_attendance = round(df_ex3["attendance"].mean(), 2)
print(f"Average attendance: {avg_attendance}")

# 2. Students with attendance below 80
low_attendance = df_ex3[df_ex3["attendance"] < 80][["name", "attendance"]]
print(low_attendance)

# 3. Add "passed" column where python >= 50
df_ex3["passed"] = df_ex3["python"] >= 50

# 4. Save everything to results.csv without row index
df_ex3.to_csv("results.csv", index=False)
print("Saved results.csv")

# Bonus: average attendance per group
print("\nAverage attendance by group:")
print(df_ex3.groupby("group")["attendance"].mean())


# ============================================================
#  PART B: TASKS
# ============================================================

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------

marks_arr = np.array([72, 95, 64, 88, 45, 81, 77, 90])

mean_marks = marks_arr.mean()
max_marks = marks_arr.max()
min_marks = marks_arr.min()
print(f"Mean: {mean_marks}   Max: {max_marks}   Min: {min_marks}")

above_mean = marks_arr[marks_arr > mean_marks]
print(f"Above mean: {above_mean}")

count_80_plus = np.sum(marks_arr >= 80)
print(f"80 or more: {count_80_plus}")

with_bonus = marks_arr + 5
print(f"With bonus: {with_bonus}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1) Element-wise addition of two same-length arrays -> [11 22 33]
# Prediction: [11 22 33]
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))

# 2) Even elements (a % 2 == 0) from [4, 7, 9, 2] -> [4 2]
# Prediction: [4 2]
a_t2 = np.array([4, 7, 9, 2])
print(a_t2[a_t2 % 2 == 0])

# 3) arange(1, 6) generates integers from 1 up to 5 -> [1 2 3 4 5]
# Prediction: [1 2 3 4 5]
print(np.arange(1, 6))

# 4) DataFrame with 3 rows and 2 columns -> (3, 2)
# Prediction: (3, 2)
df_t2 = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(df_t2.shape)

# 5) Sum of column "y" (4 + 5 + 6) -> 15
# Prediction: 15
print(df_t2["y"].sum())

# 6) Two rows have x > 1 (x=2 and x=3) -> length 2
# Prediction: 2
print(len(df_t2[df_t2["x"] > 1]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------

df_t3 = pd.read_csv("students.csv")
print(df_t3.shape)  # Bug 1 (TypeError): shape is a tuple attribute on a DataFrame, not a callable method

avg_t3 = df_t3["python"].mean()  # Bug 2 (prints bound method instead of float): .mean needs parentheses () to call it
print("Average:", avg_t3)

# Bug 3 (TypeError / operator precedence): `&` binds tighter than `>` and `==`, so wrap each condition in ()
good_t3 = df_t3[(df_t3["attendance"] > 80) & (df_t3["python"] > 60)]
good_t3.to_csv("good.csv", index=False)  # Bug 4 (NameError): boolean keyword is True/False, not lowercase false


# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------

def get_grade(marks):
    """Return a letter grade for numerical marks out of 100."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


df_t4 = pd.read_csv("students.csv")

# 1. Shape (rows, columns) and first 3 rows
print("Shape:", df_t4.shape)
print(df_t4.head(3))

# 2. Topper in python (name and marks)
topper_row = df_t4.loc[df_t4["python"].idxmax()]
print(f"Topper: {topper_row['name']} {topper_row['python']}")

# 3. Average of python and biology
print(f"Python average: {df_t4['python'].mean():.2f}")
print(f"Biology average: {df_t4['biology'].mean():.2f}")

# 4. Missing values per column
print("\nMissing values per column:")
print(df_t4.isna().sum())

# 5. Average python mark per group
group_avg = df_t4.groupby("group")["python"].mean()
print("Group averages:", ", ".join(f"{grp} {val:.1f}" for grp, val in group_avg.items()))

# 6. Add "grade" column using get_grade() and .apply()
df_t4["grade"] = df_t4["python"].apply(get_grade)

# 7. Sort by python descending and save to class_report.xlsx
sorted_report = df_t4.sort_values("python", ascending=False)
sorted_report.to_excel("class_report.xlsx", index=False)
print("Saved class_report.xlsx")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Public Policy / E-Governance dataset: service portals across districts
# with monthly citizen applications, digital adoption rate (%), and portal tier.

governance_df = pd.DataFrame({
    "district": ["Lahore", "Multan", "Rawalpindi", "Faisalabad", "Sialkot", "Bahawalpur"],
    "portal_tier": ["Tier 1", "Tier 2", "Tier 1", "Tier 1", "Tier 2", "Tier 2"],
    "monthly_applications": [4200, 1650, 2300, 3100, 1420, 1180],
    "digital_adoption_pct": [78.5, 54.0, 66.2, 69.8, 59.4, 48.5],
})

# 1. Shows the first 5 rows and summary statistics for numeric columns
print("\n--- Governance Dataset Head ---")
print(governance_df.head())
print("\n--- Governance Dataset Summary ---")
print(governance_df.describe())

# 2. Filters districts with digital adoption of 60% or higher
high_adoption_df = governance_df[governance_df["digital_adoption_pct"] >= 60.0]
print("\n--- Districts with 60%+ Digital Adoption ---")
print(high_adoption_df)

# 3. Sorts districts from highest to lowest monthly applications
sorted_governance_df = governance_df.sort_values("monthly_applications", ascending=False)
print("\n--- Sorted by Monthly Applications ---")
print(sorted_governance_df)

# 4. Groups by portal_tier to compare average applications and digital adoption
tier_summary = governance_df.groupby("portal_tier")[["monthly_applications", "digital_adoption_pct"]].mean()
print("\n--- Average Metrics by Portal Tier ---")
print(tier_summary)

# 5. Saves the sorted governance dataset to a CSV file without index
sorted_governance_df.to_csv("governance_portal_report.csv", index=False)
print("Saved governance_portal_report.csv")