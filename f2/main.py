import pandas as pd

raw_file = r"C:\Users\ruchi\a\f2\raw.xlsx"
df_raw = pd.read_excel(raw_file, sheet_name= None)
ex_file = pd.ExcelFile(raw_file) #only reads sheets and does not load the data

print(type(df_raw)) #seeing type of data

print(ex_file.sheet_names) #seeing sheet names

df = df_raw["System Level Performance"] #getting sheet information with help of dictionary
print(df)

raw = pd.read_excel(raw_file, sheet_name= "System Level Performance", header= None)
print(raw.shape)
d = pd.read_excel(raw_file, sheet_name= "System Level Performance", header= 14)
print(d.shape)

print(raw.tail(3)) #last 3 rows

print(raw.shape[0]) #rows

print(len(d.columns)) #columns

print(d.columns)
print(d.columns.to_list())





