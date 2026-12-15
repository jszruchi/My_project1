# =============================================================================
# CWT practice: turning a "made for humans" Excel sheet into clean data
# =============================================================================
# The raw sheet is hard to store because it has:
#   - title and notes rows at the top, and an empty column A
#   - a two-row header (month on one row, Total/Within/Performance below it)
#   - months running ACROSS the sheet (wide), so every new month adds columns
#   - England totals mixed in with the ICB rows, plus blank separator rows
#   - a Performance column that is just Within / Total
#
# The goal is one tidy table: one row per ICB + standard + cancer type + month,
# with total and within side by side, saved as a clean Excel file.
# =============================================================================

import pandas as pd  # pandas is the library for working with tables

# Path to the messy raw file
raw = r"C:\Users\ruchi\a\raw.xlsx"


# -----------------------------------------------------------------------------
# PART 1: LOOK AT THE RAW SHEET
# -----------------------------------------------------------------------------

# Step 2: Read the sheet with NO header, so we see every row exactly as it is
# in Excel (title rows, month row, column-name row), with pandas row numbers
# on the left. We keep df_raw untouched because we need the month row later.
df_raw = pd.read_excel(raw, sheet_name="System Level Performance", header=None)
print("print 20 rows", df_raw.head(20))

# Step 3: Check the size as (rows, columns)
print("check the size", df_raw.shape)

# Step 4 (no code): from the output above we found that
#   row 13 holds the month names (Apr-2026, May-2026 ...)
#   row 14 holds the column names (Code, System, Standard ...)
# pandas counts from 0, so these are rows 14 and 15 in Excel.


# -----------------------------------------------------------------------------
# PART 2: LOAD THE WORKING TABLE AND REMOVE THE JUNK
# -----------------------------------------------------------------------------

# Step 5: Read the sheet again, this time using row 14 as the header.
# Everything above it (the title rows and the month row) is skipped.
df = pd.read_excel(raw, sheet_name="System Level Performance", header=14)
print(df.columns)

# Step 6: Column A is empty in Excel; pandas calls it "Unnamed: 0". Drop it.
df = df.drop(columns="Unnamed: 0")
print(df.shape)

# Step 7: Drop the blank separator rows. how="all" only drops a row when EVERY
# cell is empty, so real rows with a single gap are kept.
print("Before:", df.shape)
df = df.dropna(how="all")
print("After:", df.shape)


# -----------------------------------------------------------------------------
# PART 3: FIX THE COLUMN NAMES (Total, Total.1, Total.2 ... -> Apr-2026_Total)
# -----------------------------------------------------------------------------
# pandas added .1, .2 to the repeated names because column names must be
# unique. We rebuild them by joining the month row to the name row.

# Step 8: Take the month row (row 13) from df_raw. "1:" skips column A so the
# list lines up with df, which no longer has column A.
months = df_raw.iloc[13, 1:]
print(months.tolist())

# Step 9: Each month is only written above the first of its three columns.
# ffill (forward fill) copies it into the empty cells after it.
# The first four stay empty, which is right: Code, System, Standard and
# Cancer Type have no month.
months = months.ffill()
print(months.tolist())

# Step 10: Take the column-name row (row 14), also skipping column A
names = df_raw.iloc[14, 1:]
print(names.tolist())

# Step 11: Walk through months and names side by side (zip).
# No month  -> keep the plain name (e.g. "Code")
# Has month -> join them with "_" (e.g. "Apr-2026_Total")
new_cols = []
for m, n in zip(months, names):
    if pd.isna(m):
        new_cols.append(n)
    else:
        new_cols.append(m + "_" + n)

print(new_cols)
print(len(new_cols))  # must be 16, one name per column in df

# Step 12: Replace df's column names with the new ones
df.columns = new_cols
print(df.head(3))


# -----------------------------------------------------------------------------
# PART 4: REMOVE WHAT WE DON'T NEED TO STORE
# -----------------------------------------------------------------------------

# Step 13: Performance is just Within / Total, so it can be recalculated any
# time. Find every column with "Performance" in its name and drop them.
perf_cols = df.filter(like="Performance").columns
print(len(perf_cols))
df = df.drop(columns=perf_cols)
print(df.shape)

# Step 14: England totals (Code = "Total") are a sum of the ICB rows.
# Keep them in their own table so they can't be double-counted.
england = df[df["Code"] == "Total"]
print(england.shape)

# Step 15: Everything that is NOT a total is an ICB row.
# england rows + icbs rows = all rows, so nothing was lost.
icbs = df[df["Code"] != "Total"]
print(icbs.shape)


