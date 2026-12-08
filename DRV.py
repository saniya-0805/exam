import pandas as pd

data = {
    'Patient_ID': [101, 102, 103, 104],
    'Age': [25, 35, 45, 55],
    'Heart_Rate': [72, 85, 90, 78],
    'Blood_Pressure': [120, 130, 140, 125]
}

df = pd.DataFrame(data)

print(df)