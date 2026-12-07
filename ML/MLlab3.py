
# Machine Learning, Lab 3

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix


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
    mlp_sized = MLPClassifier(hidden_layer_sizes=sizes, 
                              max_iter=1000, random_state=42)
    mlp_sized.fit(Xd_train_scaled, yd_train)
    print(f"{sizes}: {mlp_sized.score(Xd_test_scaled, yd_test):.3f}")
# Does bigger always mean better?
# No - networks with hidden layers of sizes 20, 100, 100 + 50 all have the
# same accuracy of 0.981, while the previous network with a hidden layer of
# 50 nodes has a slightly higher accuracy of 0.983


# Exercise 6
print("--- Exercise 6 ---")
fig, ax = plt.subplots()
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
fig, ax = plt.subplots()
ax.imshow(Xd_test[first_wrong].reshape(8, 8), cmap="Greys")
plt.show()
print(f"Real: {yd_test[first_wrong]}, guess: {yd_pred[first_wrong]}")
# The first wrong is a somewhat blurred 6 that the network thought is an 8.
# A human would probably recognize it as a 6.
