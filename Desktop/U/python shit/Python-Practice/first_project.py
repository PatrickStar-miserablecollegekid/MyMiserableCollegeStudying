import pandas as pd

data = {
    "Student": ["Alex", "Ben", "Chris", "David"],
    "Math": [85, 72, 91, 78],
    "English": [90, 81, 88, 75]
}

df = pd.DataFrame(data)

print(df)
print("\nAverage Math Score:", df["Math"].mean())
