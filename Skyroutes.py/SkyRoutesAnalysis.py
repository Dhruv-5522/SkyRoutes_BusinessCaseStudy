from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
CSV_FILES = [f for f in BASE_DIR.glob("*.csv") if f.name != "skyroutes_clean.csv"]
df = pd.read_csv(CSV_FILES[0]).drop_duplicates()

df.columns = [c.strip() for c in df.columns]

rename_map = {}
for col in df.columns:
    key = col.lower().replace("_", "").replace(" ", "")
    if key in ("routecode", "route", "routeid"):
        rename_map[col] = "RouteCode"
    elif key in ("aircrafttype", "aircraft", "plane"):
        rename_map[col] = "AircraftType"
    elif key in ("operationalcost", "cost", "operatingcost"):
        rename_map[col] = "OperationalCost"
    elif key in ("seatssold", "passengers", "soldseats"):
        rename_map[col] = "SeatsSold"
    elif key in ("seatsavailable", "capacity", "totalseats"):
        rename_map[col] = "SeatsAvailable"
df = df.rename(columns=rename_map)

df["Profit"] = df["Revenue"] - df["OperationalCost"]
df["OccupancyPct"] = (df["SeatsSold"] / df["SeatsAvailable"]) * 100

df.groupby("RouteCode")["Profit"].sum().sort_values().plot(kind="barh", title="Profit by Route")
plt.tight_layout()
plt.savefig(BASE_DIR / "route_profit.png")
plt.close()

df.groupby("AircraftType")["Profit"].sum().sort_values().plot(kind="barh", title="Profit by Aircraft")
plt.tight_layout()
plt.savefig(BASE_DIR / "aircraft_profit.png")
plt.close()

df.to_csv(BASE_DIR / "skyroutes_clean.csv", index=False)
print("Rows:", len(df))
print("Saved skyroutes_clean.csv, route_profit.png, aircraft_profit.png")