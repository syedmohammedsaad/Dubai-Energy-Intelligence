# Dubai Energy Intelligence
### UAE energy transition & electricity analytics | Official measured statistics

A sustainability and energy-market intelligence dashboard using published UAE government electricity and renewable-energy statistics. It focuses on credible national/emirate-level trends rather than pretending to have access to private building smart meters.

> **Data integrity:** The dashboard retrieves official FCSC/UAE.Stat electricity series through the SDMX API where available. It does not generate building meter readings, water consumption or emissions estimates from invented records. The dashboard clearly labels the geographic and sector coverage provided by each selected series.

## Questions it supports
- How is published electricity consumption changing over time?
- How do generation, consumption and renewable-energy indicators evolve?
- Which official series show the strongest change?
- What does the published evidence imply for energy planning and sustainability reporting?

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
Internet access is required for official-data retrieval.

## Official sources
- UAE.Stat: https://uaestat.fcsc.gov.ae/en
- FCSC electricity statistical explorer: https://uaestat.fcsc.gov.ae/?fc=FCSC+-+Statistical+Hierarchy&fs%5B0%5D=FCSC+-+Statistical+Hierarchy%2C0%7CElectricity%23ENG_EL%23&lc=en
- Data.Dubai: https://data.dubai/
- The FCSC catalogue lists electricity, renewable energy, oil and gas and environmental series. Exact geography, unit and time coverage vary by dataflow and are displayed in the source metadata.

## Important scope boundary
This is a UAE public-statistics analytics product, not a DEWA customer portal or building-energy management system. It does not claim to detect individual-building leaks, estimate tenant bills, or train building-level demand models unless suitable real building-meter data is separately obtained and explicitly loaded.

## Dashboard preview

![DUBAI ENERGY INTELLIGENCE interface preview](assets/dashboard-preview.svg)

> This is an illustrative interface preview, not a screenshot of a running deployment. Charts and metrics populate only after the app connects to or receives the official source data.

## Deployment

- **Target Streamlit URL:** [https://dubai-energy-intelligence.streamlit.app](https://dubai-energy-intelligence.streamlit.app) — reserved as the intended public URL; it is **not live until Community Cloud deployment is completed**.
- **Deploy from GitHub:** [Open Streamlit Community Cloud](https://share.streamlit.io/).
- Entrypoint: `app.py` · Branch: `main` · Dependencies: `requirements.txt`.
- Step-by-step instructions: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Stack
Python · Streamlit · Pandas · Plotly · Requests · SDMX

## Business value
Demonstrates energy-sector KPI design, official-data integration, time-series analysis, sustainability reporting literacy and transparent communication of data coverage.
