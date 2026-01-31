import pandas as pd

df = pd.read_csv('messy_data.csv')

print("--- Starting Data Cleaning ---")

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print("Step 1: Columns standardized.")

df = df.drop_duplicates()
print("Step 2: Duplicates removed.")

df = df.fillna(0) 
print("Step 3: Missing values handled.")

if 'salary' in df.columns:
    df['salary'] = pd.to_numeric(df['salary'], errors='coerce')

if 'join_date' in df.columns:
    df['join_date'] = pd.to_datetime(df['join_date'], errors='coerce')

print("Step 4: Data types corrected.")
df.to_csv('cleaned_dataset.csv', index=False)

with open('cleaning_log.txt', 'w') as f:
    f.write("Cleaning Log:\n")
    f.write("- Standardized column headers to lowercase and snake_case.\n")
    f.write("- Removed duplicate rows.\n")
    f.write("- Filled missing values with 0.\n")
    f.write("- Converted date and numeric columns to proper formats.")

print("\n--- DONE! ---")
print("Cleaned data saved as: cleaned_dataset.csv")
print("Log file saved as: cleaning_log.txt")
