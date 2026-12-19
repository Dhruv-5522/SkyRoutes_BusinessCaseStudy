# 🌐 SkyRoutes Route & Aircraft Profit Dashboard

## 📊 Project Overview
An end-to-end profitability analysis for **SkyRoutes** in `skyroutes-profit-dashboard`, combining **SQL**, **Python**, and **Power BI** to clean flight records, compute profit and occupancy metrics, and explore route and aircraft performance interactively.

## 🛠️ Workflow (SQL, Python & Power BI)

### 🗄️ SQL
- Loaded the raw SkyRoutes flights data (`FlightID`, `Origin`, `Destination`, `RouteCode`, `AircraftType`, `FlightDate`, `FlightDuration`, `SeatsAvailable`, `SeatsSold`, `Revenue`, `OperationalCost`).
- Filtered out nulls, invalid or negative seat counts, and malformed dates before aggregating.
- Calculated `Profit = Revenue - OperationalCost` and `OccupancyPct = (SeatsSold * 100.0) / NULLIF(SeatsAvailable, 0)`.
- Grouped records by `RouteCode` and `AircraftType` to verify route and aircraft margins (such as `DEL-LHR` vs `HYD-MAA` and `A350` vs `ATR72`).

### 🐍 Python (`SkyRoutesAnalysis.py`)
- Imported the dataset with `pandas` and standardized column names.
- Converted numeric columns (`Revenue`, `OperationalCost`, `SeatsAvailable`, `SeatsSold`, `OccupancyPct`) and verified row counts.
- Recomputed `Profit` so the exported data stayed consistent with SQL checks.
- Saved the cleaned dataset as `skyroutes_clean.csv`.
- Generated static horizontal bar charts with `matplotlib` and exported `route_profit.png` and `aircraft_profit.png`.

### 📈 Power BI (`SkyRoutes_Dashboard.pbix`)
- Loaded `skyroutes_clean.csv` via **Home → Get data → Text/CSV → Load**.
- Added the report title (`SkyRoutes Route & Aircraft Profit`) with the `🌐` globe icon (`Win + .`).
- Configured three KPI cards: `Revenue` (Sum), `Profit` (Sum), and `OccupancyPct` (Average), with readable callout colors and display units.
- Added a `RouteCode` slicer and kept selections cleared for the full-network view.
- Built two horizontal bar charts: **Profit by Route** (`RouteCode`, `Profit`) and **Profit by Aircraft** (`AircraftType`, `Profit`).
- Saved `SkyRoutes_Dashboard.pbix` (`Ctrl + S`) and captured `dashboard.png`.

## 📁 Files in This Repository
- `SkyRoutesAnalysis.py` — Cleaning script, profit/occupancy checks, and Matplotlib chart exports.
- `skyroutes_clean.csv` — Cleaned flight dataset.
- `route_profit.png` — Static profit-by-route chart.
- `aircraft_profit.png` — Static profit-by-aircraft chart.
- `SkyRoutes_Dashboard.pbix` — Interactive Power BI report.
- `dashboard.png` — Final Power BI dashboard screenshot.
- `README.md` — Project documentation.

