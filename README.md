# AI-Assisted Patient Follow-Up System
## Overview
This project aims to help healthcare provider to automate patient follow-up processes using data analysis and AI techniques.

## Objectives
Track patient follow-up schedules
Identify patients requiring follow-up
Generate reminder recommendations
Predict missed appointments
## Dataset
The project currently uses three CSV files:
appointments.csv 
clinics.csv
followup_notes.csv

## Tech Stack
Python
Pandas
NumPy
Scikit-learn
Git & GitHub


## Project Structure

``` text

│   README.md
│   
├───data
│   ├───processed
│   │       accepted_rows.json
│   │       appointments_clean.csv
│   │       clean_appointments.csv
│   │       clean_appointments.parquet
│   │       clean_appointments_pass1.csv
│   │       clean_appointments_pass1.parquet
│   │       clean_appointments_pass2.csv
│   │       clean_appointments_pass2.parquet
│   │       clinics_enriched.csv
│   │       load_data.sql
│   │       rejected_rows.json
│   │       
│   └───raw
│           appointments.csv
│           clinics.csv
│           followup_notes.csv
│           
└───src
        Task1.1.py
        Task1.2.py
        Task1.3.py
        Task1.4.py
        Task1.5.py
        Task1.6.py
        
```
## Highlights
 - using Path from pathlib to overcome file path issue when running the project on defferent machines.
 - saving a parquet file to preserve datatypes of the dataframe because csv coverts everything to string.
 - In Task 3.2, odds ratio for scaled coeff. and unscaled coeff. differ because scaled coeff. corresponds to 1 unit change in scaled features while unscaled coeff. corresponds to unit change in original features.
 - In Task 3.2 , odds ratio for reminder_sent (unscaled) is 0.31, which means that for This Model if we keep other features constant and change reminder_sent form 0 to 1, odds for no_show will become 0.31 times (odds will decrease by 69%).
 - In Task 3.3 without max_depth , Training accuracy is 100% and Test accuracy is 67.17% that clearly indicates over fitting. For max_dept = 3 , Training accuracy is 82.19% and Test accuracy is 77.77% which is slightly above base line accuracy of 75.25%



