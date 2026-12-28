from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dubai Energy Intelligence",page_icon="⚡",layout="wide", initial_sidebar_state="collapsed")
ROOT=Path(__file__).parent
DATA=ROOT/"data"
cons=pd.read_csv(DATA/"consumption_uae_sector.csv")
gen=pd.read_csv(DATA/"generation_uae_fuel.csv")
st.markdown("""
<style>
.block-container{padding:1.5rem clamp(1rem,3vw,2.5rem) 3rem;max-width:1500px}
@media(max-width:760px){.block-container{padding:1rem .85rem 2rem}.hero{padding:20px 18px!important}.hero h1{font-size:clamp(25px,7vw,34px)!important}.hero p{font-size:13px}div[data-testid="stMetric"]{padding:10px!important}div[data-testid="stMetricLabel"] p{font-size:12px!important}div[data-testid="stMetricValue"]{font-size:clamp(17px,4.5vw,25px)!important;white-space:normal!important;overflow-wrap:anywhere}section[data-testid="stSidebar"]{min-width:0!important}}
.hero{padding:28px 32px;border-radius:18px;background:linear-gradient(115deg,#062f2c,#0e766e);color:#fff;margin-bottom:18px}
.hero .eyebrow{font-size:11px;letter-spacing:2px;color:#a7f3d0;font-weight:700}
.hero h1{font-size:38px;margin:6px 0;color:#fff}
.hero p{margin:0;color:#dcfce7}
div[data-testid="stMetric"]{background:#0d2425;border:1px solid #235253;padding:16px;border-radius:14px}
</style>
<div class="hero"><div class="eyebrow">UAE ENERGY & ELECTRICITY STATISTICS · FCSC</div><h1>Energy Intelligence</h1><p>Consumption patterns · Generation mix · Public-statistics explorer</p></div>
""",unsafe_allow_html=True)
st.caption("Source: Federal Competitiveness and Statistics Centre / UAE.Stat · Unit: GWh")
tab1,tab2=st.tabs(["Electricity consumption","Electricity generation"])
with tab1:
    st.subheader("UAE electricity consumption by final-consumer sector")
    years=sorted(cons.year.unique())
    selected_year=st.select_slider("Year",options=years,value=max(years))
    view=cons[cons.year.eq(selected_year)].copy()
    total=view.value_gwh.sum()
    k1,k2=st.columns(2)\nk3=st.columns(1)[0]
    k1.metric("Year",str(selected_year))
    k2.metric("Sector observations",f"{len(view):,}")
    k3.metric("Sum of listed sectors",f"{total:,.1f} GWh")
    l,r=st.columns(2)
    with l:
        st.plotly_chart(px.bar(view.sort_values("value_gwh",ascending=False),x="sector",y="value_gwh",labels={"sector":"Final-consumer sector","value_gwh":"Consumption (GWh)"}),use_container_width=True)
    with r:
        st.plotly_chart(px.pie(view,names="sector",values="value_gwh",hole=.58),use_container_width=True)
    trend=cons.pivot(index="year",columns="sector",values="value_gwh").reset_index()
    st.subheader("Sector trends over time")
    st.plotly_chart(px.line(trend,x="year",y=[c for c in trend.columns if c!="year"],markers=True,labels={"year":"Year","value":"Consumption (GWh)","variable":"Sector"}),use_container_width=True)
    st.caption("National UAE reference-area records only. The bundled sector view covers 2012–2023; the original export also contains earlier years.")
with tab2:
    st.subheader("UAE electricity generation by fuel")
    total=gen[gen.fuel.eq("Total")].sort_values("year")
    fuels=gen[~gen.fuel.eq("Total")]
    latest=int(gen.year.max())
    k1,k2=st.columns(2)\n    k3=st.columns(1)[0]
    latest_total=float(total.loc[total.year.eq(latest),"value_gwh"].iloc[0])
    k1.metric("Latest year",str(latest))
    k2.metric("Reported generation",f"{latest_total:,.1f} GWh")
    k3.metric("Years available",f"{gen.year.nunique()}")
    st.plotly_chart(px.line(total,x="year",y="value_gwh",markers=True,labels={"year":"Year","value_gwh":"Generation (GWh)"}),use_container_width=True)
    st.subheader("Generation mix by fuel")
    st.plotly_chart(px.bar(fuels,x="year",y="value_gwh",color="fuel",barmode="stack",labels={"year":"Year","value_gwh":"Generation (GWh)","fuel":"Fuel"}),use_container_width=True)
    st.dataframe(gen,use_container_width=True,hide_index=True)
    st.caption("National UAE series only; 2021–2023. Source dataflow DF_ELECTR_CON, measure code FEC, unit GWh.")
with st.expander("Source coverage and interpretation"):
    st.markdown("""
    - Publisher: Federal Competitiveness and Statistics Centre (FCSC), UAE.
    - Consumption: DF_CE, Consumed Electricity by Emirate and Final Consumer; national UAE reference area; annual; GWh; 2012–2023 bundled sector view.
    - Generation: DF_ELECTR_CON, Electricity Generation by Entity and Type Fuel; measure code FEC; national UAE reference area; annual; GWh; 2021–2023.
    - National totals and component series are shown separately to avoid summing a total together with its components.
    - These are national public statistics, not building-level or smart-meter readings.
    - No emissions are calculated because no verified year-specific emissions factor is included.
    """)
st.caption("Built with Python · Pandas · Plotly · Streamlit")
