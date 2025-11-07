# data_cleaning.py
import pandas as pd

# Example: Load and clean a sample dataset
df = pd.DataFrame({
    'Name': ['A', 'B', None, 'C'],
    'Age': [23, None, 31, 28]
})

df.dropna(inplace=True)
print("✅ Data cleaned successfully!")
print(df)
