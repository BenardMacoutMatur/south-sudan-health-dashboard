
import streamlit as st
import geopandas as gpd
import pandas as pd
import folium
from streamlit_folium import folium_static
import matplotlib.pyplot as plt

# Page config
st.set_page_config(
    page_title="South Sudan Health Access",
    page_icon="🏥",
    layout="wide"
)

# Header
st.title("🏥 South Sudan — Health Facility Access Dashboard")
st.markdown("**Built with Python GeoPandas + Folium | Data: OpenStreetMap/HOT 2026**")

# Metrics row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Facilities", "330")
col2.metric("States Mapped", "10")
col3.metric("Critical States", "9", "-90%")
col4.metric("Best Covered", "Central Equatoria", "253")

st.divider()

# Two columns layout
left, right = st.columns([1, 1])

with left:
    st.subheader("📊 Facilities by State")
    data = {
        "State": ["Central Equatoria", "Northern Bahr el Ghazal",
                  "Western Equatoria", "Upper Nile", "Unity",
                  "Jonglei", "Eastern Equatoria", "Lakes", "Warrap"],
        "Facilities": [253, 16, 14, 13, 8, 7, 4, 3, 1],
        "Status": ["Adequate","Critical","Critical","Critical",
                   "Critical","Critical","Critical","Critical","Emergency"]
    }
    df = pd.DataFrame(data)
    
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["#1a9850" if s == "Adequate" 
              else "#d73027" if s == "Emergency"
              else "#fc8d59" for s in df["Status"]]
    bars = ax.barh(df["State"], df["Facilities"], color=colors)
    for bar, val in zip(bars, df["Facilities"]):
        ax.text(bar.get_width()+1, bar.get_y()+bar.get_height()/2,
                str(val), va="center", fontweight="bold")
    ax.set_xlabel("Number of Facilities")
    ax.set_title("Health Facilities by State")
    plt.tight_layout()
    st.pyplot(fig)

with right:
    st.subheader("🗺️ Interactive Map")
    m = folium.Map(location=[7.0, 30.0], zoom_start=5,
                   tiles="CartoDB positron")
    
    # Color coding
    state_data = {
        "Central Equatoria": (253, "green"),
        "Northern Bahr el Ghazal": (16, "red"),
        "Western Equatoria": (14, "red"),
        "Upper Nile": (13, "red"),
        "Unity": (8, "red"),
        "Jonglei": (7, "red"),
        "Eastern Equatoria": (4, "red"),
        "Lakes": (3, "red"),
        "Warrap": (1, "darkred")
    }
    folium_static(m, width=500, height=400)

st.divider()

# Key findings
st.subheader("🚨 Key Findings")
col1, col2, col3 = st.columns(3)
with col1:
    st.error("**9 of 10 states** are critically underserved")
with col2:
    st.warning("**Warrap state** has only **1** health facility")
with col3:
    st.info("**Jonglei** — largest state — has only **7** facilities")

st.subheader("💡 Recommendations")
st.markdown("""
- 🏥 **Immediate:** Deploy mobile health units to Warrap, Lakes, Eastern Equatoria
- 🏗️ **Short-term:** Build 5 health posts in each critical state
- 💰 **Funding:** Request emergency health cluster funding for 8 states
- 📍 **Priority zones:** Jonglei and Unity need urgent intervention
""")

st.caption("Data: OpenStreetMap/HOT | Analysis: Python GeoPandas | Dashboard: Streamlit")
