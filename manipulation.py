import pandas as pd

data = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", "Manager", "Developer", "Analyst"],
    "Salary": [100, 200, None, None]
}

df = pd.DataFrame(data)

print("===== Original DataFrame =====")
print(df)

print("\n===== First 2 Rows =====")
print(df.head(2))

print("\n===== Last 2 Rows =====")
print(df.tail(2))

print("\n===== Null Values in Each Column =====")
print(df.isnull().sum())

print("\nTotal Null Values in DataFrame:", df.isnull().sum().sum())

print("\n===== DataFrame Info =====")
df.info()

df_no_null_rows = df.dropna()

print("\n===== After Dropping Rows with Null Values =====")
print(df_no_null_rows)

df_no_null_columns = df.dropna(axis=1)

print("\n===== After Dropping Columns with Null Values =====")
print(df_no_null_columns)

df["Salary"].fillna(300, inplace=True)

print("\n===== After Filling Salary Null Values with 300 =====")
print(df)

df["Role"].fillna("CEO", inplace=True)

print("\n===== After Filling Role Null Values with 'CEO' =====")
print(df)
