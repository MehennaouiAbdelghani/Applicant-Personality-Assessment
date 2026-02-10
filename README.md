# Applicant Personality Assessment (Big Five Model) - Odoo 17

## 👨‍💻 Author: abdelghani mehennaoui

---

## 📝 Module Overview

This module is a comprehensive solution designed specifically for Human Resources (HR) teams to conduct professional personality evaluations within Odoo 17. Based on the globally recognized **Big Five Personality Traits (OCEAN)** model, it provides scientific and accurate insights into a candidate's personality and their suitability for specific job roles.

## ✨ Key Features

- **Scientific Framework:** Measures the five core dimensions of personality: Openness, Conscientiousness, Extraversion, Agreeableness, and Neuroticism (Emotional Stability).
- **Extensive Question Bank:** Includes **50 carefully crafted questions** designed to detect inconsistencies and ensure result reliability.
- **Smart Countdown Timer:** A **15-minute** countdown with an **Auto-Submit** feature to ensure spontaneous and authentic responses.
- **Seamless Recruitment Integration:** Send tests and receive results directly from the Applicant's card (`hr.applicant`) in the Recruitment app.
- **Secure Candidate Portal:** Uses unique, tokenized links for each applicant to ensure privacy and data integrity.
- **Professional Reporting:** Generates a visually rich PDF report with charts summarizing the candidate's personality profile.
- **Multilingual Support:** Fully translated into **Arabic**, **English**, and **French**.

## 🛠️ Technical Insights

### 1. Scoring Logic
The module uses a weighted average calculation system. It programmatically handles **Reverse Scored Questions**, ensuring that if a question measures the opposite of a trait (e.g., "I prefer to stay in the background" for the Extraversion trait), the score is automatically inverted (1 become 5, etc.) to maintain accuracy.

### 2. Frontend & Timer (JavaScript)
The countdown timer is built using Odoo's modern JavaScript framework. It runs independently in the browser and triggers a hard submit of the test data when the 900-second (15-minute) limit is reached, preventing candidates from overthinking or "gaming" the results.

### 3. HR Analytics & Dashboards
The module provides four distinct ways to analyze data:
- **List View:** For quick comparison of overall scores across candidates.
- **Kanban View:** To manage the assessment pipeline from submission to validation.
- **Graph View:** To visualize personality trends based on job positions.
- **Pivot View:** For advanced data slicing and reporting.

## 🚀 How to Use

1. **Send Test:** Open a candidate's record in the Recruitment app and click the "Send Personality Test" button.
2. **Take Test:** The applicant receives an email with a secure link to the portal and performs the test under the pressure of the live timer.
3. **Review Results:** Once submitted, scores are instantly updated in Odoo with visual Gauge charts for each dimension.
4. **Final Decision:** HR can add internal notes, review the detailed answers, and print the PDF report for hiring meetings.

---
*Developed to enhance the efficiency of modern digital recruitment using Odoo 17.*
