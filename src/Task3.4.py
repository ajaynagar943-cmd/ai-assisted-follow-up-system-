import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
accuracy_score,
recall_score,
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

#Random Forest Classifier
rf = RandomForestClassifier(n_estimators = 100, random_state = 42)

rf.fit(X_train,y_train)

y_pred = rf.predict(X_test)
y_train_pred = rf.predict(X_train)
y_prob = rf.predict_proba(X_test)[:,1]

rf_train_accuracy = round(accuracy_score(y_train,y_train_pred),2)

rf_metrics = {
    "accuracy" :round(accuracy_score(y_test,y_pred),2) ,
    "recall" : round(recall_score(y_test,y_pred),2),
    "ROC_AUC" : round(roc_auc_score(y_test,y_prob),2)
}

print("\nTraining accuracy for rf : ", rf_train_accuracy)
print("\nPerformace matrics for rf : \n", rf_metrics)

feature_importances = pd.Series(rf.feature_importances_, index = X_train.columns).sort_values(ascending = False).head(3)
print("\nTop 3 important features :")
print(feature_importances.to_string())

#Logistic Regression
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

lr = LogisticRegression(max_iter = 1000)

lr.fit(X_train_s,y_train)
y_pred_lr = lr.predict(X_test_s)
y_prob_lr = lr.predict_proba(X_test_s)[:, 1]

lr_metrics = {
    "accuracy" :round(accuracy_score(y_test,y_pred_lr),2) ,
    "recall" : round(recall_score(y_test,y_pred_lr),2),
    "ROC_AUC" : round(roc_auc_score(y_test,y_prob_lr),2)
}

#Desicion Tree Classifier

dt = DecisionTreeClassifier(max_depth = 3, random_state = 42)

dt.fit(X_train,y_train)
y_pred_dt = dt.predict(X_test)
y_prob_dt = dt.predict_proba(X_test)[:, 1]

dt_metrics = {
    "accuracy" :round(accuracy_score(y_test,y_pred_dt),2) ,
    "recall" : round(recall_score(y_test,y_pred_dt),2),
    "ROC_AUC" : round(roc_auc_score(y_test,y_prob_dt),2)
}

combined_metrics = {
    "logistic regression" : lr_metrics,
    "tree" : dt_metrics,
    "random forest" : rf_metrics
}


model_performances = pd.DataFrame(combined_metrics)
print("\n",model_performances.to_string())