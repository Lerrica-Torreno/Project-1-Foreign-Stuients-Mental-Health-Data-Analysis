"""This mini project will focus on analyzing how the length 
of stay of students impacts the average health 
diagnostic scores of international students present in the study"""

import pandas as pd 

# 273 records in dataset 
df = pd.read_csv("datacamp-mental.csv") 

# the following columns are retained to achieve the end-goal 
retain = ["stay", "stay_cate", "todep", "tosc", "toas"]
df = df[retain]

# drop the missing rows
df = df.dropna(how="all")

# checking
print(df.head())
print(df.info())

# saves the cleaned dataset 
df.to_csv("cleaned_dataset.csv", index=False)