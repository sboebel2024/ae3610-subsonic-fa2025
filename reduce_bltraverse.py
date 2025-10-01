import pandas as pd

input_file = "bltraverse_fixed.csv"
output_file = "bltraverse_reduced.csv"

R = 10.016 * 133.322  # Pa/volt

df = pd.read_csv(input_file)
df["DynPress"] = df["BaratronVoltage"] * R
df_reduced = df.groupby("Extension", as_index=False)["DynPress"].mean()
df_reduced.to_csv(output_file, index=False)

print(f"Reduced dataset saved to {output_file} with {len(df_reduced)} points.")
