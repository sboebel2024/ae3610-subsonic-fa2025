import pandas as pd

input_file = "bltraverse_v2.txt"  
output_file = "bltraverse_fixed.csv" 
chunk_size = 100              

df = pd.read_csv(input_file, sep="\t", header=None, names=["Junk", "Extension", "BaratronVoltage"])

n = len(df)
n_groups = n // chunk_size  
df_reduced = (
    df.iloc[:n_groups * chunk_size]  
    .groupby(df.index[:n_groups * chunk_size] // chunk_size)
    .mean()
)

df_reduced.to_csv(output_file, index=False)

print(f"Saved to {output_file}.")