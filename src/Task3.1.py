import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split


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

print("Training rows : ",X_train.shape[0])
print("Test rows : ",X_test.shape[0])
print("No of no_shows in test",y_test.sum())
print("Baseline Accuracy :" ,round((y_test.shape[0]-y_test.sum())/y_test.shape[0],4))
