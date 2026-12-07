# NovaCorp Employee Retention Analysis

People analytics for the **Accenture x DataSoc Datathon** — diagnosing why high-performing employees voluntarily leave NovaCorp, and where retention effort should go first.

Team: Kaleb Irawan and Sri Thirupathi. Findings were presented to an Accenture mentor.

## The business problem

NovaCorp suspected it was losing its best people — either because internal career progression was too slow, or because competitors were pulling them away. This project tests that premise against the data, then pinpoints the cohort most at risk.

## Data

Fictional dataset supplied for the datathon (NovaCorp is not a real company):

| File | Rows | Contents |
| --- | --- | --- |
| `data/employees.csv` | 13,403 | One row per employee — demographics, role, pay, HiPo flag, manager |
| `data/performance.csv` | 34,979 | Performance review history |
| `data/engagement.csv` | 55,971 | Engagement survey responses |
| `data/attrition_log.csv` | 1,400 | Exit records — type, reason, performance band at exit |

The four tables join cleanly: zero orphaned records, zero duplicate keys.

## Methods

Python (pandas, NumPy, SciPy) with hypothesis testing throughout — chi-squared tests, t-tests, ANOVA — plus seaborn/matplotlib visualisation. A Streamlit dashboard (`dashboard/`) shows exits over time, exit reasons, and performance bands. Every claim in the notebooks is tested rather than assumed, including checks for merge duplication, survey non-response bias, and cohort effects.

## Key findings

1. **High performers don't leave more often.** Voluntary attrition is 8.12% for high performers vs 8.68% for everyone else (p = 0.42). The premise behind the brief doesn't hold.
2. **When they do leave, it's pull, not push.** High-performer voluntary exits are driven by external opportunity 62.5% of the time vs 21.0% for everyone else — a 3x difference (chi² = 200.4, p < 0.0001), the strongest finding in the data.
3. **HiPo pay compression.** High-potential employees sit at a mean compa-ratio of 0.879 vs 0.952 for everyone else — a 7.3 percentage-point gap.
4. **The priority cohort: HiPos in Corporate Operations and Risk & Compliance.** 12.1x the regrettable-exit rate of the rest of the workforce (n = 329). Their biggest engagement gaps are wellbeing (−0.37) and recognition (−0.34).
5. **Tenure matters.** Employees with 10+ years' tenure account for 43.8% of regrettable exits.
6. **No manager effect.** After shrinking small-team rates toward the org average, no manager stands out.

The analysis closes with prioritised retention hypotheses and a financial model for the recommended actions.

## Repo structure

```
├── notebooks/
│   ├── 01_week1_discovery.ipynb        # First pass: 7 relationships worth testing
│   ├── 02_exploration.ipynb            # Data exploration
│   ├── 03_attrition_analysis.ipynb     # Main diagnostic: hypothesis tests
│   └── 04_priority_cohort_analysis.ipynb  # Priority cohort deep-dive + evidence tables
├── data/                                # Datathon datasets (see table above)
├── dashboard/
│   └── attrition_dashboard.py          # Streamlit dashboard
├── outputs/tables/                      # Evidence tables from the analysis
└── docs/
    ├── double-diamond-phases.docx       # Design approach
    └── NovaCorp_Annual_Report_FY2025.pdf
```

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/
streamlit run dashboard/attrition_dashboard.py
```

Notebooks are written to run from the `notebooks/` folder; data paths are relative (`../data/`).
