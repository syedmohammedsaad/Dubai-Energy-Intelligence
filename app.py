import requests
import pandas as pd
import plotly.express as px
import streamlit as st
from datetime import datetime,timezone

st.set_page_config(page_title="Dubai Energy Intelligence",page_icon="⚡",layout="wide")
st.markdown("<div style='padding:22px 26px;border-radius:18px;background:linear-gradient(110deg,#052e2b,#0f766e);color:white'><div style='font-size:13px;letter-spacing:2px'>UAE ENERGY & SUSTAINABILITY</div><h1 style='margin:6px 0;color:white'>Energy Intelligence</h1><div>Official statistics · Energy transition · Evidence-led planning</div></div>",unsafe_allow_html=True)
st.caption("Government-published energy statistics only. No fabricated building-meter records.")
SOURCE="https://uaestat.fcsc.gov.ae/en"
# SDMX dataflows are selected explicitly so users can trace the exact official series.
FLOW_OPTIONS={
 "Electricity consumption (DF_CE)":"DF_CE",
 "Electricity generation by entity and fuel (DF_ELECTR_CON)":"DF_ELECTR_CON",
 "Renewable energy":"DF_RENEWABLE",
}
flow_label=st.selectbox("Official statistical series",list(FLOW_OPTIONS))
flow=FLOW_OPTIONS[flow_label]
st.info("The UAE.Stat catalogue includes electricity and renewable-energy statistics. Dataflow dimensions and coverage differ; this view shows only observations returned by the selected official series.")
@st.cache_data(ttl=3600,show_spinner="Loading official FCSC observations…")
def fetch(flow):
    # FCSC SDMX REST dataflow endpoint. Structure is retrieved first to expose dimensions and codes.
    base=f"https://releaseeuaestat.fcsc.gov.ae/rest/data/FCSA,{flow},5.3.0"
    r=requests.get(base,params={"startPeriod":"2007","dimensionAtObservation":"AllDimensions"},headers={"Accept":"application/vnd.sdmx.data+json;version=2.0.0, application/json"},timeout=45)
    r.raise_for_status()
    return r.json(),datetime.now(timezone.utc).isoformat()
try:
    payload,refreshed=fetch(flow)
    st.success(f"Official API response retrieved · {refreshed}")
    st.caption(f"Source: FCSC / UAE.Stat · Dataflow {flow}")
    with st.expander("Inspect source response and metadata"):
        st.json(payload)
    st.warning("This dataflow may require dimension filters or a version adjustment depending on the current UAE.Stat catalogue. If the API returns a structure error, use the official explorer link below to select the series and inspect its SDMX query.")
except Exception as e:
    st.error(f"Could not retrieve this dataflow automatically: {e}")
    st.markdown(f"[Open official UAE.Stat energy catalogue]({SOURCE})")
st.markdown("---")
st.subheader("How this project treats energy evidence")
st.markdown("""
- **Measured statistics:** show only values returned by the official FCSC source.
- **Geography:** do not label UAE-wide or emirate-level figures as Dubai building consumption.
- **Units:** preserve the source unit; do not combine unlike units.
- **Emissions:** no carbon estimate is presented unless an official, documented conversion factor is added with its source and year.
- **Forecasts:** not shown until sufficient validated historical observations and a documented modelling baseline are available.
""")
st.markdown(f"[Open UAE.Stat]({SOURCE}) · [Open Data.Dubai](https://data.dubai/)")
