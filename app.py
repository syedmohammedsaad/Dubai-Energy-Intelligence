import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dubai Energy Intelligence",page_icon="⚡",layout="wide")
st.markdown("<div style='padding:22px 26px;border-radius:18px;background:linear-gradient(110deg,#052e2b,#0f766e);color:white'><div style='font-size:13px;letter-spacing:2px'>UAE ENERGY & SUSTAINABILITY</div><h1 style='margin:6px 0;color:white'>Energy Intelligence</h1><div>Official statistics · Energy transition · Evidence-led planning</div></div>",unsafe_allow_html=True)
st.caption("Built for official FCSC / UAE.Stat energy statistics. No synthetic meter readings or invented consumption values.")
st.markdown("[Open UAE.Stat energy catalogue](https://uaestat.fcsc.gov.ae/?fc=FCSC+-+Statistical+Hierarchy&fs%5B0%5D=FCSC+-+Statistical+Hierarchy%2C0%7CElectricity%23ENG_EL%23&lc=en) · [Open Data.Dubai](https://data.dubai/)")
st.markdown("### 1 · Obtain the real source extract")
st.write("Select an electricity or renewable-energy series in UAE.Stat, choose the required geography and dimensions, then export the table. Upload that official CSV/XLSX below. This explicit import step avoids guessing an undocumented dataflow query or silently mixing different units and geographies.")
uploaded=st.file_uploader("Upload an official UAE.Stat energy export",type=["csv","xlsx"])
if uploaded is None:
    st.info("No dataset is bundled. Upload an official FCSC/UAE.Stat extract to activate the analysis.")
    st.markdown("""
**Recommended official series**
- Consumed Electricity by Emirate and Final Consumer (dataflow DF_CE).
- Electricity Generation by Entity and Type Fuel (DF_ELECTR_CON).
- Renewable energy series from the UAE.Stat Energy catalogue.

**Important:** the public catalogue includes UAE and emirate-level indicators. It does not automatically provide individual Dubai building meter readings.
""")
    st.stop()
try:
    raw=pd.read_csv(uploaded) if uploaded.name.lower().endswith(".csv") else pd.read_excel(uploaded)
except Exception as exc:
    st.error(f"Could not read the uploaded source file: {exc}"); st.stop()
raw.columns=[str(c).strip() for c in raw.columns]
st.success(f"Loaded {len(raw):,} source records and {len(raw.columns)} columns.")
st.subheader("2 · Map source fields")
cols=list(raw.columns)
def guess(keys):
    for c in cols:
        n=c.lower().replace("_"," ").strip()
        if any(k in n for k in keys): return c
    return "—"
a,b,c=st.columns(3)
with a: period=st.selectbox("Time period",["—"]+cols,index=(cols.index(guess(["time period","period","year","month"]))+1 if guess(["time period","period","year","month"]) in cols else 0))
with b: value=st.selectbox("Observation value",["—"]+cols,index=(cols.index(guess(["value","observation","consumption","generation"]))+1 if guess(["value","observation","consumption","generation"]) in cols else 0))
with c: category=st.selectbox("Series / sector / fuel (optional)",["—"]+cols,index=(cols.index(guess(["sector","fuel","entity","measure","indicator"]))+1 if guess(["sector","fuel","entity","measure","indicator"]) in cols else 0))
d,e=st.columns(2)
with d: geography=st.selectbox("Geography (optional)",["—"]+cols,index=(cols.index(guess(["reference area","geography","emirate","area"]))+1 if guess(["reference area","geography","emirate","area"]) in cols else 0))
with e: unit=st.selectbox("Unit (optional)",["—"]+cols,index=(cols.index(guess(["unit","measure unit"]))+1 if guess(["unit","measure unit"]) in cols else 0))
if period=="—" or value=="—":
    st.warning("Select the time-period and observation-value columns to continue."); st.stop()
df=raw.copy()
df["period"]=pd.to_datetime(df[period].astype(str),errors="coerce")
if df["period"].isna().all():
    df["period"]=pd.to_numeric(df[period],errors="coerce")
df["value"]=pd.to_numeric(df[value].astype(str).str.replace(",",""),errors="coerce")
df=df.dropna(subset=["period","value"])
if df.empty:
    st.error("No valid observations found. Review the field mapping and uploaded source."); st.stop()
if category!="—":
    opts=sorted(df[category].dropna().astype(str).unique())
    chosen=st.multiselect("Filter series / sector / fuel",opts,default=opts[:min(6,len(opts))])
    if chosen: df=df[df[category].astype(str).isin(chosen)]
if geography!="—":
    opts=sorted(df[geography].dropna().astype(str).unique())
    chosen_geo=st.multiselect("Filter geography",opts,default=opts[:min(8,len(opts))])
    if chosen_geo: df=df[df[geography].astype(str).isin(chosen_geo)]
if df.empty: st.warning("No rows match the filters.");st.stop()
k1,k2,k3=st.columns(3)
k1.metric("Observations",f"{len(df):,}")
k2.metric("Latest period",str(df["period"].max()))
k3.metric("Distinct series",df[category].nunique() if category!="—" else "Not mapped")
if unit!="—":
    units=", ".join(df[unit].dropna().astype(str).unique()[:5])
    st.caption(f"Source unit(s): {units}. Values are not converted or combined across unlike units.")
st.subheader("3 · Energy indicator trend")
if category!="—":
    fig=px.line(df.sort_values("period"),x="period",y="value",color=category,markers=True,labels={"period":"Period","value":"Source observation"})
else:
    fig=px.line(df.sort_values("period"),x="period",y="value",markers=True,labels={"period":"Period","value":"Source observation"})
st.plotly_chart(fig,use_container_width=True)
if geography!="—" and df[geography].nunique()>1:
    st.subheader("Geography comparison")
    st.plotly_chart(px.bar(df.groupby(geography,as_index=False)["value"].mean(),x=geography,y="value",labels={"value":"Mean source observation"}),use_container_width=True)
st.subheader("Source data table")
st.dataframe(df,use_container_width=True,hide_index=True)
st.download_button("Download filtered official-data extract",df.to_csv(index=False).encode(),"uae_energy_official_extract.csv","text/csv")
with st.expander("Data quality, interpretation & boundaries"):
    st.write({"source_file":uploaded.name,"rows_in_file":len(raw),"valid_observations":len(df),"period_start":str(df.period.min()),"period_end":str(df.period.max()),"missing_values_after_parse":int(df.value.isna().sum()),"mapped_unit_column":unit})
    st.markdown("""
- Attribute the original series to FCSC / UAE.Stat and retain its dataflow ID, geography, unit and download date when publishing results.
- Do not interpret national/emirate-level statistics as a particular building's energy use.
- Do not calculate carbon emissions without a sourced, year-specific emissions factor.
- Do not claim anomaly detection, leak detection or building-level forecasting from aggregate annual statistics.
""")
