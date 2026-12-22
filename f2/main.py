import pandas as pd

#Activity 1

raw_file = r"C:\Users\ruchi\a\f2\raw.xlsx"
raw_view_csv = r"C:\Users\ruchi\a\f2\raw_view.csv"


raw = pd.read_excel(raw_file, header=None)
print(raw.shape)
d = pd.read_excel(raw_file, header=14)
print(d.shape)


#Activity 2

print(raw.tail(3))
print(len(raw))
print(len(d.columns))
print(d.columns)
print(d.columns.to_list())
raw.to_csv(raw_view_csv, index= True)


#Activity 3

print(raw.iloc[0,1])
print(raw.iloc[4,1])
print(raw.iloc[15,1:5].to_list())
print(raw.iloc[15:18,1:3])
print(raw.iloc[:,0].all())
print(raw.iloc[:,1].all())


#Activity 4

print(d.columns[:3].to_list())
d.drop(columns='Unnamed: 0')
print(d.shape)
d1 = d.drop(columns='Unnamed: 0')
print(d1.columns.to_list())
small = d1.drop(columns= ['System','Cancer Type'])
print(small.shape)
test_all = d1.dropna(how="all")
print(test_all.shape)
test_any = raw.dropna(how="any")
print(test_any.shape)
d2 = d1.dropna(how="all")
print(d2.shape)


#Activity 5

print(d1.isna().sum()) #counts missing values in each column
print(d2.isna().sum())
months = raw.iloc[13,1:]
print(months.to_list())
print(months.isna().sum())
monthsf = months.ffill()
print(monthsf.to_list())
print(monthsf.isna().sum())
monthsb = months.bfill()
print(monthsb.head().to_list())


#Activity 6

names_t = ['Code', 'Total', 'Within']
print(names_t)
print(len(names_t))

basket = []
basket.append("Apr")
print(basket)

for i in names_t:
    print(i)

upper = []
for i in names_t:
    upper.append(i.upper())
print(upper)
    

months_t = [None, "Apr", "Apr"]

for i, j in zip(months_t, names_t):
    print(f"{i} {j}")

joined = []

for i, j in zip(months_t, names_t):
    if pd.isna(i) == True:
        joined.append(j)
    else:
        joined.append(i+"_"+j)
print(joined)

new_cols = []
names = raw.iloc[14,1:]
for i, j in zip(monthsf, names):
    if pd.isna(i) == True:
        new_cols.append(j)
    else:
        new_cols.append(i+"_"+j)

print(new_cols)

print(len(d2.columns)== len(new_cols))

d3 = d2.copy()
d3.columns = new_cols
print(d3.head(3))
print(d2.columns)