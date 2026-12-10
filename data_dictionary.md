# Data Dictionary: Course Engagement Micro-Lab Dataset

* **File:** `course_engagement_micro_lab_200.csv`
* **Rows:** 200 student-section records across Fall 2025 and Spring 2026
* **Data Type:** Synthetic teaching dataset created for higher-ed professional development and graduate education coursework (not institutional reporting)
* **Suggested License:** CC0 1.0 Universal

---

## Column Reference

| Column Name | Data Type | Allowed / Expected Values | Definition & Notes for Learners |
| :--- | :--- | :--- | :--- |
| `student_id` | String | `S001`–`S200` | Anonymized student id per row. Each row represents one student record in a given section. |
| `term` | String | `Fall 2025`, `Spring 2026` | Academic term in which the course section ran. Useful for checking term-to-term differences. |
| `department` | String | `Curriculum & Instruction`, `Educational Leadership`, `Special & Inclusive Ed`, `Instructional Tech` | Academic unit offering the course section. |
| `section_id` | String | `CI-201-A`, `CI-201-B`, `CI-201-C`, `EDL-510-A`, `EDL-510-B`, `EDL-510-C`, `SPED-405-A`, `SPED-405-B`, `IT-610-A`, `IT-610-B` | Specific course section identifier (10 sections, 20 rows each in the current file). |
| `modality` | String | `In-Person`, `Online`, `Hybrid` | Instructional delivery mode for the section. |
| `student_group` | String | `First-Gen`, `Traditional`, `Transfer`, `Part-Time` | Student demographic or enrollment profile label used to test subgroup breakdowns vs. overall averages. |
| `weekly_lms_logins` | Integer | Whole numbers (e.g., `5`–`26`) | Average weekly learning management system (LMS) logins recorded for the student. Higher logins do not automatically equal higher quality or deeper learning. |
| `late_assignments` | Integer | Whole numbers (e.g., `0`–`5`) | Count of assignments submitted after the due date during the term. |
| `on_time_rate` | Decimal | `0.00`–`1.00` (e.g., `0.50`–`1.00`) | Proportion of tracked assignments submitted on time. Check how this relates to `late_assignments` and course total assignments. |
| `assessment_score` | Decimal | `0.0`–`100.0` (e.g., `68.0`–`94.0`) | Course average or key assessment score on a 100-point scale. |
| `support_flag` | String | `Yes`, `No` | Indicates whether an advising, outreach, tutoring, or support flag was recorded. |
| `notes` | String | Short text phrases | Brief contextual notes as if entered by instructors or counselors (e.g., work conflicts, testing weeks, rubric questions, outreach). Helpful for generating hypotheses, not proof of causation. |

---

## Intentional Teaching Quirks & Limitations

* **Synthetic simulation:** Because rows are generated for instructional practice, patterns are cleaner and more consistent than raw SIS or LMS exports—remind learners not to generalize findings to real institutions.
* **Correlation vs. action:** A `support_flag` of `Yes` often appears alongside lower scores or more late work because flags are triggered when students struggle, not because support causes lower scores.
* **Context behind numbers:** `notes` hints at real-world constraints (such as shift work, school board meetings, or district testing), while omitting other key variables like prior GPA, credit load, or assignment weighting.
