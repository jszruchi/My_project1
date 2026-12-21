import pandas as pd

raw_file = r"C:\Users\ruchi\a\f2\raw.xlsx"
raw_view_csv = r"C:\Users\ruchi\a\f2\raw_view.csv"


raw = pd.read_excel(raw_file, header=None)
print(raw.shape)
d = pd.read_excel(raw_file, header=14)
print(d.shape)


print(raw.tail(3))
print(len(raw))
print(len(d.columns))
print(d.columns)
print(d.columns.to_list())
raw.to_csv(raw_view_csv, index= True)


print(raw.iloc[0,1])
print(raw.iloc[4,1])
print(raw.iloc[15,1:5].to_list())
print(raw.iloc[15:18,1:3])
print(raw.iloc[:,0].all())
print(raw.iloc[:,1].all())


print(d.columns[:3].to_list())
d.drop(columns='Unnamed: 0')
print(d.shape)
