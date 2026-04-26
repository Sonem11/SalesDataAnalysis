import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.csv")

# Revenue chart
plt.bar(df["Region"], df["Revenue"], color="blue")
plt.xlabel("Region")
plt.ylabel("Revenue (€)")
plt.title("Revenue per Region")
plt.savefig("revenue.png")
plt.show()

# Units sold chart
plt.bar(df["Region"], df["UnitsSold"], color="green")
plt.xlabel("Region")
plt.ylabel("Units Sold")
plt.title("Units Sold per Region")
plt.savefig("units.png")
plt.show()
