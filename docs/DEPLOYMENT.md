# Deployment

## Streamlit Community Cloud
1. Sign in at https://share.streamlit.io/ using GitHub.
2. Select this repository, branch `main`, and `app.py`.
3. Deploy. No secrets are required.
4. Upload a real FCSC/UAE.Stat energy CSV/XLSX export.

## Local
`pip install -r requirements.txt` then `streamlit run app.py`.

## Data validation
Check source publisher, series ID, geography, unit, period and export date before presenting results. Do not relabel UAE-level statistics as Dubai building-level energy consumption.
