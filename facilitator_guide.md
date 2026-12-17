# Facilitator & Instructor Guide: Course Engagement Data Micro-Lab

* **Target Audience(s):**
  * Higher education faculty professional development (PD)
  * Graduate courses for pre-service and practicing education professionals
* **Dataset:** `course_engagement_micro_lab_200.csv` (200 sample student-section records across the terms Fall 2025 and Spring 2026)
* **Suggested License:** CC0 1.0 Universal (Public Domain Dedication — no attribution required; synthetic data for practice only)

---

## Learning Objectives

1. Learners will be able to identify relevant engagement/outcome columns and explain limitations of `weekly_lms_logins` as a measure of student learning.
2. Learners will be able to explain why lower scores on `support_flag = Yes` rows do not prove support outreach is ineffective.
3. Learners will be able to name at least two omitted variables absent from the dataset.
4. Learners will be able to recommend a low-burden instructional adjustment informed by the data.

---

## Facilitator Quick-Reference Numbers (v1 Clean Dataset)

* **Total Records:** `200` rows across `2` terms (`Fall 2025`, `Spring 2026`), `4` departments, `10` sections (`20` rows per section), and `3` modalities (`In-Person`, `Online`, `Hybrid`).
* **Support Flag Counts:** `45` rows (`22.5%`) have `support_flag = Yes`; `155` rows (`77.5%`) have `support_flag = No`.
* **Metric Ranges:**
  * `weekly_lms_logins`: `5` to `26` per week
  * `late_assignments`: `0` to `5`
  * `on_time_rate`: `0.50` to `1.00`
  * `assessment_score`: `68.0` to `94.0`
* **Key Debrief Anchors:**
  * **Flagged vs. Unflagged:** All `support_flag = Yes` rows in this dataset have `on_time_rate` between `0.50` and `0.70` and `assessment_score` between `68.0` and `79.0`. Use this to highlight trigger/selection bias. Flags follow struggle or outreach; they do not cause lower performance.
  * **High-Login / High-Score Pattern:** Rows with `on_time_rate = 1.00` (`0` late assignments) and `weekly_lms_logins` around `15–26` consistently sit in the `89.0–94.0` score band.
  * **Context Clues:** `Part-Time` and `Online` rows frequently mention work shifts, travel, district testing, or weekend catch-up—useful prompts for separating structural constraints from instructional issues.

---

## Sequence/Pacing

### Example A: 30-Minute Faculty Workshop
* **00–05 min | Frame the dilemma:** Share the opening claim and data dictionary; emphasize that the dataset is synthetic teaching data for low-stakes practice.
* **05–15 min | Small-group exploration (Steps 1–2):** Pairs or trios examine subgroup/modality slices and `support_flag = Yes` rows.
* **15–25 min | Missing context and bias check (Step 3):** Groups identify omitted variables and separate scheduling and context clues in `notes` from academic ability.
* **25–30 min | Suggest action (Step 4):** Each group shares one low-burden instructional adjustment and how they would avoid overreacting to noisy metrics.

### Example B: Asynchronous Graduate Module
* **Pre-work / Warm-up:** Learners read `data_dictionary.md` and inspect a portion of rows of the CSV.
* **Core lab (Steps 1–3):** Learners run group summaries by `modality`, `student_group`, and `support_flag`, then complete missing-context prompts.
* **Applied deliverable (Step 4):** Learners submit a short institutional memo and a brief reflection on data ethics, equity, or action limits.

---

## Addressing Common Misconceptions

* **Misconception: "Support flags cause lower scores."**
  * Point out selection/trigger bias: support flags in educational systems typically flag students *after* late work, low scores, or outreach needs appear. Comparing flagged vs. unflagged averages without accounting for baseline status conflates *who gets flagged* with *how well support works*.
* **Misconception: "More LMS logins always means better learning/engagement."**
  * Remind participants that `weekly_lms_logins` measures frequency of access, not comprehension or time on task. A student logging in briefly several times may behave differently from a working adult batching study sessions on weekends (as seen in several `Part-Time` and `Online` notes).
* **Misconception: "An average tells the whole story."**
  * Encourage learners to look at spread, subgroup context, and `notes` rather than treating a section or modality mean as a uniform student experience.

---

## Suggested Discussion Assessment Criteria

* **Evidence grounding:** Cites specific columns, values, or patterns from the CSV rather than guessing.
* **Critical equity lens:** Recognizes subgroup differences, missing context, or trigger/selection effects in `support_flag`.
* **Actionable judgment:** Proposes a realistic, proportionate next step aligned with the data.

---

## Additional Discussion Prompts

* **If groups finish early:**
  * *"What would change about your recommendation if you learned this was the first time students used the LMS?"*
* **If claims sound too certain:**
  * *"What alternative explanation fits the exact same numbers?"*

---

## Accessibility & Data Privacy

* **Accessibility Recommendations:** Provide handouts in an accessible document or web format(s) alongside plain text. If adding additional material/making edits, check headings and provide alt text for added images. Do not use color as the only method of conveying information.
* **Data Privacy Recommendation:** Remind learners to use *only* the provided dataset or other synthetically generated data. *Never* upload real student or staff records into shared files or online spaces.
