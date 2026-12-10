# Faculty PD Worksheet: Reading Between Course Metrics

* **Dataset:** `course_engagement_micro_lab_200.csv` (200 synthetic student-section records)
* **Session Length:** 25–35 minutes (small-group or individual reflection)
* **Goal:** Discuss what course averages and support flags can hide and consider potential instructional adjustments.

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

## Step 1: Inspect the Claim (5 min)
A colleague says: *"Students with more LMS logins and on-time work do better, and students with `support_flag = Yes` have lower scores—so we should examine how support outreach is handled."*
* Which columns help test engagement, timeliness, and outcomes?
* What does `weekly_lms_logins` miss about how a student actually studies?

## Step 2: Find the Hidden Catch (10 min)
* Compare `modality` (`In-Person`, `Online`, `Hybrid`) or `student_group` (`First-Gen`, `Traditional`, `Transfer`, `Part-Time`). What gets smoothed over if you only look at one overall average?
* Look at `support_flag = Yes` rows. Why is a lower score on flagged rows not proof that support outreach hurts or fails?

## Step 3: Name Missing Context (5 min)
* Consider missing factors (such as credit load, work schedules, or assignment weights) that would change how you read these numbers.
* Which `notes` entries suggest life/schedule friction rather than a lack of effort?

## Step 4: Propose One Low-Burden Course Adjustment (5–10 min)
* Propose a **small syllabus, pacing, or check-in adjustment** to pilot next term without adding busywork for students or the instructor.
* Name **one simple check** that to use afterward to see if that adjustment had the desired impact.
