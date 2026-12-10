import pandas as pd

df = pd.read_csv("course_engagement_micro_lab_200.csv")

# 1. Overall summary
print(df[["weekly_lms_logins", "late_assignments", "on_time_rate", "assessment_score"]].describe())

# 2. Subgroup & modality breakdown
print("\nBy student_group:")
print(df.groupby("student_group")[["on_time_rate", "assessment_score"]].mean().round(2))

print("\nBy modality:")
print(df.groupby("modality")[["weekly_lms_logins", "on_time_rate", "assessment_score"]].mean().round(2))

# 3. Check support flags
print("\nBy support_flag:")
print(df.groupby("support_flag")[["late_assignments", "on_time_rate", "assessment_score"]].agg(["count", "mean"]).round(2))
