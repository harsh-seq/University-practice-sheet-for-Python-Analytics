import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression



penguins = sns.load_dataset("penguins")
print(penguins.head())

        #         INPUTS (X)
        # ┌─────────────────────────┐
        # │ bill_length_mm          │
        # │ bill_depth_mm           │
        # │ flipper_length_mm       │
        # │ body_mass_g             │
        # └────────────┬────────────┘
        #              ↓
        #      Logistic Regression
        #              ↓
        #         OUTPUT (y)
        # ┌─────────────────────────┐
        # │ Adelie                  │
        # │ Gentoo                  │
        # │ Chinstrap               │
        # └─────────────────────────┘

       
       
       
 # Select required columns and remove rows with missing values

data = penguins[
    [
        "species",
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]
].dropna()

# X = features/input information
X = data[
    [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]
]

# y = target/output we want to predict
y = data["species"]

#                     PENGUINS
#                        │
#               remove missing rows
#                        ↓
#              ┌───────────────────┐
#              │       DATA        │
#              └─────────┬─────────┘
#                        │
#              ┌─────────┴─────────┐
#              ↓                   ↓
#           X = INPUT            y = OUTPUT
#              │                   │
#      ┌───────┴────────┐         │
#      │                │         │
# bill_length       bill_depth    │
# flipper_length    body_mass      │
#      │                          │
#      └──────────┬───────────────┘
#                 ↓
#        Logistic Regression
#                 ↓
#        species prediction
#                 │
#         ┌───────┴────────┐
#         ↓        ↓        ↓
#       Adelie  Gentoo  Chinstrap


from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

    #              PENGUIN DATASET
    #                    │
    #                    ↓
    #           train_test_split()
    #                    │
    #          ┌─────────┴─────────┐
    #          ↓                   ↓
    #       TRAIN                 TEST
    #        80%                   20%
    #          │                   │
    #   X_train + y_train       X_test + y_test
    #          │                   │
    #          ↓                   │
    #    MODEL LEARNS              │
    #          │                   │
    #          └──────────┐        │
    #                     ↓        │
    #               model.predict()
    #                     ↑        │
    #                     └────────┘
    #                        │
    #                  Prediction
    #                        │
    #                 Compare with
    #                    y_test
    #                        ↓
    #                 How good is it?

    # --------------------------------------------------
# 5. CREATE THE LOGISTIC REGRESSION MODEL
# --------------------------------------------------
#
# Logistic Regression is used here for CLASSIFICATION.
#
# penalty="l2" applies L2 regularization.
#
# Regularization discourages the model from becoming
# unnecessarily complex and helps reduce overfitting.
#
# max_iter=1000 gives the model enough iterations
# to find a solution.

model = LogisticRegression(
    penalty="l2",
    max_iter=1000
)


# --------------------------------------------------
# 6. TRAIN THE MODEL
# --------------------------------------------------
#
# fit() means:
#     "Learn the relationship between the features
#      and the known species from the training data."

model.fit(X_train, y_train)


# --------------------------------------------------
# 7. MAKE PREDICTIONS
# --------------------------------------------------
#
# We now give the model the TEST FEATURES,
# which it did not use during training.
#
# It predicts the species for each test penguin.

predictions = model.predict(X_test)

print("Predicted species:")
print(predictions)


# --------------------------------------------------
# 8. COMPARE WITH THE ACTUAL SPECIES
# --------------------------------------------------
#
# y_test contains the real species of those
# test penguins.
#
# predictions contains what the model predicted.
#
# Comparing these tells us how well the model works.

print("\nActual species:")
print(y_test.values)

print("\nPredicted species:")
print(predictions)

# Q8:
# X → Linear Regression → 22.48 MPG
#                     ↑
#               numerical output


# Q9:
# X → Logistic Regression → "Gentoo"
#                          ↑
#                     class output


### for checking the model accuracy 

from sklearn.metrics import accuracy_score
accuracy = accuracy_score(y_test,predictions)

print("Accuracy:",accuracy)