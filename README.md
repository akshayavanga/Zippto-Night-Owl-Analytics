Zippto Night Owl — Data Analytics & Unit Economics

An end-to-end data analytics project analysing approximately 300,000 food-delivery order records across 16 weeks to evaluate night-time demand, customer behaviour, delivery performance, unit economics, and a free-delivery experiment.

Project Overview

Zippto Night Owl investigates whether expanding and incentivising late-night food delivery can create sustainable business growth.

The analysis focuses on:

- Night-time demand patterns (00:00–04:00 IST)
- City-level GMV and profitability
- Customer repeat behaviour
- Delivery performance
- Contribution margin and unit economics
- Free-delivery experiment effectiveness

Business Questions

The project answers all 12 business questions provided in the challenge, covering data quality, demand, revenue, profitability, customer retention, refunds, and experiment performance.

Tools & Technologies

- Python
- Pandas
- NumPy
- Google Colab
- Power BI
- Streamlit
- Statistical hypothesis testing
- Data visualisation

Key Findings

Metric| Result
Cleaned delivered orders| 316,981
Night order share since launch| 24.66%
Night repeat rate| 48.25%
Night on-time delivery| 68.84%
Day on-time delivery| 68.90%
Night contribution margin/order| ₹19.92
Day contribution margin/order| ₹92.27
Experiment lift in night orders per assigned user| 3.20%

Net GMV by City Since Launch

City| Net GMV (INR)
Bengaluru| ₹32,267,523.29
Mumbai| ₹29,292,680.89
Gurugram| ₹17,100,106.98
Hyderabad| ₹16,890,348.57

Experiment Analysis

The free-delivery experiment showed:

- Night orders per assigned user increased by 3.20%.
- Overall orders per user increased from 4.089 to 4.218.
- The increase in orders per user was statistically significant.
- Conversion rate and average order value did not show statistically significant improvements.
- Contribution margin per order declined from ₹76.54 to ₹72.40.

Recommendation: Avoid universal free delivery. Use targeted offers with contribution-margin safeguards.

Dashboard

An interactive Power BI dashboard was developed to explore:

- Overall order and GMV performance
- Day versus night comparisons
- City-wise GMV
- Weekly order trends
- Experiment performance

Dashboard file: "Zippto_Night_Owl_Dashboard.pbix"

Repository Contents

File| Description
"Zippto_Night_Owl_round2.ipynb"| Data cleaning, analysis and calculations
"Zippto_Night_Owl_Dashboard.pbix"| Power BI dashboard
"Zippto_Night_Owl_Final_Analytics_Report.pdf"| Complete analytics report
"Zippto_CFO_Decision_Memo.pdf"| Executive decision memo
"zippto_dashboard_data.csv.gz"| Processed dashboard dataset
"app.py"| Streamlit dashboard application
"requirements.txt"| Python dependencies
".gitignore"| Git ignore configuration

Data Quality & Validation

The project includes:

- Duplicate order handling
- Test-order exclusion
- Timestamp standardisation to IST
- City-name normalisation
- Refund matching and validation
- Experiment assignment validation
- Statistical testing of experiment results

Project Status

Completed: Data cleaning, business-question analysis, experiment evaluation, Power BI dashboard development, CFO decision memo, and final analytics report.

Author

Akshaya Vanga

GitHub: https://github.com/akshayavanga

Repository: https://github.com/akshayavanga/Zippto-Night-Owl-Analytics
