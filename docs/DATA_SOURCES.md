# Data sources & lineage

## Official catalogues
- FCSC / UAE.Stat: https://uaestat.fcsc.gov.ae/en
- FCSC electricity statistics explorer: https://uaestat.fcsc.gov.ae/?fc=FCSC+-+Statistical+Hierarchy&fs%5B0%5D=FCSC+-+Statistical+Hierarchy%2C0%7CElectricity%23ENG_EL%23&lc=en
- Digital Dubai open data: https://data.dubai/

## Suggested public series
- Consumed Electricity by Emirate and Final Consumer (dataflow `DF_CE`).
- Electricity Generation by Entity and Type Fuel (dataflow `DF_ELECTR_CON`).
- Renewable energy indicators listed in the UAE.Stat energy catalogue.

## Import
Select the required official series, geography, period and dimensions in the portal, export CSV/XLSX, and upload to the application. Record the dataflow ID, geography, unit, period coverage and download date in any published analysis. The dashboard does not generate meter readings.

## Scope and interpretation
Aggregate UAE or emirate statistics are not individual-building data. The app does not estimate building bills, detect leaks, infer building occupancy or calculate emissions without an explicitly sourced emissions factor. Preserve source units and do not combine unlike series.
