import pandas as pd

om = pd.read_csv("data/open-meteo-dgkhan-2015-2025.csv", skiprows=3)

with open("data/nasa-power-dgkhan-2015-2025.csv") as f:
    skip = next(i for i, line in enumerate(f) if "-END HEADER-" in line) + 1
nasa = pd.read_csv("data/nasa-power-dgkhan-2015-2025.csv", skiprows=skip)

print("OPEN-METEO", om.shape)
print(om.head(3))
print("NASA", nasa.shape)
print(nasa.head(3))
print((nasa == -999).sum())