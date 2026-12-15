import pandas as pd

raw = r"C:\Users\ruchi\a\raw.xlsx"

df_raw = pd.read_excel(raw, sheet_name= "System Level Performance", header= None)
print("print 20 rows", df_raw.head(20))

print("check the size", df_raw.shape)

df = pd.read_excel(raw, sheet_name="System Level Performance", header = 14)
print(df.columns)


df = df.drop(columns="Unnamed: 0")
print(df.shape)

print("Before:", df.shape)
df = df.dropna(how="all")
print("After:", df.shape)

months = df_raw.iloc[13, 1:]
print(months.tolist())

months = months.ffill()
print(months.tolist())

names = df_raw.iloc[14, 1:]
print(names.tolist())

new_cols = []
for m, n in zip(months, names):
    if pd.isna(m):
        new_cols.append(n)
    else:
        new_cols.append(m + "_" + n)

print(new_cols)
print(len(new_cols))

df.columns = new_cols
print(df.head(3))

# Step 13: Drop the Performance columns
perf_cols = df.filter(like="Performance").columns
print(len(perf_cols))
df = df.drop(columns=perf_cols)
print(df.shape)

# Step 14: Pull out the England totals
england = df[df["Code"] == "Total"]
print(england.shape)

# Step 15: Keep only the ICB rows
icbs = df[df["Code"] != "Total"]
print(icbs.shape)

# Step 16: Wide to long
long = icbs.melt(
    id_vars=["Code", "System", "Standard", "Cancer Type"],
    var_name="month_measure",
    value_name="value"
)
print(long.shape)
print(long.head(3))

# Step 17: Split the month from the measure
long[["month", "measure"]] = long["month_measure"].str.split("_", expand=True)
print(long.head(3))


# Step 18: Drop the glued column
long = long.drop(columns="month_measure")
print(long.shape)

# Step 19: Look at the problem
one = long[
    (long["Code"] == "QR1")
    & (long["Standard"] == "FDS")
    & (long["Cancer Type"] == "ALL CANCERS")
    & (long["month"] == "Apr-2026")
]
print(one)

# Step 20: Put Total and Within side by side
tidy = long.pivot(
    index=["Code", "System", "Standard", "Cancer Type", "month"],
    columns="measure",
    values="value"
).reset_index()
print(tidy.shape)
print(tidy.head(3))

# Step 21: Remove the leftover label
tidy.columns.name = None
print(tidy.head(3))

# Step 22: Make the month a real date
tidy["month"] = pd.to_datetime(tidy["month"], format="%b-%Y")
print(tidy["month"].unique())

# Step 23: Database-friendly column names
tidy.columns = tidy.columns.str.lower().str.replace(" ", "_")
print(tidy.columns.tolist())

# Step 24: Final checks
print(tidy.dtypes)
print(tidy.isna().sum())
print(tidy.duplicated(subset=["code", "standard", "cancer_type", "month"]).sum())

# Step 25: Sort it nicely
tidy = tidy.sort_values(["code", "standard", "cancer_type", "month"])
print(tidy.head())

# Step 26: Choose where to save it
clean_file = r"C:\Users\ruchi\a\cwt_clean.xlsx"

# Step 27: Write it to Excel
tidy.to_excel(clean_file, sheet_name="ICB Data", index=False)

# Step 28: Read it back to check
check = pd.read_excel(clean_file, sheet_name="ICB Data")
print(check.shape)
print(check.head())

# Step 30 (bonus): Save ICB data and England totals as two sheets
with pd.ExcelWriter(clean_file) as writer:
    tidy.to_excel(writer, sheet_name="ICB Data", index=False)
    england.to_excel(writer, sheet_name="England Totals", index=False)