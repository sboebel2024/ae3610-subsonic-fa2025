import pandas as pd
import matplotlib.pyplot as plt

input_file = "bltraverse_reduced.csv"

df = pd.read_csv(input_file)
u_inf = df.loc[df["Extension"] == 4.0, "DynPress"].mean()
threshold = 0.99 * u_inf
candidates = df.loc[df["DynPress"] >= threshold, "Extension"]
delta = candidates.min() if not candidates.empty else None
df["u_norm"] = df["DynPress"] / u_inf
df["y_norm"] = df["Extension"] / delta

plt.figure(figsize=(7,6))
plt.scatter(df["u_norm"], df["y_norm"], c="black", marker="o")
plt.title("")
plt.xlabel("u/u_edge")
plt.ylabel("y/delta")
plt.grid(True)
plt.show()

print(f"u_inf = {u_inf:.4f}, delta = {delta:.4f}")