# -----------------------------------------------------------------------------
# PART 5: RESHAPE FROM WIDE TO TIDY
# -----------------------------------------------------------------------------

# Step 16: melt turns the month columns into rows (wide -> long).
# The four id_vars columns stay as they are; each of the 8 month columns
# becomes rows. 12 rows x 8 columns = 96 rows.
#   month_measure = the old column name (e.g. "Apr-2026_Total")
#   value         = the number that was in that cell
long = icbs.melt(
    id_vars=["Code", "System", "Standard", "Cancer Type"],
    var_name="month_measure",
    value_name="value"
)
print(long.shape)
print(long.head(3))

# Step 17: month_measure holds two facts glued together. Split at the "_"
# into a month column and a measure column. expand=True gives two columns
# instead of one list.
long[["month", "measure"]] = long["month_measure"].str.split("_", expand=True)
print(long.head(3))

# Step 18: The glued column is no longer needed
long = long.drop(columns="month_measure")
print(long.shape)

# Step 19: Show the problem with the long table: Total and Within for the same
# ICB and month sit on TWO separate rows, so we can't simply divide one
# column by another.
one = long[
    (long["Code"] == "QR1")
    & (long["Standard"] == "FDS")
    & (long["Cancer Type"] == "ALL CANCERS")
    & (long["month"] == "Apr-2026")
]
print(one)

# Step 20: pivot is the opposite of melt. Each unique combination of the index
# columns becomes one row, and each value in "measure" (Total, Within) becomes
# its own column. 96 numbers / 2 per row = 48 rows.
# reset_index turns the index columns back into normal columns.
tidy = long.pivot(
    index=["Code", "System", "Standard", "Cancer Type", "month"],
    columns="measure",
    values="value"
).reset_index()
print(tidy.shape)
print(tidy.head(3))

# Step 21: pivot leaves the label "measure" above the column names. Remove it.
tidy.columns.name = None
print(tidy.head(3))


# -----------------------------------------------------------------------------
# PART 6: GET IT READY FOR A DATABASE
# -----------------------------------------------------------------------------

# Step 22: month is still text, so it sorts alphabetically (Apr, Jul, Jun).
# Convert it to a real date. %b = short month name, %Y = four-digit year.
# Each month becomes the 1st of that month (e.g. 2026-04-01).
tidy["month"] = pd.to_datetime(tidy["month"], format="%b-%Y")
print(tidy["month"].unique())

# Step 23: Databases prefer lowercase names with no spaces
# ("Cancer Type" -> "cancer_type")
tidy.columns = tidy.columns.str.lower().str.replace(" ", "_")
print(tidy.columns.tolist())

# Step 24: Final checks before storing
print(tidy.dtypes)          # month = datetime, total/within = float (some are .5)
print(tidy.isna().sum())    # missing values per column: should all be 0
# code + standard + cancer_type + month will be the database key,
# so each combination must appear only once: should be 0
print(tidy.duplicated(subset=["code", "standard", "cancer_type", "month"]).sum())

# Step 25: Sort so each ICB's months appear in calendar order
tidy = tidy.sort_values(["code", "standard", "cancer_type", "month"])
print(tidy.head())


# -----------------------------------------------------------------------------
# PART 7: SAVE THE CLEAN DATA
# -----------------------------------------------------------------------------

# Step 26: Save to a NEW file. The raw file stays untouched as the source of
# truth, so the cleaning can always be re-run from the original.
clean_file = r"C:\Users\ruchi\a\cwt_clean.xlsx"

# Step 27: Write the tidy table. index=False leaves out pandas' row numbers.
# (Close the file in Excel first, or this fails with a PermissionError.)
tidy.to_excel(clean_file, sheet_name="ICB Data", index=False)

# Step 28: Read it back to check. No header= needed: the clean file has its
# header in row 1, which is the default. Should be (48, 7).
check = pd.read_excel(clean_file, sheet_name="ICB Data")
print(check.shape)
print(check.head())

# Step 30 (bonus): Save ICB data and England totals as two sheets in one file.
# ExcelWriter keeps the file open while both sheets are added, then saves it.
# This REPLACES the file written in Step 27.
# Note: england is still wide; only the ICB rows went through the tidy steps.
with pd.ExcelWriter(clean_file) as writer:
    tidy.to_excel(writer, sheet_name="ICB Data", index=False)
    england.to_excel(writer, sheet_name="England Totals", index=False)