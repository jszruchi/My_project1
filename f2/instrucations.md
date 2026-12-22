# CWT practice exercises

Twelve small modules that teach every technique used in the CWT cleaning script, one at a time. Work through them in order and write your own code. The finished script in `f1` is only for when you're stuck.

## Progress

- [x] Module 1: Reading Excel files
- [x] Module 2: Looking at a table
- [x] Module 3: Picking cells with `iloc`
- [x] Module 4: Dropping columns and rows
- [x] Module 5: Missing values and `ffill`
- [ ] Module 6: Lists, loops and `zip`
- [ ] Module 7: Filtering rows and columns
- [ ] Module 8: `melt` (wide to long)
- [ ] Module 9: Splitting text with `.str`
- [ ] Module 10: `pivot` (long to wide)
- [ ] Module 11: Dates and tidy column names
- [ ] Module 12: Checks, sorting and saving

---

## How to use

### Files (all in your `f2` folder)

| File | What it's for |
| --- | --- |
| `raw.xlsx` | Copy of the practice sheet. Read it, never change it |
| your main `.py` file | Where you write the exercise code |
| `raw_view.csv` | Viewer file for finding row and column numbers. The first number on each line is the row; count the commas to get the column |

### Setup (top of your main file)

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| S.1 | – | Import pandas | usual short name | no error |
| S.2 | – | Store the path to `raw.xlsx` in `raw_file` | put `r` before the string | no error |
| S.3 | `raw` | Read "System Level Performance" with no header | `header=` Python's word for nothing | shape `(34, 17)` |
| S.4 | `d` | Read the same sheet using row 14 as the header | `header=14` | shape `(19, 17)` |

### The tables you build, in order

Each step saves into a new name, so you can always go back and check an earlier table.

| Table | Made in | What it is | Shape |
| --- | --- | --- | --- |
| `raw` | S.3 | The sheet exactly as it is; use it for looking and for `iloc` | `(34, 17)` |
| `d` | S.4 | The sheet with real column names | `(19, 17)` |
| `d1` | 4.3 | `d` without the empty column A | `(19, 16)` |
| `d2` | 4.7 | `d1` without the blank rows | `(16, 16)` |
| `d3` | 6.10 | `d2` with clean column names like `Apr-2026_Total` | `(16, 16)` |
| `d4` | 7.2 | `d3` without the Performance columns | `(16, 12)` |
| `icbs` | 7.5 | ICB rows only (no England totals) | `(12, 12)` |
| `long` | 8.3 | `icbs` reshaped from wide to long | `(96, 6)` |
| `tidy` | 10.3 | One row per ICB, standard, cancer type and month | `(48, 7)` |

### Rules that keep coming up

- A method with no `()` prints `<bound method …>`. Add the brackets.
- Most pandas methods return a new table and leave the original alone. To keep the result, save it into a variable.
- Keep data as pandas while you work on it. Use `to_list()` only to look at it.
- Ask for the code whenever you want it.

---

## Module 1: Reading Excel files

`read_excel` turns a sheet into a table. `sheet_name` picks the sheet, and `header` picks the row holding the column names.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 1.1 | new: dictionary | Read the file with `sheet_name=None` and print the type of what you get back | `type()` | `<class 'dict'>` |
| 1.2 | the dictionary | Print the sheet names | the dictionary method that lists keys, with `()` | `dict_keys(['System Level Performance'])` |
| 1.3 | the dictionary | Take the "System Level Performance" table out by its name | square brackets + the key | a table with odd headers |
| 1.4 | `raw`, `d` | Read the sheet twice: `raw` with no header, `d` with row 14 as the header. Print both shapes | same line twice, different `header` | `(34, 17)` and `(19, 17)` |
| 1.5 | – | List the sheet names without reading any data | `pd.ExcelFile(...)`, then its `sheet_names` attribute (no brackets) | `['System Level Performance']` |

**Questions**
- In 1.4, where did the 15 missing rows go?
- Which `sheet_name` values give a table, and which give a dictionary?

---

## Module 2: Looking at a table

The tools for checking a table's size and contents before you change anything.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 2.1 | `raw` | Print the last 3 rows | opposite of `head` | ICB rows |
| 2.2 | `raw` | Print the number of rows only | `.shape` + `[ ]`, counting from 0, or `len()` | `34` |
| 2.3 | `d` | Count the columns | `len()` on the columns | `17` |
| 2.4 | `d` | Print the columns, then print them with `.to_list()` | compare the two outputs | a plain list of names |
| 2.5 | `raw` | Save `raw` to `raw_view.csv` in `f2`, keeping row numbers | full path in a variable, `to_csv`, `index=True` | the file appears in `f2` |

**Questions**
- In 2.4, which output is easier to read, and why?

