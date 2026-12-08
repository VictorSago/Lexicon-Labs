
# Telco churn: Predict with Machine Learning

> **Provisional.** This file is a working document. Sections marked *(temporary)* are removed when they are no longer useful;
> the rest is rewritten at the end.

Individual project in the Lexicon machine learning course. Deadline: **Fri 18 Dec 2026**.

## The question

A phone and internet company wants to find the customers who are about to leave (`Churn` = `Yes`), so it can make them an offer before they do. Classification.

## The dataset

The dataset is `telco_churn.csv`, IBM sample data (Telco Customer Churn), 7 043 customers, 21 columns. About 26.5 % churn, so a model that always says "No" is right 73.5 % of the time.

## Project organization

```text
<repo-root>/
└── <telco-project>/
    ├── data/
    │   └── telco_churn.csv
    ├── telco_project.ipynb
    └── README.md
```

## Schedule *(temporary; removed when the project is done)*

| Day | Date | Work |
| --- | --- | --- |
| 1 | Mon 7 Dec | Setup. Req 1 (question, y, mistake costs). Source research. Req 2 (inspect, start cleaning). |
| 2 | Tue 8 Dec | Finish req 2. Start req 3 (charts). |
| 3 | Wed 9 Dec | Finish req 3. Req 4 (X/y, one-hot encoding, 80/20 split, defend every column). |
| 4 | Thu 10 Dec | Req 5 (baseline). Req 7 helpers: majority baseline, confusion matrix, recall, train vs test. |
| 5 | Fri 11 Dec | Req 6, part 1: decision tree and k-NN, one setting each, pipelines for scaling. |
| 6 | Mon 14 Dec | Req 6, part 2: MLP. One comparison table. Req 7 write-up. |
| 7 | Tue 15 Dec | Req 8 (what the model learned). Req 9 first draft. |
| 8 | Wed 16 Dec | Optional extras (k-means, 60/20/20) or buffer. |
| 9 | Thu 17 Dec | Polish. Reread every Markdown cell. Restart and Run All. Check the repo link. |
| 10 | Fri 18 Dec | Final run and hand-in (link to the GitHub repo). |

## Requirements checklist *(temporary)*

- [x] 1 Understand the task
- [ ] 2 Clean the data
- [ ] 3 Explore with charts (3 charts, each with a takeaway)
- [ ] 4 Prepare the data (X, y, one-hot, 80/20 split with `stratify=y`)
- [ ] 5 Baseline (logistic regression)
- [ ] 6 Compare more models (three or more, one table)
- [ ] 7 Evaluate (accuracy, confusion matrix, recall, majority baseline, train vs test)
- [ ] 8 Explain what the model learned
- [ ] 9 Conclusion and advice (at least two limitations)

## Cleaning decisions so far *(temporary; moves into the notebook)*

- Rows: 7 043 before and 7 043 after; nothing removed.
- `TotalCharges`: text --> number; 11 blanks (single space, all `tenure` 0) filled with 0.
- `No internet service` / `No phone service` in seven columns replaced by `No` (the information is still in `InternetService` and `PhoneService`).

## Open points *(temporary)*

- Source research: who collected the data, and who is in it?
- Req 4: `customerID` is not a feature. `TotalCharges` is almost `tenure` × `MonthlyCharges`; decide whether to keep it, and why. `Churn` --> 1/0.
- Day 4: decide on the optional 60/20/20 split before choosing settings in req 6.
- Day 9: check that the root `.gitignore` covers `.ipynb_checkpoints/`, that the libraries are in the root `requirements.txt`, and that the repo link opens in a private window.

## Working conventions *(temporary)*

- Notebook: one Markdown heading per requirement, a short "Done when" line under it.
- `RANDOM_STATE = 42` set in the first code cell.
- Raw data is loaded as `churn_raw` and copied at once; all work is on the copy `churn`.
- Double quotes for strings; `display()` for DataFrames; object-oriented Matplotlib with keyword arguments (`fig, ax = plt.subplots(...)`).
- One variable name per model and per split (`logreg`, `tree`, `knn`, `mlp`, `X_train`, ...).
- Commit after each step, with the prefix `ML Project:` (for example `ML Project: Req 2 - clean TotalCharges`).
- Run from the project folder so that `Path("data") / "telco_churn.csv"` works.

## How to run

Open `telco_project.ipynb` in Jupyter from this folder and choose Run All.  
*(Final version: add the libraries used and the main result.)*
