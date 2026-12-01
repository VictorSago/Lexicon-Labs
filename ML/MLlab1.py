
# Machine Learning, Lab 1

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from sklearn.linear_model import LinearRegression


DATA = Path(__file__).parent        # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")


# Exercise 1
def exercise_1():
    print("--- Exercise 1 ---")
    print("scikit-learn:", sklearn.__version__)
    print("pandas:", pd.__version__)


# Exercise 2
def exercise_2():
    print("--- Exercise 2 ---")
    print(df.head(5))
    print("The shape of this data:", df.shape)


# Exercise 3
def exercise_3():
    print("--- Exercise 3 ---")
    # with pd.option_context("display.float_format", "{:,.2f}".format):
    #     print(df["price_kr"].describe())
    print("Cheapest:", df["price_kr"].describe()["min"])
    print("Average price:", df["price_kr"].describe()["mean"])
    print("Most expensive:", df["price_kr"].describe()["max"])


# Exercise 4
def exercise_4():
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
def exercise_7():
    print("--- Exercise 7 ---")
    _, ax = plt.subplots(figsize=(10, 5))

    ax.scatter(x=df["area_m2"], y=df["price_kr"], alpha=0.4)

    ax.grid(visible=True, alpha=0.3)
    ax.set_title("Apartment price vs. area")
    ax.set_xlabel("Area (m²)")
    ax.set_ylabel("Price (million kr)")

    plt.show()
    # Pattern: points go up to the right, so bigger apartments cost more,
    # but with a lot of spread.


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_7()
