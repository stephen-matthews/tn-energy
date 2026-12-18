import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Retail_sales_of_electricity.csv", skiprows=4)
df = df.iloc[4:8]
df = df.set_index("description")
df = df.T
df = df.drop(["units", "source key"])
df = df.apply(pd.to_numeric, errors="coerce")
df.columns = ["total", "residential", "commercial", "industrial"]
df.index = pd.to_datetime(df.index, format="%b %Y")              
print(df.head())
yearly = df.loc[:"2025", "total"].resample("YE").sum()
yearly.plot(kind="bar", title="Tennessee electricity sales by year") 
print(yearly)
plt.ylabel("million kWh")
plt.savefig("yearly_sales.png", dpi=150, bbox_inches="tight")
plt.show()