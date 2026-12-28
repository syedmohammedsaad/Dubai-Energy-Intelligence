# Dubai Energy Intelligence
### UAE energy transition & electricity analytics | Official measured statistics

An analyst-facing dashboard for exploring published UAE government electricity and renewable-energy statistics from genuine FCSC / UAE.Stat exports.

> **Bundled data:** The dashboard opens with verified source-derived FCSC/UAE.Stat extracts. The consumption view contains national UAE sector observations for 2012–2023; the generation view contains national fuel observations for 2021–2023. Both use GWh. No fabricated meter readings or emissions estimates are added.

## Live deployment
[Open Dubai Energy Intelligence](https://dubai-energy-intelligence-zve3fdki6whbjgkfstlbci.streamlit.app/)

## Questions it supports
- How do published electricity and generation indicators change over time?
- How do official series compare across available geographies and categories?
- What are the unit, period and coverage of the selected source series?

## Official sources
- [UAE.Stat](https://uaestat.fcsc.gov.ae/en)
- [FCSC electricity statistical explorer](https://uaestat.fcsc.gov.ae/?fc=FCSC+-+Statistical+Hierarchy&fs%5B0%5D=FCSC+-+Statistical+Hierarchy%2C0%7CElectricity%23ENG_EL%23&lc=en)
- [Data.Dubai](https://data.dubai/)
- Example catalogue dataflows shown in the app: `DF_CE` (Consumed Electricity) and `DF_ELECTR_CON` (Electricity Generation). Confirm current availability, unit, geography and coverage in UAE.Stat before exporting.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Input
Upload a real official UAE.Stat CSV/XLSX export. Map the time period and observation value, then optionally map category, geography and unit. The app does not combine unlike units or infer missing values.

## Data visualisation preview

![Dubai-Energy-Intelligence source-data visualisation](assets/dashboard-preview.svg)

> Static chart preview generated from the bundled repository CSV data. Open the live Streamlit dashboard above for the interactive version.

## Deployment
- Entrypoint: `app.py` · Branch: `main` · Dependencies: `requirements.txt`.
- [Streamlit Community Cloud](https://share.streamlit.io/).

## Scope boundaries
This is a UAE public-statistics analytics product, not a DEWA customer portal or building-energy management system. It does not provide building smart-meter readings, leak detection, tenant bills or carbon emissions unless suitable source data and emissions factors are separately supplied.

## Stack
Python · Streamlit · Pandas · Plotly · OpenPyXL
