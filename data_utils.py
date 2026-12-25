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
    # format='mixed' handles year, year-month and full ISO dates in one column.
    parsed=pd.to_datetime(raw,errors="coerce",format="mixed")
    missing=parsed.isna()
    if missing.any():
        parsed.loc[missing]=pd.to_datetime(raw[missing],format="%Y",errors="coerce")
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
