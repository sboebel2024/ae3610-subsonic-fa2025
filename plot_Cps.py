import pandas as pd
import matplotlib.pyplot as plt

p_inf = 97.91e3   # [Pa]
T_inf = 21.1 + 273.15  # [K]
R = 287.0  # [J/kgK]
V_inf = 16.2  # [m/s]

rho = p_inf / (R * T_inf)
q_inf = 0.5 * rho * V_inf**2
print(f"rho = {rho:.3f} kg/m^3, q_inf = {q_inf:.2f} Pa")

upper_mapping = {
    "LE": 0.0, "U1": 0.025, "U2": 0.05, "U3": 0.1, "U4": 0.15, "U5": 0.2,
    "U6": 0.3, "U7": 0.4, "U9": 0.6, "U10": 0.7, "U11": 0.8, "U12": 0.9
}
lower_mapping = {
    "L1": 0.025, "L2": 0.1, "L3": 0.2, "L4": 0.3, "L5": 0.4, "L6": 0.5,
    "L7": 0.6, "L8": 0.7, "L9": 0.8, "L10": 0.898, "TE": 1.0
}

lower = pd.read_csv("lower_processed.csv")
upper = pd.read_csv("upper_processed.csv")

lower.rename(columns={lower.columns[0]: "x/c"}, inplace=True) # Rename index cols
upper.rename(columns={upper.columns[0]: "x/c"}, inplace=True)

aoa_colors = {
    "-5deg": "blue",
    "0deg": "deepskyblue",
    "+5deg": "lightcoral",
    "+10deg": "red",
}

plt.figure(figsize=(9,7))

aoa_handles = []
surface_handles = []

for aoa, color in aoa_colors.items():
    # upper
    upper_vals = upper[aoa].iloc[:len(upper_mapping)].values / q_inf
    plt.scatter(list(upper_mapping.values()), upper_vals,
                c=color, marker="o")

    # lower
    lower_vals = lower[aoa].iloc[:len(lower_mapping)].values / q_inf
    plt.scatter(list(lower_mapping.values()), lower_vals,
                c=color, marker="s")
    
    aoa_handles.append(plt.Line2D([0],[0], marker='o', color='w',
                                  markerfacecolor=color, markersize=8, label=aoa))

# legend appends
surface_handles.append(plt.Line2D([0],[0], marker='o', color='w',
                                  markerfacecolor='black', markersize=8, label="Upper Surface"))
surface_handles.append(plt.Line2D([0],[0], marker='s', color='w',
                                  markerfacecolor='black', markersize=8, label="Lower Surface"))

plt.gca().invert_yaxis()
plt.title("")
plt.xlabel("x/c")
plt.ylabel("Cp")
plt.grid(True)

legend1 = plt.legend(handles=surface_handles, loc="upper right", title="Surface")
plt.gca().add_artist(legend1)
plt.legend(handles=aoa_handles, loc="upper right", bbox_to_anchor=(1,0.7), title="AoA")

plt.tight_layout()
plt.show()

aoa_colors_high = {
    "0deg": "deepskyblue",
    "+10deg": "red",
    "+12.5deg": "darkred",
    "+15deg": "black",
}

plt.figure(figsize=(9,7))

aoa_handles = []
surface_handles = []

for aoa, color in aoa_colors_high.items():
    # upper
    upper_vals = upper[aoa].iloc[:len(upper_mapping)].values / q_inf
    plt.scatter(list(upper_mapping.values()), upper_vals,
                c=color, marker="o")

    # lower
    lower_vals = lower[aoa].iloc[:len(lower_mapping)].values / q_inf
    plt.scatter(list(lower_mapping.values()), lower_vals,
                c=color, marker="s")
    
    aoa_handles.append(plt.Line2D([0],[0], marker='o', color='w',
                                  markerfacecolor=color, markersize=8, label=aoa))

# surface legend
surface_handles.append(plt.Line2D([0],[0], marker='o', color='w',
                                  markerfacecolor='black', markersize=8, label="Upper Surface"))
surface_handles.append(plt.Line2D([0],[0], marker='s', color='w',
                                  markerfacecolor='black', markersize=8, label="Lower Surface"))

plt.gca().invert_yaxis()
plt.title("")
plt.xlabel("x/c")
plt.ylabel("Cp")
plt.grid(True)

legend1 = plt.legend(handles=surface_handles, loc="upper right", title="Surface")
plt.gca().add_artist(legend1)
plt.legend(handles=aoa_handles, loc="upper right", bbox_to_anchor=(1,0.7), title="AoA")

plt.tight_layout()
plt.show()
