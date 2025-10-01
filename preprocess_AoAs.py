import pandas as pd

lower_file = "lower.csv"
upper_file = "upper.csv"

aoa_ranges = {
    "-5deg": (69, 77),
    "0deg": (86, 95),
    "+5deg": (101, 110),
    "+10deg": (117, 127),
    "+12.5deg": (136, 156),
    "+15deg": (165, 171),
}

MMHG_TO_PA = 133.322

def average_by_range(df, ranges):
    results = {}
    for label, (start, end) in ranges.items():
        subset = df[(df.iloc[:, 0] >= start) & (df.iloc[:, 0] <= end)]
        mean_values = subset.iloc[:, 1:].mean() * MMHG_TO_PA
        results[label] = mean_values
    return pd.DataFrame(results)

def process_file(input_file, output_file, ranges):
    df = pd.read_csv(input_file)
    averaged = average_by_range(df, ranges)
    averaged.to_csv(output_file, index=True)
    print(f"Saved to {output_file}")

if __name__ == "__main__":
    process_file(lower_file, "lower_processed.csv", aoa_ranges)
    process_file(upper_file, "upper_processed.csv", aoa_ranges)
