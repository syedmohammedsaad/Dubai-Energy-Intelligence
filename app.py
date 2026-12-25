import pandas as pd
import plotly.express as px
import streamlit as st
from data_utils import read_energy_file, prepare_energy_observations

st.set_page_config(page_title="Dubai Energy Intelligence",page_icon="⚡",layout="wide")
st.markdown("<div style='padding:22px 26px;border-radius:18px;background:linear-gradient(110deg,#052e2b,#0f766e);color:white'><div style='font-size:13px;letter-spacing:2px'>UAE ENERGY & SUSTAINABILITY</div><h1 style='margin:6px 0;color:white'>Energy Intelligence</h1><div>Official statistics · Energy transition · Evidence-led planning</div></div>",unsafe_allow_html=True)
st.caption("FCSC / UAE.Stat energy statistics · Source-preserving analysis · No synthetic meter readings")
st.markdown("[Open UAE.Stat energy catalogue](https://uaestat.fcsc.gov.ae/en) · [Open Data.Dubai](https://data.dubai/)")
st.subheader("1 · Obtain the official source extract")
st.write("Select one indicator or a set of comparable series in UAE.Stat, set the geography and dimensions, and export the table. Upload the official CSV/XLSX below. Keep the original source unit and dataflow metadata.")
uploaded=st.file_uploader("Upload an official UAE.Stat energy export",type=["csv","xlsx"])
if uploaded is None:
    st.info("No dataset is bundled. Upload an official FCSC/UAE.Stat extract to activate the analysis.")
    st.markdown("**Examples to look for in the official catalogue:** electricity consumption by emirate/final consumer, electricity generation by entity/fuel type, and published renewable-energy indicators. Confirm the actual series identifier, unit, geography and period in the portal before export.")
    st.stop()
try:
    raw=read_energy_file(uploaded)
except Exception as exc:
    st.error(f"Could not read uploaded source: {exc}")
    st.stop()
st.success(f"Loaded {len(raw):,} source rows and {len(raw.columns)} columns.")
cols=list(raw.columns)
def guess(keys):
    for col in cols:
        norm=col.lower().replace("_"," ").strip()
        if any(k in norm for k in keys): return col
    return "—"
def idx(col): return cols.index(col)+1 if col in cols else 0

st.subheader("2 · Map source fields")
a,b,c=st.columns(3)
with a: period_col=st.selectbox("Time period",["—"]+cols,index=idx(guess(["time period","period","year","month"])))
with b: value_col=st.selectbox("Observation value",["—"]+cols,index=idx(guess(["obs value","observation value","value","consumption","generation"])))
with c: category_col=st.selectbox("Series / sector / fuel (optional)",["—"]+cols,index=idx(guess(["sector","fuel","entity","measure","indicator"])))
d,e=st.columns(2)
with d: geography_col=st.selectbox("Geography (optional)",["—"]+cols,index=idx(guess(["reference area","geography","emirate","area"])))
with e: unit_col=st.selectbox("Unit (recommended)",["—"]+cols,index=idx(guess(["unit","measure unit"])))
if period_col=="—" or value_col=="—":
    st.warning("Select time-period and observation-value columns to continue.")
    st.stop()
try:
    df=prepare_energy_observations(raw,period_col,value_col)
except Exception as exc:
    st.error(str(exc))
    st.stop()

# Unit and geography filters are applied before charts to prevent unlike measures being combined.
if unit_col!="—":
    unit_values=sorted(df[unit_col].dropna().astype(str).unique())
    selected_units=st.multiselect("Select comparable unit(s)",unit_values,default=unit_values[:1])
    if selected_units: df=df[df[unit_col].astype(str).isin(selected_units)]
    if len(selected_units)>1:
        st.warning("Multiple units are selected. Compare these only if the source metadata confirms they are directly comparable.")
if category_col!="—":
    values=sorted(df[category_col].dropna().astype(str).unique())
    chosen=st.multiselect("Filter series / sector / fuel",values,default=values[:min(6,len(values))])
    if chosen: df=df[df[category_col].astype(str).isin(chosen)]
if geography_col!="—":
    values=sorted(df[geography_col].dropna().astype(str).unique())
    chosen_geo=st.multiselect("Filter geography",values,default=values[:min(8,len(values))])
    if chosen_geo: df=df[df[geography_col].astype(str).isin(chosen_geo)]
if df.empty:
    st.warning("No rows match the selected filters.")
    st.stop()

k1,k2,k3=st.columns(3)
k1.metric("Observations",f"{len(df):,}")
k2.metric("Latest period",str(df.period.max().date()))
k3.metric("Distinct series",df[category_col].nunique() if category_col!="—" else "Not mapped")
if unit_col!="—":
    shown_units=", ".join(df[unit_col].dropna().astype(str).unique()[:6])
    st.caption(f"Selected source unit(s): {shown_units}. Values are not converted.")
st.subheader("3 · Official energy indicator trend")
if category_col!="—":
    fig=px.line(df.sort_values("period"),x="period",y="value",color=category_col,markers=True,labels={"period":"Period","value":"Source observation"})
else:
    fig=px.line(df.sort_values("period"),x="period",y="value",markers=True,labels={"period":"Period","value":"Source observation"})
st.plotly_chart(fig,use_container_width=True)
if geography_col!="—" and df[geography_col].nunique()>1:
    st.subheader("Geography comparison")
    geo=df.groupby(geography_col,as_index=False)["value"].mean()
    st.plotly_chart(px.bar(geo,x=geography_col,y="value",labels={"value":"Mean source observation"}),use_container_width=True)
st.subheader("Source data table")
st.dataframe(df,use_container_width=True,hide_index=True)
st.download_button("Download filtered official-data extract",df.to_csv(index=False).encode("utf-8"),"uae_energy_official_extract.csv","text/csv")
with st.expander("Data quality, interpretation and boundaries"):
    st.write({"source_file":uploaded.name,"rows_in_file":len(raw),"valid_observations":len(df),"period_start":str(df.period.min().date()),"period_end":str(df.period.max().date()),"period_column":period_col,"value_column":value_col,"unit_column":unit_col})
    st.markdown("- Retain source publisher, dataflow ID, unit, geography, period and download date when publishing results.\n- Do not interpret national/emirate-level statistics as one building's energy use.\n- Do not calculate emissions without a sourced, year-specific emissions factor.\n- Do not claim building-level anomaly detection or smart-meter forecasting from aggregate statistics.")
