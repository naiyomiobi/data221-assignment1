#question 8: pandas dataFrame with computed column

import pandas as pd

data = {
    "A": [1, 2, 2, 1],
    "B": [3.1, 4.2, 1.5, 6.3],
    "C": [800, 150, 400, 210]
}

#my code
df = pd.DataFrame(data)

#new column: a * b
df["A_times_B"] = df["A"] * df["B"]

print(df)
