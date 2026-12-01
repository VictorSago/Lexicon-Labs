
# Machine Learning, Lab 1

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sklearn
from sklearn.linear_model import LinearRegression


DATA = Path(__file__).parent        # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")


# Exercise 1
print("--- Exercise 1 ---")
print("scikit-learn:", sklearn.__version__)
print("pandas:", pd.__version__)


# Exercise 2
print("--- Exercise 2 ---")
print(df.head(5))
print("The shape of this data:", df.shape)


# Exercise 3
print("--- Exercise 3 ---")
with pd.option_context("display.float_format", "{:,.2f}".format):
    print("Cheapest:", df["price_kr"].describe()["min"])
    print("Average price:", df["price_kr"].describe()["mean"])
    print("Most expensive:", df["price_kr"].describe()["max"])


# Exercise 4
print("--- Exercise 4 ---")
avg_by_district = df.groupby("district")["price_kr"].mean().sort_values(ascending=False)
with pd.option_context("display.float_format", "{:,.2f}".format):
    # first row = most expensive, last row = cheapest
    print(avg_by_district)


# Exercise 5
# Label (y): price_kr, the value we want to predict.
# Features (X): area_m2, distance_center_km, year_built, 
# maybe district and/or rooms, maybe even the presence or absence of 
# a balcony -- all the things that can plausibly affect the price
# This is regression: price_kr is a continuous number, not a category.

# Exercise 6
# a) Supervised, regression (the label is a number)
# b) Supervised, classification
# c) Unsupervised, (clustering)
# d) Supervised, regression (minutes is a number)
# e) Supervised, classification
# f) Unsupervised (anomaly detection)


# Exercise 7
_, ax = plt.subplots()

ax.scatter(x=df["area_m2"], y=df["price_kr"], alpha=0.4)

ax.grid(visible=True, alpha=0.3)
ax.set_title("Apartment price vs. area")
ax.set_xlabel("Area (m²)")
ax.set_ylabel("Price (million kr)")

plt.show()
# Points go up to the right, clustering about the central diagonal, 
# but with a lot of spread


# Exercise 8
print("--- Exercise 8 ---")
X = df[["area_m2"]]
y = df["price_kr"]
model = LinearRegression()
model.fit(X, y)
# Each extra m^2 adds about coef_ kr to the predicted price.
print("LR Model coefficient:", model.coef_)
print("LR Model intercept:", model.intercept_)


# Exercise 9
print("--- Exercise 9 ---")
new_apartment = pd.DataFrame({"area_m2": [70]})
print(f"New price: {model.predict(new_apartment)[0]:,.0f} kr")


# Exercise 10
print("--- Exercise 10 ---")
new_apartments = pd.DataFrame({"area_m2": [30, 70, 120]})
predictions = model.predict(new_apartments)
with np.printoptions(formatter={"float_kind": "{:,.0f}".format}):
    print(predictions)
print(f"Difference for 40: {predictions[1] - predictions[0]:,.0f}", 
      f" 40 * coef_:{40 * model.coef_[0]:,.0f}")
print(f"Difference for 40: {predictions[2] - predictions[1]:,.0f}", 
      f" 50 * coef_:{50 * model.coef_[0]:,.0f}")


# Exercise 11
print("--- Exercise 11 ---")
X_two = df[["area_m2", "distance_center_km"]]
model_two = LinearRegression()
model_two.fit(X_two, y)
new_apartments_two = pd.DataFrame({"area_m2": [70, 70], "distance_center_km": [1, 8]})
predictions_two = model_two.predict(new_apartments_two)
with np.printoptions(formatter={"float_kind": "{:,.0f}".format}):
    print(predictions_two)
# How much cheaper 8 km out
print(f"Difference: {predictions_two[0] - predictions_two[1]:,.0f}")
