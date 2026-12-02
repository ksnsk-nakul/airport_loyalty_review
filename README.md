# Northern Lights Air — 2018 Loyalty Campaign Impact Analysis

## 1. Business Problem & Stakeholder Context
- **Stakeholder:** VP of Marketing, Northern Lights Air (NLA)
- **Decision to Support:** Evaluate whether the Feb–Apr 2018 enrollment promotion generated sustainable member growth and summer flight volume, and decide how to structure future campaigns.

## 2. Executive Summary & Key Findings
- **Finding 1 (Gross vs. Net):** ...
- **Finding 2 (Demographic Lift):** ...
- **Finding 3 (Summer Flight Impact):** ...

## 3. Data Model, Grain & Cleaning Assumptions
- **Schema & Grain:** (ER Diagram: [Link to ER Diagram](data/erd.png) | Grain: 1 loyalty_number = 1 customer, 1 flight = 1 row)
- **Data Hygiene:**
  - NULL handling: cancellation_year is NULL for active members
  - Date construction: enrollment_date and flight dates formatted as datetime
  - Join sanity checks: loyalty_number is unique in customer table

## 4. Business Metrics & Analytical Concepts
- **Metrics Dictionary:**
  | Metric | Definition |
  |---|---|
  | Gross | Total signups in promotion window |
  | Net | Gross - cancellations |
  | Churn Rate | (Cancellations / Gross) * 100 |
  | Demographic Lift | (Promo % - Standard %) / Standard % |
  | Booking Intensity | Total flights / Active members |
- **Methodology:**
  - YoY baseline: 2017 enrollment data
  - Cohort isolation: 2018 Promotion vs Standard
  - LOD: Row-level aggregation for flight metrics

## 5. Dashboard

[//]: # (- [Interactive Tableau Public Dashboard]&#40;https://public.tableau.com/views/loyaltydashboard/landing&#41; [Dashboard Link])
[//]: # (- ![Static Dashboard Screenshot]&#40;notebook/dashboard_screenshot.png&#41;)

## 6. Actionable Recommendations
1. **Targeting:** Focus on demographics with >200% lift ratio 
2. **Retention Guardrail:** Monitor promo cohort churn rate (18.7%) vs standard (12.3%)
3. **Seasonal Re-engagement:** Launch summer flight incentives for promo members (24.76 flights/loyalty_number vs 5.11 for standard)

## 7. Current Analysis Results
- Promo cohort: 16,737 members (28.5% of total)
- Summer 2018 flights: 24,040 promo flights vs 80,544 standard
- Demographic lift: 2.3x for college-educated customers
- Churn rate: 18.7% promo vs 12.3% standard

## 8. Next Steps
- Complete ER diagram and metrics documentation
- Add visualizations to notebook
- Validate data pipeline with production data

