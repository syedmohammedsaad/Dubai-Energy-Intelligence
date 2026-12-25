import pandas as pd

def read_energy_file(uploaded_file):
    name=uploaded_file.name.lower()
    if name.endswith(".csv"):
        frame=pd.read_csv(uploaded_file)
    elif name.endswith((".xlsx",".xls")):
        frame=pd.read_excel(uploaded_file)
    else:
        raise ValueError("Upload a CSV or Excel export from UAE.Stat.")
    if frame.empty:
        raise ValueError("The uploaded source file contains no rows.")
    frame.columns=[str(c).strip() for c in frame.columns]
    return frame

def parse_period(series):
    raw=series.astype(str).str.strip()
    parsed=pd.to_datetime(raw,errors="coerce")
    missing=parsed.isna()
    if missing.any():
        year_month=pd.to_datetime(raw[missing],format="%Y-%m",errors="coerce")
        parsed.loc[missing]=year_month
    missing=parsed.isna()
    if missing.any():
        year_only=pd.to_datetime(raw[missing],format="%Y",errors="coerce")
        parsed.loc[missing]=year_only
    return parsed

def prepare_energy_observations(raw,period_col,value_col):
    if period_col not in raw or value_col not in raw:
        raise ValueError("Choose valid time-period and observation-value columns.")
    frame=raw.copy()
    frame["period"]=parse_period(frame[period_col])
    frame["value"]=pd.to_numeric(frame[value_col].astype(str).str.replace(",","",regex=False),errors="coerce")
    frame=frame.dropna(subset=["period","value"]).copy()
    if frame.empty:
        raise ValueError("No valid time-period and numeric observation pairs were found.")
    return frame
