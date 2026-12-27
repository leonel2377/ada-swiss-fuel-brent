"""Functions used in more than one stage (written with AI assistance, see the paper appendix)."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent  # repository root, whatever the working directory
DATA = ROOT / "data"
FIGURES = ROOT / "figures"

SEED = 42  # fixed random seed for every stage

# Fuel items in sheet INDEX_m of the UST (BFS) workbook, identified by their PosNo code:
# 7111 = Diesel, 7110 = Benzin, 7105 = all fuels, 100 = Total CPI (code 100_100).
UST_POSNO = {"diesel": 7111, "petrol": 7110, "fuels_total": 7105, "cpi_total": 100}


def load_ust_fuel(path):
    """Read the monthly index series (Dec 2020 = 100) from the UST consumer-price workbook."""
    raw = pd.read_excel(path, sheet_name="INDEX_m", header=None)
    header = raw.iloc[3]
    date_cols = [c for c in raw.columns if hasattr(header[c], "year")]
    dates = pd.to_datetime([header[c] for c in date_cols])
    out = {}
    for name, posno in UST_POSNO.items():
        row = raw[raw[0].astype(str) == f"100_{posno}"]  # code column, e.g. "100_7111"
        if len(row) == 0:
            raise ValueError(f"no row found for {name} (code 100_{posno})")
        vals = row[date_cols].apply(pd.to_numeric, errors="coerce")
        # the Total row also appears again in the special-groupings block: accept it only if identical
        if len(row) > 1 and not vals.nunique(dropna=False).eq(1).all():
            raise ValueError(f"rows for {name} differ")
        out[name] = vals.iloc[0].values
    df = pd.DataFrame(out, index=dates)
    df.index.name = "month"
    return df


def to_monthly_mean(s):
    """Average a daily series by calendar month, labelled by the first day of the month."""
    return s.resample("MS").mean()


# Recent GPR index of Caldara and Iacoviello (AER 2022). GPR / GPRT / GPRA are scaled
# so that 1985–2019 = 100. GPRC_CHE is the Switzerland-specific index (article share).
GPR_COLUMNS = {
    "GPR": "gpr",
    "GPRT": "gpr_threats",
    "GPRA": "gpr_acts",
    "GPRC_CHE": "gpr_che",
}


def load_gpr(path):
    """Read the monthly geopolitical-risk workbook and keep the series used later."""
    raw = pd.read_excel(path, header=0)
    raw["month"] = pd.to_datetime(raw["month"])
    df = raw.set_index("month")[list(GPR_COLUMNS)].rename(columns=GPR_COLUMNS)
    df = df.apply(pd.to_numeric, errors="coerce")
    df.index.name = "month"
    return df.sort_index()


def load_clean_monthly():
    """Monthly file written by 02_clean.ipynb."""
    df = pd.read_csv(DATA / "clean_monthly.csv", parse_dates=[0], index_col=0)
    df.index.name = "month"
    return df


def petrol_diesel_sample(df):
    """Months where petrol, diesel and Brent in francs all exist (from January 2006)."""
    cols = [
        "petrol",
        "diesel",
        "log_petrol",
        "log_diesel",
        "log_brent_chf",
        "log_brent_usd",
        "log_chf_per_usd",
        "dlog_petrol",
        "dlog_diesel",
        "dlog_brent_chf",
        "dlog_brent_usd",
        "dlog_chf_per_usd",
        "log_gpr",
        "log_gpr_che",
        "dlog_gpr",
        "dlog_gpr_che",
    ]
    out = df.loc["2005-12-01":, cols].dropna()
    return out


def adf_row(s, label, maxlag=12):
    """One Augmented Dickey–Fuller test; lag length by AIC (statsmodels default)."""
    from statsmodels.tsa.stattools import adfuller

    x = s.dropna()
    stat, pvalue, lags, nobs, crit, _ = adfuller(x, maxlag=maxlag, autolag="AIC")
    return {
        "series": label,
        "n": int(nobs),
        "lags": int(lags),
        "adf": stat,
        "p_value": pvalue,
        "crit_5pct": crit["5%"],
        "stationary_5pct": pvalue < 0.05,
    }


def lag_frame(s, max_lag, include_zero=True):
    """Columns x_l0 (if included), x_l1, ..., x_l{max_lag}. Name taken from the series."""
    start = 0 if include_zero else 1
    name = s.name
    return pd.DataFrame(
        {f"{name}_l{i}": s.shift(i) for i in range(start, max_lag + 1)},
        index=s.index,
    )


def rmse(y, yhat):
    y, yhat = np.asarray(y, float), np.asarray(yhat, float)
    return float(np.sqrt(np.mean((y - yhat) ** 2)))


def mae(y, yhat):
    y, yhat = np.asarray(y, float), np.asarray(yhat, float)
    return float(np.mean(np.abs(y - yhat)))
