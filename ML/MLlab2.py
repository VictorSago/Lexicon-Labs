# Machine Learning, Lab 2

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.cluster import KMeans
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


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
    "monthly_fee_kr": [3500],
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


# Exercise 8
print("--- Exercise 8 ---")
first_five = Xc_test.head(5)
probabilities = log_reg.predict_proba(first_five)
predictions = log_reg.predict(first_five)
for proba, pred in zip(probabilities, predictions):
    print(proba.round(3), pred)
# Each row: [probability of staying (0), probability of leaving (1)].
# The prediction is 1 when the second number is above 0.5.


# Exercise 9
print("--- Exercise 9 ---")
tree = DecisionTreeClassifier(max_depth=3, random_state=42)
tree.fit(Xc_train, yc_train)
print(tree.score(Xc_test, yc_test))


# Exercise 10
print("--- Exercise 10 ---")
print(export_text(tree, feature_names=list(Xc.columns)))
# The first question is `days_since_last_order <= 185.50` - the first line 
# of the printout. Yes, it makes sense.


# Exercise 11
print("--- Exercise 11 ---")
cluster_features = churn[["orders_last_year", "avg_order_value"]]
scaled_features = StandardScaler().fit_transform(cluster_features)
kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
churn["group"] = kmeans.fit_predict(scaled_features)
print(churn["group"].value_counts())
print(churn
      .groupby("group")[["orders_last_year", "avg_order_value", "churned"]]
      .mean())
# group 0 are customers with 5.6 orders last year on average, with an average 
# order value of 456, and churn probability of 21 % - well above 16.6 % for 
# the whole set (Exercise 6).
# group 1 are customers with 11 orders on average, with 460 order value on 
# average, and churn probability of 9.6 % - below the 16.6 % for the whole set.
# group 2 have 7.8 orders on average, but the average order value is 960 - more
# than twice that of the other two groups. The churn probablity for this group
# is 14.8 % - only slightly less than the 16.6 % average.


# Exercise 12
print("--- Exercise 12 ---")
for k in [1, 5, 15]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(Xc_train, yc_train)
    print(f"k={k}: {knn.score(Xc_test, yc_test):.3f}")
# The best k for this dataset appears to be between 5 and 10, since these two
# values give the same accuracy. But to reduce the number of calculations
# I'd choose k=5 for in this situation.


# Exercise 12 - Alt
print("--- Exercise 12 Alt ---")
scaler = StandardScaler()
Xc_train_scaled = scaler.fit_transform(Xc_train)
Xc_test_scaled = scaler.transform(Xc_test)
for k in [1, 5, 15]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(Xc_train_scaled, yc_train)
    print(f"k={k}: {knn.score(Xc_test_scaled, yc_test):.3f}")
# The accuracy with scaled data is noticeably higher, but the answer remains
# the same - of the tested options k=5 gives the best result.
