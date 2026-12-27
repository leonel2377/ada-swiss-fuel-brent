"""Stage 1: download the public series into data/.

Brent crude, USD per barrel, daily:  FRED series DCOILBRENTEU
Exchange rate, CHF per 1 USD, daily: FRED series DEXSZUS
Geopolitical risk, monthly: Caldara and Iacoviello, recent GPR index
  https://www.matteoiacoviello.com/gpr.htm  (file data_gpr_export.xls)
(The Swiss fuel price indices come from the UST/BFS workbook already stored in data/.)
Run from the repository root:  python code/01_get_data.py
"""
import urllib.request
from pathlib import Path
import pandas as pd

BASE = "https://fred.stlouisfed.org/graph/fredgraph.csv?id="
SERIES = {"brent_usd_daily.csv": "DCOILBRENTEU", "chf_per_usd_daily.csv": "DEXSZUS"}
GPR_URL = "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.xls"
DATA = Path(__file__).resolve().parent.parent / "data"

for filename, series_id in SERIES.items():
    df = pd.read_csv(BASE + series_id)
    df.to_csv(DATA / filename, index=False)
    print(f"{series_id}: {df.shape[0]} rows, {df.iloc[0, 0]} to {df.iloc[-1, 0]} -> data/{filename}")

gpr_path = DATA / "gpr_monthly.xls"
urllib.request.urlretrieve(GPR_URL, gpr_path)
gpr = pd.read_excel(gpr_path)
print(
    f"GPR: {gpr.shape[0]} rows, {pd.to_datetime(gpr['month'].iloc[0]).date()} "
    f"to {pd.to_datetime(gpr['month'].iloc[-1]).date()} -> data/gpr_monthly.xls"
)