---

## Module 3: Picking cells with `iloc`

`iloc[row, column]` picks cells by position, counting from 0. The end number of a range is not included. Every step uses `raw`, because its row numbers match `raw_view.csv`.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 3.1 | `raw` | Print the cell at row 0, column 1 | `iloc[row, col]` | the sheet title |
| 3.2 | `raw` | Print the Data status sentence | row 4, column 1 | `Data status: Apr-2026…` |
| 3.3 | `raw` | Print row 15, columns 1 to 4, as a list | `1:5`, then `.to_list()` | `['Total', 'England', 'FDS', 'ALL CANCERS']` |
| 3.4 | `raw` | Print rows 15 to 17, columns 1 to 2 | `15:18` and `1:3` | two England rows, then `NaN` |
| 3.5 | `raw` | Check whether all of column 0 is empty, then try column 1 | `:` for all rows, then `.isna()`, then `.all()` | `True`, then `False` |

**Questions**
- In 3.4, why is row 17 all `NaN`?
- In 3.5, why does `.all()` without `.isna()` give a misleading answer?

---

## Module 4: Dropping columns and rows

`drop` removes columns by exact name, and `dropna` removes rows with empty cells. Both return a new table, so save the result to keep it.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 4.1 | `d` | Print the first 3 column names as a list | `columns`, a slice, then `to_list()` | `['Unnamed: 0', 'Code', 'System']` |
| 4.2 | `d` | Drop `Unnamed: 0` without saving, then print `d.shape` | `drop(columns=...)` on its own line | still `(19, 17)` |
| 4.3 | `d` → `d1` | Drop `Unnamed: 0` and save it as `d1`. Print both shapes | new name in front | `d1` `(19, 16)`, `d` `(19, 17)` |
| 4.4 | `d1` → `small` | Make `small` without `System` and `Cancer Type`. Print both shapes | two names go in a list `[ ]` | `small` `(19, 14)`, `d1` `(19, 16)` |
| 4.5 | `d1` → `test_all` | Drop rows where every cell is empty | `dropna(how=...)` | `(16, 16)` |
| 4.6 | `raw` → `test_any` | Drop rows where any cell is empty | the other `how` setting | `(0, 17)` |
| 4.7 | `d1` → `d2` | Drop the fully empty rows and save as `d2` | same as 4.5 | `(16, 16)` |

**Questions**
- In 4.2, why is the shape unchanged?
- In 4.4, why is `d1` unchanged?
- In 4.6, which column made every row disappear?

---

## Module 5: Missing values and `ffill`

`isna()` marks each empty cell as `True`, `sum()` counts the `True` values, and `ffill()` copies each value forward into the gaps after it.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 5.1 | `d1` | Count the missing values in each column | `isna()`, then `sum()` | `3` in every column |
| 5.2 | `d2` | Do the same on `d2` | same line, different table | `0` in every column |
| 5.3 | `raw` → `months` | Take row 13, column 1 onwards, as `months`. Print it as a list | `iloc[row, 1:]`; `to_list()` only in the print | four `nan`, then `Apr-2026`, `nan`, `nan`, `May-2026`… |
| 5.4 | `months` | Count how many are missing | `isna()`, then `sum()` | `12` |
| 5.5 | `months` → `monthsf` | Forward-fill into `monthsf`. Print it as a list | `ffill()` | each month 3 times; first four still `nan` |
| 5.6 | `monthsf` | Count how many are still missing | same as 5.4 | `4` |
| 5.7 | `months` → `monthsb` | Backward-fill into `monthsb`. Print the first 5 as a list | `bfill()`, then `head()` or `[:5]` | `Apr-2026` five times |

**Questions**
- In 5.1, why exactly 3 in every column?
- In 5.6, why weren't the first four filled?
- In 5.7, why is `bfill` wrong for this data?

---

## Module 6: Lists, loops and `zip`

This plain-Python module builds the new column names. Practise on small made-up lists in 6.1 to 6.7, then use the real rows in 6.8 to 6.10. A `for` loop repeats once per item, and `zip` walks through two lists side by side.

