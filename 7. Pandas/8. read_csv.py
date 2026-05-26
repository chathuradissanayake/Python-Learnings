import pandas as pd

df = pd.read_csv('data.csv')

print(df.to_string())   #Tip: use to_string() to print the entire DataFrame.


print(df)   #If you have a large DataFrame with many rows, Pandas will only return the first 5 rows, and the last 5 rows: