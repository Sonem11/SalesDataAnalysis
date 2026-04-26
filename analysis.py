import pandas as pd

df = pd.read_csv("sales.csv")

print(df)
print("Total revenue:", df["Revenue"].sum())
print("Average units sold:", df["UnitsSold"].mean())
print("Best performing product:", df.loc[df["Revenue"].idxmax()])
print("Worst performing product:", df.loc[df["Revenue"].idxmin()])
