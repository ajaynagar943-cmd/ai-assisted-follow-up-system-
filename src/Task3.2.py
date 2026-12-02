import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)


file_path1 = (Path(__file__).resolve().parent.parent
/"data"
/"processed"
/"appointments_clean.csv"
)

appointments = pd.read_csv(file_path1)

X = appointments[["age","distance_km","fee_inr","lead_days","prior_no_shows","reminder_sent","booking_channel","visit_type"]]

X["reminder_sent"] = X["reminder_sent"].map({"Yes": 1,"No": 0})

X = pd.get_dummies(X, columns=["booking_channel","visit_type"],dtype = int)

y = appointments["no_show"]

X_train,X_test,y_train,y_test = train_test_split(X, y, test_size = 0.2, random_state = 42 )


scaler = StandardScaler()

X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = LogisticRegression(max_iter = 1000)

model.fit(X_train_s,y_train)

y_pred = model.predict(X_test_s)


# Probabilities for class 1
y_prob = model.predict_proba(X_test_s)[:, 1]

# Metrics
print("=="*20)
print("Accuracy:", round(accuracy_score(y_test, y_pred),3))
print("Precision:", round(precision_score(y_test, y_pred),2))
print("Recall:", round(recall_score(y_test, y_pred),2))
print("F1 Score:", round(f1_score(y_test, y_pred),2))
print("ROC-AUC:", round(roc_auc_score(y_test, y_prob),3))

print("=="*20)
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("=="*20)
coefficients = pd.Series(
    model.coef_[0],
    index=X_train.columns
)
print("coefficients : ")
print(coefficients.to_string())

print("\nodds ratio for scaled coeffficient of reminder_sent : ")
print(np.exp(coefficients["reminder_sent"]))

scale = pd.Series(scaler.scale_,index = X_train.columns)
print("\nodds ratio for unscaled coefficient of reminder_sent ")
print(np.exp(coefficients["reminder_sent"]/scale["reminder_sent"]))
