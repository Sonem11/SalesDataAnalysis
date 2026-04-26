import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.csv")

# Revenue trend
plt.plot(df["Region"], df["Revenue"], marker="o", color="blue")
plt.xlabel("Region")
plt.ylabel("Revenue (€)")
plt.title("Revenue Trend Across Regions")
plt.grid(True)
plt.savefig("revenue_trend.png")
plt.show()

# Units sold trend
plt.plot(df["Region"], df["UnitsSold"], marker="o", color="green")
plt.xlabel("Region")
plt.ylabel("Units Sold")
plt.title("Units Sold Trend Across Regions")
plt.grid(True)
plt.savefig("units_trend.png")
plt.show()
