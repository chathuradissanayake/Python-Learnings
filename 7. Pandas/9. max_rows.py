# The number of rows returned is defined in Pandas option settings.
# You can check your system's maximum rows with the pd.options.display.max_rows statement.

import pandas as pd

print(pd.options.display.max_rows) #default 60


# we can define

pd.options.display.max_rows = 9999

df = pd.read_csv('data.csv')

print(df) 