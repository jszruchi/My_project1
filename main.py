import pandas as pd

raw = r"C:\Users\ruchi\a\raw.xlsx"

df_raw = pd.read_excel(raw, sheet_name= "System Level Performance")
print("print 20 rows", df_raw.head(20))

print("check the size", df_raw.shape)

df = pd.read_excel(raw, sheet_name="System Level Performance", header = 14)
print(df.columns)
print(df.columns[:10])

df = df.drop(columns="Unnamed: 0")
print(df.shape)

print("Before:", df.shape)
df = df.dropna(how="all")
print("After:", df.shape)