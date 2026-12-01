# Machine Learning, Lab 2

from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split


DATA = Path(__file__).parent        # the folder this .py file is in
apartments_raw = pd.read_csv(DATA / "apartments.csv")
churn_raw = pd.read_csv(DATA / "churn.csv")


# Exercise 1
print("--- Exercise 1 ---")
apartments = apartments_raw.copy()
y = apartments["price_kr"]
X = pd.get_dummies(apartments.drop(columns=["price_kr"]), dtype=int)
print(X.columns)
