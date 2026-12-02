# Machine Learning, Lab 2

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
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


# Exercise 2
print("--- Exercise 2 ---")
Xa_train, Xa_test, ya_train, ya_test = train_test_split(
    X, y, test_size=0.2, random_state=42
    )
print(len(Xa_train), len(Xa_test))


# Exercise 3
print("--- Exercise 3 ---")
lin_reg = LinearRegression()
lin_reg.fit(Xa_train, ya_train)
print(lin_reg.score(Xa_test, ya_test))


# Exercise 4
print("--- Exercise 4 ---")
print(pd.Series(lin_reg.coef_, index=X.columns))
# Balcony: the coefficient of balcony (kr added, all else equal).
# Distance: the coefficient of distance_center_km (negative = cheaper per km).


# Exercise 5
print("--- Exercise 5 ---")
new_apartment = pd.DataFrame({
    "area_m2": [65],
    "rooms": [3],
    "floor": [2],
    "year_built": [1995],
    "district": ["Luthagen"],
    "distance_center_km": [1.8],
    "balcony": [1],
    "fee_kr": [3500],
})
new_apartment = pd.get_dummies(new_apartment, dtype=int).reindex(columns=X.columns, fill_value=0)
print(f"New apartment price: {lin_reg.predict(new_apartment)[0]:,.0f}")


# Exercise 6
print("--- Exercise 6 ---")
churn = churn_raw.copy()
print(churn["churned"].value_counts())
# Stayed: 834, Left: 166


# Exercise 7
print("--- Exercise 7 ---")
Xc = churn.drop(columns=["customer_id", "churned"])
yc = churn["churned"]
Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, yc, test_size=0.2, random_state=42, stratify=yc
    )
log_reg = LogisticRegression(max_iter=1000)
log_reg.fit(Xc_train, yc_train)
print(log_reg.score(Xc_test, yc_test))
