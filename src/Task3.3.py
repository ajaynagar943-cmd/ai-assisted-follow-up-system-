import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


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


tree1 = DecisionTreeClassifier(random_state = 42)
tree2 = DecisionTreeClassifier(max_depth = 3, random_state = 42)

tree1.fit(X_train,y_train)
tree2.fit(X_train,y_train)

train_pred1 = tree1.predict(X_train)
train_pred2 = tree2.predict(X_train)

train_accuracy1 = accuracy_score(y_train,train_pred1)
train_accuracy2 = accuracy_score(y_train,train_pred2)

test_pred1 = tree1.predict(X_test)
test_pred2 = tree2.predict(X_test)

test_accuracy1 = accuracy_score(y_test,test_pred1)
test_accuracy2 = accuracy_score(y_test,test_pred2)

print("Training Accuracy without max_depth :",train_accuracy1)
print(" Training Accuracy with max_depth = 3 :",train_accuracy2)

print("Test Accuracy without max_depth :",test_accuracy1)
print(" Test Accuracy with max_depth = 3 :",test_accuracy2)