| Step | Table / list | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 6.1 | new: `names_t` | Make a list of `Code`, `Total`, `Within`. Print it and its length | `[ ]` and `len()` | `['Code', 'Total', 'Within']`, then `3` |
| 6.2 | new: `basket` | Make an empty list, add `"Apr"`, then print it | `[]`, then `.append()` | `['Apr']` |
| 6.3 | `names_t` | Loop through `names_t` and print each item | `for n in …:` and indent the print | 3 lines, one name each |
| 6.4 | `names_t` → `upper` | Loop through `names_t` and append each name in capitals to `upper` | `.upper()` on a string | `['CODE', 'TOTAL', 'WITHIN']` |
| 6.5 | new: `months_t` | Make the list `None`, `"Apr"`, `"Apr"`. Loop through it and `names_t` together, printing each pair | `for m, n in zip(…, …):` | `None Code`, `Apr Total`, `Apr Within` |
| 6.6 | both → `joined` | Same loop, but join each pair with `"_"` and append to `joined` | `m + "_" + n` | an error on the first pair |
| 6.7 | both → `joined` | Fix 6.6: if the month is missing, append the name alone; otherwise append the joined version | `if pd.isna(m):` … `else:` | `['Code', 'Apr_Total', 'Apr_Within']` |
| 6.8 | `monthsf` + `raw` → `new_cols` | Take row 14 of `raw` (column 1 onwards) as `names`, then repeat 6.7 with `monthsf` and `names` | same as 5.3, different row | 16 names: `Code`, `System`, `Standard`, `Cancer Type`, `Apr-2026_Total`… |
| 6.9 | `new_cols`, `d2` | Check that `new_cols` and `d2`'s columns are the same length | `len()` on both, compare with `==` | `True` |
| 6.10 | `d2` → `d3` | Copy `d2` as `d3`, then set `d3`'s columns to `new_cols`. Print `d3`'s first 3 rows and `d2`'s column names | `.copy()`, then `d3.columns = …` | `d3` has the new names; `d2` still has `Total.1`… |

**Questions**
- In 6.6, what does the error say?
- In 6.9, why must the lengths match?
- In 6.10, why is `.copy()` needed here when 4.4 didn't need it?

---

## Module 7: Filtering rows and columns

A condition such as `d4["Code"] == "Total"` gives one `True` or `False` per row, and putting it inside `d4[ ]` keeps only the `True` rows. `filter(like=...)` picks columns by part of their name.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 7.1 | `d3` | List the columns whose name contains "Performance" | `filter(like=...)`, then `.columns` | 4 names, `Apr-2026_Performance`… |
| 7.2 | `d3` → `d4` | Drop those columns and save as `d4` | pass the 7.1 result to `drop` | `(16, 12)` |
| 7.3 | `d4` | Make the True/False check for `Code` equals `"Total"`, print it, then count the `True` values | `==`, then `sum()` | 16 values, then `4` |
| 7.4 | `d4` → `england` | Keep only the rows where `Code` is `"Total"` | put the 7.3 check inside `d4[ ]` | `(4, 12)` |
| 7.5 | `d4` → `icbs` | Keep every row where `Code` is not `"Total"` | `!=` | `(12, 12)` |
| 7.6 | `icbs` | Count how many different ICBs there are | `nunique()` on `System` | `3` |
| 7.7 | `icbs` | Keep rows where `Standard` is `"FDS"` and `Cancer Type` is `"Breast"` | join two checks with `&`; each check in its own `( )` | `(3, 12)` |

**Questions**
- Why is Performance safe to drop?
- In 7.5, what does 4 + 12 = 16 prove?
- In 7.7, why do the brackets around each check matter?

---

## Module 8: `melt` (wide to long)

`melt` keeps the columns named in `id_vars` and turns every other column into rows, so a new month adds rows instead of columns.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 8.1 | new: `id_cols` | Make a list of the four descriptive column names | `Code`, `System`, `Standard`, `Cancer Type` | the 4 names |
| 8.2 | `icbs` → `mini` | Melt only the first 2 rows of `icbs`, keeping `id_cols`. Print the shape and the column names | `head(2)`, then `melt(id_vars=...)` | `(16, 6)`, ending in `variable`, `value` |
| 8.3 | `icbs` → `long` | Melt all of `icbs`, naming the new columns `month_measure` and `value` | `var_name=`, `value_name=` | `(96, 6)` |
| 8.4 | `long` | Count how many rows each `month_measure` value has, and how many different values there are | `value_counts()`, `nunique()` | `12` each; `8` values |

**Questions**
- Before 8.3, predict the row count from 12 rows × 8 month columns.
- In 8.2, what did pandas name the two new columns when you didn't choose?

---

## Module 9: Splitting text with `.str`

`.split()` cuts one string at a character. On a column, `.str.split()` does the same to every row, and `expand=True` returns the pieces as separate columns.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 9.1 | – | Split the single string `"Apr-2026_Total"` at the underscore | plain Python `.split("_")` | `['Apr-2026', 'Total']` |
| 9.2 | `long` | Split the `month_measure` column at the underscore and print the first 2 results as a list | `.str.split("_")`, `head(2)`, `to_list()` | `[['Apr-2026', 'Total'], ['Apr-2026', 'Total']]` |
| 9.3 | `long` | Same split with `expand=True`; print the first 3 rows | no new variable yet | 2 columns, numbered `0` and `1` |
| 9.4 | `long` | Save the 9.3 result as two new columns, `month` and `measure` | `long[["month", "measure"]] = …` | `(96, 8)` |
| 9.5 | `long` | Drop `month_measure` and save back into `long` | `drop(columns=...)` | `(96, 7)` |
| 9.6 | `long` | Print the different values in `measure`, then in `month` | `unique()` | `Total`, `Within`; then the 4 months |

