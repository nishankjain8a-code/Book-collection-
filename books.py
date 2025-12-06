import pandas as pd
import matplotlib.pyplot as plt

# ====== Load CSV ======
file = "D:\JAVA\libary\cleaned_data.csv"  # change your file
df = pd.read_csv(file)

# ====== Dashboard Info ======
print("\n========== BASIC DASHBOARD ==========")
print("\nPreview of Data:")
print(df.head())

print("\nSummary Statistics:")
print(df.describe())

# Columns
numeric_cols = df.select_dtypes(include='number').columns.tolist()
category_cols = df.select_dtypes(include='object').columns.tolist()

if not numeric_cols:
    print("\nNo numeric columns found!")
    exit()

# ====== Graph Selection Menu ======
print("\nSelect a graph type:")
print("1. Line Chart")
print("2. Bar Chart")
print("3. Pie Chart")
print("4. Histogram")
print("5. Scatter Plot")

choice = input("\nEnter your choice (1–5): ")

# ====== Select Column ======
print("\nAvailable Numeric Columns:")
for i, col in enumerate(numeric_cols, 1):
    print(f"{i}. {col}")

col_choice = int(input("Select a numeric column: "))
col = numeric_cols[col_choice - 1]

# ====== Plot Based on Selection ======
if choice == '1':
    plt.plot(df[col])
    plt.title(f"Line Chart of {col}")
    plt.xlabel("Index")
    plt.ylabel(col)
    plt.show()

elif choice == '2':
    plt.bar(df.index, df[col])
    plt.title(f"Bar Chart of {col}")
    plt.xlabel("Index")
    plt.ylabel(col)
    plt.show()

elif choice == '3':
    if category_cols:
        print("\nAvailable Category Columns:")
        for i, c in enumerate(category_cols, 1):
            print(f"{i}. {c}")

        cat_choice = int(input("Select a category column: "))
        cat = category_cols[cat_choice - 1]

        pie_data = df[cat].value_counts()
        plt.pie(pie_data.values, labels=pie_data.index, autopct='%1.1f%%')
        plt.title(f"Pie Chart of {cat}")
        plt.show()
    else:
        print("\nNo category columns available for pie chart.")

elif choice == '4':
    plt.hist(df[col], bins=10)
    plt.title(f"Histogram of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()

elif choice == '5':
    print("\nSelect second numeric column for Scatter Plot:")
    for i, c in enumerate(numeric_cols, 1):
        print(f"{i}. {c}")

    col_choice2 = int(input("Select column: "))
    col2 = numeric_cols[col_choice2 - 1]

    plt.scatter(df[col], df[col2])
    plt.title(f"Scatter Plot: {col} vs {col2}")
    plt.xlabel(col)
    plt.ylabel(col2)
    plt.show()

else:
    print("\nInvalid choice.")
