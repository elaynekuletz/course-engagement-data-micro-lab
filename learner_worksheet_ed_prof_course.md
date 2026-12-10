# Graduate Education Professional Course Worksheet: Data, Context & Practice Decisions

* **Dataset:** `course_engagement_micro_lab_200.csv` (200 synthetic student-section records)
* **Suggested Pacing:** 45–60 minute lab or 1-week asynchronous module
* **Goal:** Diagnose metric limits and equity/context blind spots before recommending a school, team, or program action.

---

## Quick Preview: First 10 Rows (`head -n 11`)

| student_id | term | department | section_id | modality | student_group | weekly_lms_logins | late_assignments | on_time_rate | assessment_score | support_flag | notes |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| S001 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | First-Gen | 14 | 1 | 0.90 | 86.5 | No | Steady participation |
| S002 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Traditional | 18 | 0 | 1.00 | 91.0 | No | Consistent weekly logs |
| S003 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Transfer | 9 | 3 | 0.70 | 76.0 | Yes | Missed week 4 lab |
| S004 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Part-Time | 7 | 4 | 0.60 | 72.5 | Yes | Evening work conflict |
| S005 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Traditional | 16 | 1 | 0.90 | 88.0 | No | On track |
| S006 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | First-Gen | 11 | 2 | 0.80 | 82.0 | No | Midterm rebound |
| S007 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Transfer | 13 | 1 | 0.90 | 85.0 | No | Strong peer discussion |
| S008 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Part-Time | 6 | 4 | 0.60 | 71.0 | Yes | Advisor outreach logged |
| S009 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | Traditional | 19 | 0 | 1.00 | 93.5 | No | High engagement |
| S010 | Fall 2025 | Curriculum & Instruction | CI-201-A | In-Person | First-Gen | 12 | 2 | 0.80 | 83.5 | No | Regular office hours |

---

## Step 1: Audit the Initial Claim (10 min)
Review the claim that higher logins and on-time rates track with stronger assessment scores while `support_flag = Yes` rows show lower scores.
* Where does the dataset align with that pattern, and where could a single summary metric mislead a decision-maker?

## Step 2: Disaggregate & Check Trigger Bias (15 min)
* Group records by `modality`, `student_group`, or `section_id`. Where do subgroup differences emerge?
* Examine `support_flag = Yes` rows. Explain **trigger/selection bias** in plain terms: why do flagged students often show lower scores or more late work even if support is helpful?

## Step 3: Identify Missing Variables & Structural Clues (10 min)
* List **two** variables absent from this file that an instructional leader, coach, or faculty team would need before acting.
* Sort sample entries in `notes` into **scheduling/work/life barriers** vs. **instructional/rubric/tool friction**.

## Step 4: Draft a School or Team Memo (15–20 min)
Write a **4–5 sentence memo** to a teaching team, principal, or department lead that states:
1. What this synthetic dataset *can* help surface early.
2. What it *cannot* prove on its own.
3. **One follow-up question or data check** to run before changing policy or launching a new intervention.