**Questions**
- In 9.2, why are the results lists, and what does `expand=True` change?

---

## Module 10: `pivot` (long to wide)

`pivot` is the reverse of `melt`. Each unique combination of the `index` columns becomes one row, and each value in the `columns` column becomes its own column.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 10.1 | `long` | Show the rows for `QR1`, `FDS`, `ALL CANCERS`, `Apr-2026` | four checks joined with `&` | 2 rows: one `Total`, one `Within` |
| 10.2 | `long` → `wide` | Pivot with `id_cols` plus `month` as the index, `measure` as the columns and `value` as the values. Print the shape and first 3 rows | `pivot(index=, columns=, values=)` | `(48, 2)` |
| 10.3 | `wide` → `tidy` | Turn the index back into normal columns | `reset_index()` | `(48, 7)` |
| 10.4 | `tidy` | Remove the `measure` label above the column names | set `tidy.columns.name` to nothing | the label is gone |
| 10.5 | `tidy` → `perf` | Calculate Within ÷ Total as a separate variable (not a new column). Print the first value | `/` between two columns | `0.6604` |

**Questions**
- In 10.1, why are two rows awkward for working out Within ÷ Total?
- In 10.2, why are there only 2 columns?
- In 10.5, why don't we store this in the table?

---

## Module 11: Dates and tidy column names

Text months sort alphabetically, so they become real dates with `pd.to_datetime`. Column names become lowercase with underscores so a database accepts them.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 11.1 | `tidy` | Print the data type of `month` | `.dtype` on the column | `object` or `str`, depending on your pandas version |
| 11.2 | – | Convert the single string `"Apr-2026"` to a date | `pd.to_datetime(…, format="%b-%Y")` | `2026-04-01 00:00:00` |
| 11.3 | `tidy` | Convert the whole `month` column and save it back. Print its data type | same as 11.2, on the column | `datetime64` |
| 11.4 | `tidy` | Print the different months | `unique()` | four dates, each the 1st of the month |
| 11.5 | `tidy` | Print the column names in lowercase, without saving | `tidy.columns.str.lower()` | `cancer type` still has a space |
| 11.6 | `tidy` | Make the names lowercase with underscores instead of spaces, and save them | chain `.str.replace(" ", "_")` | `code`, `system`, `standard`, `cancer_type`, `month`, `total`, `within` |

**Questions**
- In 11.2, what do `%b` and `%Y` stand for?
- Why does every date land on the 1st?

---

## Module 12: Checks, sorting and saving

Before storing, confirm the types, that nothing is missing and that the key is unique. Then sort and save to a new file, never over the raw one.

| Step | Table | Task | Hint | You should see |
| --- | --- | --- | --- | --- |
| 12.1 | `tidy` | Print the data type of every column | `.dtypes` | `month` is a date; `total` and `within` are floats |
| 12.2 | `tidy` | Count every missing value in the whole table as one number | `isna()`, then `sum()` twice | `0` |
| 12.3 | `tidy` | Count duplicates of `code`, `standard`, `cancer_type` and `month` together | `duplicated(subset=[…])`, then `sum()` | `0` |
| 12.4 | `tidy` | Sort by `code`, `standard`, `cancer_type`, `month` and save back. Print the first 4 row numbers | `sort_values([…])`, then `.index[:4]` | `QH2` first; row numbers jumbled |
| 12.5 | `tidy` | Renumber the rows from 0 | `reset_index(drop=True)` | `0, 1, 2, 3` |
| 12.6 | `tidy` | Save to `cwt_clean.xlsx` in `f2`, sheet `ICB Data`, without row numbers | full path in a variable, `to_excel`, `index=False` | the file appears |
| 12.7 | file → `check` | Read the file back and print its shape | no `header` needed | `(48, 7)` |
| 12.8 | `tidy`, `england` | Save both tables as two sheets, `ICB Data` and `England Totals`, then list the sheet names | `with pd.ExcelWriter(…) as writer:` | `['ICB Data', 'England Totals']` |

> Close the file in Excel before running 12.6 or 12.8, or you will get a `PermissionError`.

**Questions**
- Why are floats right for `total` and `within`?
- In 12.5, what does `drop=True` stop?
- In 12.7, why is no `header` needed?

---

## Next stage

Load `cwt_clean.xlsx` into the database.