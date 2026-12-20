
# Telco churn: Predict with Machine Learning

Individual project in the Lexicon machine learning course.

## The question

A phone and internet company wants to find the customers who are about to leave (`Churn` = `Yes`), so it can make them an offer before they do. Classification.

## The dataset

The dataset is `telco_churn.csv`, 7 043 customers and 21 columns. About 26.5 % of the customers churn, so a model that always says "No" is right 73.5 % of the time.

The data is IBM's sample data set *Telco customer churn*, provided with IBM Cognos Analytics: [IBM Community post](https://community.ibm.com/community/user/blogs/steven-macko/2019/07/11/telco-customer-churn-1113) and [IBM Docs page](https://www.ibm.com/docs/en/cognos-analytics/12.2.x?topic=samples-telco-customer-churn) (several versions of that page exist; we refer to the latest, 12.2.x). According to IBM, it describes a fictional telco company with customers in California in one quarter, so the customers are not real. Our file came from the course, and we could not download the original from IBM. It is one CSV file, while IBM describes five Excel files with many more columns, and some of its values differ from IBM's description. See section 2.1 of the notebook for details.

## Result

The recommended model is a logistic regression. On the test data it reaches an accuracy of 0.803 (a model that always answers "No" reaches 0.735) and finds 0.559 of the customers who churn. Churn is highest for customers with fiber optic, a month-to-month contract and a short tenure. The main limits: the data is a sample set about a fictional company, the period of the churn label is unclear, and the model shows who is likely to leave, not who can be kept. See sections 7 to 9 of the notebook; section 10 is an optional k-means grouping of the customers.

## Project organization

```text
(repo root)/
└── ML-Project/
    ├── data/
    │   └── telco_churn.csv
    ├── telcodata.ipynb
    └── README.md
```

The files `.gitignore` and `requirements.txt` are in the repo root and shared with the other labs and projects.

## How to run

Open `telcodata.ipynb` in Jupyter, started from this folder (the notebook reads `data/telco_churn.csv` with a relative path), and choose Run All. The notebook was run with Python 3.14 and uses numpy, pandas, matplotlib, scikit-learn and Jupyter; they are listed in the `requirements.txt` in the repo root. All random choices use `random_state=42`, so the results should repeat, but the neural network numbers can differ slightly with other library versions (section 6.3 shows how much a neural network varies with its seed).
