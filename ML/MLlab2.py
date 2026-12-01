# Machine Learning, Lab 2

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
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
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(len(X_train), len(X_test))


# Exercise 3
print("--- Exercise 3 ---")
linreg = LinearRegression()
linreg.fit(X_train, y_train)
print(linreg.score(X_test, y_test))


# Exercise 4
print("--- Exercise 4 ---")
print(pd.Series(linreg.coef_, index=X.columns))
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
print(f"New apartment price: {linreg.predict(new_apartment)[0]:,.0f}")
