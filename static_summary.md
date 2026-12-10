# Static Snapshot: Course Engagement Micro-Lab (200 Records)

> **Note:** Simulated teaching dataset (`course_engagement_micro_lab_200.csv`), for practice only (contains no real student data).

## At a Glance
* **Scope:** 200 student-section records across **Fall 2025** and **Spring 2026** (10 sections × 20 rows each; 4 departments; `In-Person`, `Online`, and `Hybrid` modalities).
* **Student Groups:** `First-Gen`, `Traditional`, `Transfer`, and `Part-Time`.
* **Support Flag Split:** **155 rows (**`77.5%`**)** have `support_flag = No`; **45 rows (**`22.5%`**)** have `support_flag = Yes`.

## Typical Patterns You Will Spot
* **Support Flag Clustering:** Every `support_flag = Yes` row in this dataset has `0.50–0.70` `on_time_rate` (`3–5` late assignments) and `assessment_score` values in the `68.0–79.0` range. Flags act as *early-warning/outreach markers*, not a cause of lower scores.
* **Modality & Pacing Differences:** `Online` rows often show higher `weekly_lms_logins` (including weekend or evening batching) than `In-Person` sections with similar scores.
* **Context in** `notes`**:** Comments point to evening shifts, district testing weeks, school board overlaps, rubric questions, and outreach. These can be useful clues for hypotheses, but are not proof of root cause.

## 3-Question Group Debrief (15 Minutes)
1. **What do you notice first?** Which number(s) or pattern(s) do you notice first?
2. **What is missing?** What wouldn't you know without talking to students or checking for additional context?
3. **What is a proportionate next step?** What small adjustment might help (and avoid overreacting to "noise")?
