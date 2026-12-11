# Exploratory Data Analysis & Board Visual Reporting (`plp-da-a4-student-eda-and-board-report`)

This repository contains two end-to-end data analytics engagements built with Python (`pandas`, `numpy`, `matplotlib`) and Google Looker Studio:

1. **Engagement 1 — County Education Office (`student_eda.ipynb`):** A structured five-step Exploratory Data Analysis (Structure, Univariate, Bivariate, Multivariate, and Hypotheses) across 1,200 secondary school students in six Kenyan counties, including subgroup segmentation, OLS trend-line modeling (`np.polyfit`), and targeted policy recommendations.
2. **Engagement 2 — Duka Electronics Board (`board_report.ipynb` & `dashboard.md`):** A mobile-ready, single-page executive visual report (`reports/duka_board_report.png`), a before-and-after chart makeover (`figures/before.png` vs. `figures/after.png`), and a public Looker Studio dashboard analyzing 1,000 H1 2026 hardware orders.

---

## Repository Structure

```text
plp-da-a4-student-eda-and-board-report/
├── README.md
├── requirements.txt
├── generate_data.py
├── student_eda.ipynb
├── board_report.ipynb
├── dashboard.md
├── figures/
│   ├── eda_hist_average_score.png
│   ├── eda_bar_at_risk_county.png
│   ├── eda_box_score_school_type.png
│   ├── eda_trend_study_hours.png
│   ├── before.png
│   └── after.png
└── reports/
    └── duka_board_report.png
```

---

**1. Clone the repository and install dependencies:**
```bash
git clone [https://github.com/oloo2/plp-da-a4-student-eda-and-board-report.git](https://github.com/oloo2/plp-da-a4-student-eda-and-board-report.git)
cd plp-da-a4-student-eda-and-board-report
pip install -r requirements.txt
```

---

**2. Generate both datasets (student_performance.csv and duka_sales.csv):**
```bash
python generate_data.py
```

---

**3. Execute the notebooks:**
Open student_eda.ipynb and board_report.ipynb in Jupyter Lab, VS Code, or Google Colab and run all cells from top to bottom to reproduce every statistical summary, figure in figures/, and the final report in reports/duka_board_report.png.

---

**Five Key EDA Insights (Engagement 1 — County Education Office)**
1. Symmetric Score Distribution With a 7.8% At-Risk Tail: Student average_score across Math, English, and Science is approximately symmetric around a mean of 72.3 (SD 8.5) and median of 72.5 (IQR 11.5), with 7.8% of learners classified as At Risk (<60), 54.1% Meeting (60–74), and 38.1% Exceeding (>=75).
2. Study Hours and Attendance Drive Academic Outcomes: Weekly study_hours (median 4.4 hrs, IQR 3.7 hrs, right-skewed) shows the strongest correlation with average_score ($r = 0.72$), followed by attendance_rate (median 0.82, IQR 0.16, left-skewed; $r = 0.43$).
3. Turkana Has the Highest Concentration of At-Risk Learners: Segmenting performance bands across all six counties reveals that Turkana carries the highest share of At Risk (<60) students, making it the top geographic priority for remedial intervention.
4. Private School Advantage Persists Across All Effort Levels: Private school learners outperform Public school peers by ~6.1 points on average, and multivariate pivot tables confirm this gap holds across every attendance band and every study-hour quartile—pointing to structural instructional differences rather than student effort alone.
5. Gender Parity & Quantified Study-Hour Slope: Male and female learners perform virtually identically (gap < 0.5 points). Fitting np.polyfit yields a linear slope of +2.18 points per additional weekly study hour ($R^2 = 0.518$, explaining 51.8% of score variance), though observational correlation does not prove causation.

---

**Duka Electronics H1 2026 Board Visual Report**
**Board Summary**
Duka Electronics delivered KES 71.7 million in revenue across 1,000 orders during the first half of 2026, with a typical order value of KES 55,000. Performance relies heavily on two engines: Laptops generated 57.9% of all revenue (KES 41.5 million), while our Nairobi flagship branch contributed 36.4% of total sales. However, monthly revenue peaked at KES 13.5 million in April before declining 19.3% by June, even accounting for one missing final day in June. Most purchases still happen in-store (58.3%) from standard retail customers. For the second half of 2026, the board should prioritize three actions: safeguard Nairobi laptop stock to prevent stockouts, bundle headphones and monitors with mid-tier smartphone and tablet sales to lift order values, and expand online and corporate account outreach across Mombasa, Nakuru, and Kisumu to reduce reliance on walk-in Nairobi traffic.
