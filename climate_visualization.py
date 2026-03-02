import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("clean_weather_data.csv")

# Convert day column to datetime
df["day"] = pd.to_datetime(df["day"])

# Create average temperature column
df["avgTemp"] = (df["tempMin"] + df["tempMax"]) / 2

# Sort by date (important for line plot)
df = df.sort_values("day")

# Set seaborn style
sns.set(style="whitegrid")

# ==============================
# 📈 LINE PLOT - Temperature Trend Over Time
# ==============================

plt.figure(figsize=(12,6))
plt.plot(df["day"], df["avgTemp"], color="red")
plt.title("Average Temperature Trend (2015-2019)")
plt.xlabel("Year")
plt.ylabel("Average Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==============================
# 🔵 SCATTER PLOT - Min vs Max Temperature
# ==============================

plt.figure(figsize=(8,6))
sns.scatterplot(x=df["tempMin"], y=df["tempMax"])
plt.title("Minimum vs Maximum Temperature")
plt.xlabel("Minimum Temperature (°C)")
plt.ylabel("Maximum Temperature (°C)")
plt.tight_layout()
plt.show()