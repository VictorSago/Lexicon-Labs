
# Machine Learning, Lab 3

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.neural_network import MLPClassifier, MLPRegressor
from sklearn.compose import TransformedTargetRegressor
from sklearn.pipeline import make_pipeline
from sklearn.metrics import confusion_matrix, recall_score


DATA = Path(__file__).parent
digits = load_digits()
churn_raw = pd.read_csv(DATA / "churn.csv")
churn = churn_raw.copy()


# Exercise 1
print("--- Exercise 1 ---")
print(digits.data.shape)
print(digits.target[:10])
plt.imshow(digits.images[0], cmap="Greys")
plt.show()


# Exercise 2
print("--- Exercise 2 ---")
Xd_train, Xd_test, yd_train, yd_test = train_test_split(
    digits.data, digits.target, 
    test_size=0.2, random_state=42, 
    stratify=digits.target
    )
log_reg = LogisticRegression(max_iter=5000)
log_reg.fit(Xd_train, yd_train)
print(log_reg.score(Xd_test, yd_test))


# Exercise 3
print("--- Exercise 3 ---")
Xd_train_scaled = Xd_train / 16
Xd_test_scaled = Xd_test / 16
mlp = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000, random_state=42)
mlp.fit(Xd_train_scaled, yd_train)
print(mlp.score(Xd_test_scaled, yd_test))


# Exercise 4
print("--- Exercise 4 ---")
yd_pred = mlp.predict(Xd_test_scaled)
print(confusion_matrix(yd_test, yd_pred))
# Row = the real digit, column = the network's guess.
# The network sometimes confuses 8 with 1, or 1 with 8. And, occasionally, it
# may think that a 0 is a 4, or that a 6 is an 8.


# Exercise 5
print("--- Exercise 5 ---")
for sizes in [(5,), (20,), (100,), (100, 50)]:
    mlp_sized = MLPClassifier(
        hidden_layer_sizes=sizes, 
        max_iter=1000, random_state=42
        )
    mlp_sized.fit(Xd_train_scaled, yd_train)
    print(f"{sizes}: {mlp_sized.score(Xd_test_scaled, yd_test):.3f}")
# Does bigger always mean better?
# No - networks with hidden layers of sizes 20, 100, 100 + 50 all have the
# same accuracy of 0.981, while the previous network with a hidden layer of
# 50 nodes has a slightly higher accuracy of 0.983


# Exercise 6
print("--- Exercise 6 ---")
_, ax = plt.subplots()
ax.plot(mlp.loss_curve_)
ax.set_xlabel("epoch")
ax.set_ylabel("loss")
ax.grid(visible=True, alpha=0.3)
plt.show()
print(mlp.n_iter_)
# The loss drops fast at first, then flattens out. It train for 353 iterations.


# Exercise 7
print("--- Exercise 7 ---")
first_wrong = (yd_pred != yd_test).argmax()
_, ax = plt.subplots()
ax.imshow(Xd_test[first_wrong].reshape(8, 8), cmap="Greys")
plt.show()
print(f"Real: {yd_test[first_wrong]}, guess: {yd_pred[first_wrong]}")
# The first wrong is a somewhat blurred 6 that the network thought is an 8.
# A human would probably recognize it as a 6.


# Exercise 8
print("--- Exercise 8 ---")
Xc = churn.drop(columns=["customer_id", "churned"])
yc = churn["churned"]
Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, yc, 
    test_size=0.2, random_state=42, stratify=yc
    )

mlp_raw = MLPClassifier(
    hidden_layer_sizes=(20,), max_iter=1000, random_state=42
    )
mlp_raw.fit(Xc_train, yc_train)

mlp_pipe = make_pipeline(
    StandardScaler(), 
    MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
    )
mlp_pipe.fit(Xc_train, yc_train)

for name, model in [("no scaling", mlp_raw), ("scaled", mlp_pipe)]:
    pred = model.predict(Xc_test)
    print(f"{name}: accuracy {model.score(Xc_test, yc_test):.2f}, "
          f"recall {recall_score(yc_test, pred):.2f}")
# The accuracy in the two models is practically the same, 
# but recall is twice as high in the scaled model.


# Exercise 9
print("--- Exercise 9 ---")
# Advice: use the logistic regression (or at least start with it).
# Reason 1: the dataset is a small table (1000 rows); the neural network 
# gains nothing here, and it needs scaling and tuning to even match 
# the simpler model.
# Reason 2: logistic regression is fast, gives probabilities, and its
# coefficients are easy to explain to the webshop; a neural network 
# is a black box.


# Exercise 10
print("--- Exercise 10 ---")
apartments_raw = pd.read_csv(DATA / "apartments.csv")
apartments = apartments_raw.copy()

Xa = pd.get_dummies(apartments.drop(columns=["price_kr"]), dtype=int)
ya = apartments["price_kr"]
Xa_train, Xa_test, ya_train, ya_test = train_test_split(
    Xa, ya, 
    test_size=0.2, random_state=42
    )

lin_reg = LinearRegression()
lin_reg.fit(Xa_train, ya_train)
print(f"LinearRegression: {lin_reg.score(Xa_test, ya_test):.3f}")

# With X scaled
mlp_reg = make_pipeline(
    StandardScaler(), 
    MLPRegressor(hidden_layer_sizes=(50, 50), max_iter=5000, random_state=42)
    )
mlp_reg.fit(Xa_train, ya_train)
print(f"MLP, X scaled: {mlp_reg.score(Xa_test, ya_test):.3f}")

# With both X and y scaled
mlp_reg_y = TransformedTargetRegressor(
    regressor=make_pipeline(
        StandardScaler(), 
        MLPRegressor(
            hidden_layer_sizes=(50, 50), max_iter=5000, random_state=42
            )
        ), 
    transformer=StandardScaler()
    )
mlp_reg_y.fit(Xa_train, ya_train)
print(f"MLP, X and y scaled: {mlp_reg_y.score(Xa_test, ya_test):.3f}")
# Of the three models the simplest one - LinearRegression - achieves highest 
# accuracy on this small dataset (0.932 against 0.910 for the MLP where both 
# X and y are scaled). But it also reports that, after 5000 iterations the 
# optimization hasn't yet converged.
