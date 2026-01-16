import pandas as pd

# Load data
df = pd.read_csv("data/breast-cancer_stage1_unclean.data", header=None)
df.columns = ["class","age","menopause","tumor_size","inv_nodes",
              "node_caps","deg_malig","breast","breast_quad","irradiat"]

# Keep only important columns for Stage-1
df = df[["class","age","menopause","tumor_size","inv_nodes","node_caps","deg_malig","irradiat"]]

# Handle missing values
df.replace("?", pd.NA, inplace=True)
df.dropna(inplace=True)

# Encode categorical columns
df["class"] = df["class"].map({"no-recurrence-events":0, "recurrence-events":1})
df["age"] = df["age"].map({
    "20-29":0, "30-39":1, "40-49":2, "50-59":3, "60-69":4, "70-79":5, "80-89":6
})
df["menopause"] = df["menopause"].map({"premeno":0,"lt40":1,"ge40":2})
df["tumor_size"] = df["tumor_size"].map({
    "0-4":0,"5-9":1,"10-14":2,"15-19":3,"20-24":4,"25-29":5,"30-34":6,
    "35-39":7,"40-44":8,"45-49":9,"50-54":10
})
df["inv_nodes"] = df["inv_nodes"].map({
    "0-2":0,"3-5":1,"6-8":2,"9-11":3,"12-14":4,"15-17":5,"18-20":6,
    "21-23":7,"24-26":8,"27-29":9,"30-32":10
})
df["node_caps"] = df["node_caps"].map({"no":0,"yes":1})
df["irradiat"] = df["irradiat"].map({"no":0,"yes":1})

# Check cleaned data
print(df.head())

# Save cleaned CSV
df.to_csv("data/breast_cancer_stage1_clean.csv", index=False)
