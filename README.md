# Swiss fuel prices and Brent: pass-through and forecasting

Advanced Data Analytics, autumn 2026. How quickly do Swiss petrol and diesel prices follow Brent, does the
USD/CHF rate matter beyond converting Brent into francs, does the geopolitical risk index add anything once
Brent is included, and does a non-linear model forecast better than a linear distributed-lag regression?

## Install
    pip install -r requirements.txt

## Run, in this order (from the repository root)
1. `python code/01_get_data.py` downloads Brent and USD/CHF from FRED, and the geopolitical risk index, into `data/`.
2. `code/02_clean.ipynb` builds the monthly dataset `data/clean_monthly.csv`.
3. `code/03_model.ipynb` tests stationarity, fits a naive benchmark, a distributed-lag regression, and compares a random forest, a degree-2 polynomial and a Gaussian process on the same lags.
4. `code/04_figures.ipynb` writes the figures in `figures/` and the number tables in `paper/tables.tex`.

The paper is `paper/main.pdf` (source `paper/main.tex`, SIAM article class).
An Italian translation is `paper/main_it.pdf` (source `paper/main_it.tex`). The English PDF is the course submission.
A 15-minute script for the presentation is `presentation/script.md`. The recording itself has to be made by the author.

Every notebook runs top to bottom in a fresh kernel. Random seed: `helpers.SEED`.
On an Intel Core i7-7700HQ with 16 GB of memory and Python 3.11, the cleaning notebook takes about 7 seconds, the model notebook about 9 seconds, and the figure notebook about 5 seconds. The download depends on FRED and on the geopolitical-risk website. No GPU is required.

## Data
- Swiss consumer price index (petrol, diesel, all fuels, total), monthly, December 2020 = 100:
  Swiss Federal Statistical Office (BFS/UST), file `su-d-05_02_67.xlsx` in `data/`. Licence: OPEN-BY (free use, cite the source).
- Brent, dollars per barrel: U.S. Energy Information Administration spot price, FRED series DCOILBRENTEU,
  retrieved from FRED, Federal Reserve Bank of St. Louis (`https://fred.stlouisfed.org/series/DCOILBRENTEU`).
- Francs per US dollar: Board of Governors of the Federal Reserve System, H.10 noon buying rate, FRED series DEXSZUS
  (`https://fred.stlouisfed.org/series/DEXSZUS`). FRED's terms allow use with attribution to FRED and to the source agency.
  Both files in this repository were retrieved on 24 November 2026.
- Geopolitical risk, monthly: Caldara and Iacoviello (2022), "Measuring Geopolitical Risk", American Economic
  Review 112(4). File `data/gpr_monthly.xls`, downloaded from https://www.matteoiacoviello.com/gpr.htm
  (the script always takes the current file on that page). Recent GPR, threats and acts are indexed to
  1985–2019 = 100. `gpr_che` is the Switzerland-specific index. Cite the website and the download date.

## Tools used
The download script, the cleaning notebook and the helper that reads the UST workbook were written with Claude, in Cursor.
The geopolitical-risk merge, the model notebook, the figure notebook and the paper draft were written with Grok, in Cursor.
The same statement is in the appendix of the paper.
