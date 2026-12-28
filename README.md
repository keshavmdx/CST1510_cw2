# CST1510 Data App

**What it does:** a Streamlit web app where you register, log in, then search, chart and change COVID-19 data by country (from https://disease.sh).

```
keshavmain.py            home page: log in and register
pages/                   1_Data.py  2_Dashboard.py  3_Manage.py
app_model/               db, schema, users, records, session, country_data
fetch_data.py            gets data from the API and cleans it
load_data.py             loads the CSV into SQLite
auth.py                  Week 9 terminal login
tests/test_app.py        automated tests
DATA/raw.csv             the data set
```

---

## Install

```
pip install -r requirements.txt
```

## Run

| Step | Command |
|---|---|
| 1 (optional, fresh data) | `python fetch_data.py` |
| 2 (needed, builds the database) | `python load_data.py` |
| 3 | `streamlit run keshavmain.py` |

Running step 2 again replaces the records, so changes made in the app are lost.

## Test

```
python -m pytest -v
```
