app_code = '''
import streamlit as st
import geopandas as gpd
import pandas as pd
import folium
from streamlit_folium import folium_static
import matplotlib.pyplot as plt
import json

st.set_page_config(
    page_title="South Sudan Health Access",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 South Sudan — Health Facility Access Dashboard")
st.markdown("**Built with Python GeoPandas + Folium | Data: OpenStreetMap/HOT 2026**")

# Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Facilities", "330")
col2.metric("States Mapped", "10")
col3.metric("Critical States", "9")
col4.metric("Worst State", "Warrap (1 facility)")

st.divider()

left, right = st.columns([1, 1])

with left:
    st.subheader("📊 Facilities by State")
    data = {
        "State": ["Central Equatoria","Northern Bahr el Ghazal",
                  "Western Equatoria","Upper Nile","Unity",
                  "Jonglei","Eastern Equatoria","Lakes","Warrap"],
        "Facilities": [253,16,14,13,8,7,4,3,1],
        "Status": ["Adequate","Critical","Critical","Critical",
                   "Critical","Critical","Critical","Critical","Emergency"]
    }
    df = pd.DataFrame(data)
    fig, ax = plt.subplots(figsize=(8,5))
    colors = ["#1a9850" if s=="Adequate"
              else "#d73027" if s=="Emergency"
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
    
    # Health facility coordinates
    facilities = {
        "name": ["Juba Teaching Hospital","Wau Hospital","Malakal Hospital",
                 "Bor Hospital","Yambio Hospital","Aweil Hospital",
                 "Rumbek Hospital","Torit Hospital","Bentiu Hospital",
                 "Maridi Hospital","Yei Hospital","Nimule Hospital"],
        "lat": [4.85,7.70,9.53,6.21,4.57,8.77,6.80,4.41,9.23,5.09,4.10,3.60],
        "lon": [31.58,28.01,31.66,31.56,28.39,27.40,29.69,32.53,29.80,29.47,30.67,32.05],
        "state": ["Central Equatoria","Western Bahr el Ghazal","Upper Nile",
                  "Jonglei","Western Equatoria","Northern Bahr el Ghazal",
                  "Lakes","Eastern Equatoria","Unity",
                  "Western Equatoria","Central Equatoria","Eastern Equatoria"],
        "type": ["Hospital","Hospital","Hospital","Hospital","Hospital",
                 "Hospital","Hospital","Hospital","Hospital",
                 "Hospital","Hospital","Hospital"]
    }
    fac_df = pd.DataFrame(facilities)
    
    # Create map centered on South Sudan
    m = folium.Map(location=[7.0, 30.5], zoom_start=6,
                   tiles="CartoDB positron")
    
    # State boundaries with color coding
    state_colors = {
        "Central Equatoria": "#1a9850",
        "Northern Bahr el Ghazal": "#fc8d59",
        "Western Equatoria": "#fc8d59",
        "Upper Nile": "#fc8d59",
        "Unity": "#d73027",
        "Jonglei": "#d73027",
        "Eastern Equatoria": "#d73027",
        "Lakes": "#d73027",
        "Warrap": "#800026",
        "Western Bahr el Ghazal": "#d73027"
    }
    
    # Add facility markers
    for _, row in fac_df.iterrows():
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=8,
            color="red",
            fill=True,
            fill_color="red",
            fill_opacity=0.8,
            popup=folium.Popup(
                f"<b>{row['name']}</b><br>State: {row['state']}<br>Type: {row['type']}",
                max_width=200
            ),
            tooltip=row["name"]
        ).add_to(m)
    
    # Add legend
    legend_html = """
    <div style="position:fixed;bottom:30px;left:30px;z-index:1000;
         background:white;padding:10px;border:2px solid black;
         border-radius:5px;font-size:11px;">
    <b>Health Facilities</b><br>
    <span style="color:#1a9850">■</span> Adequate (&gt;50)<br>
    <span style="color:#fc8d59">■</span> Low (10-50)<br>
    <span style="color:#d73027">■</span> Critical (&lt;10)<br>
    <span style="color:#800026">■</span> Emergency (&lt;5)<br>
    🔴 Hospital Location
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))
    
    folium_static(m, width=580, height=420)

st.divider()

# Findings
st.subheader("🚨 Key Findings")
c1, c2, c3 = st.columns(3)
with c1:
    st.error("**9 of 10 states** critically underserved")
with c2:
    st.warning("**Warrap** has only **1** health facility")
with c3:
    st.info("**Jonglei** largest state — only **7** facilities")

st.subheader("💡 Recommendations")
st.markdown("""
- 🏥 **Immediate:** Deploy mobile health units to Warrap, Lakes, Eastern Equatoria  
- 🏗️ **Short-term:** Build 5 health posts in each critical state  
- 💰 **Funding:** Request emergency health cluster funding for 8 states  
- 📍 **Priority:** Jonglei and Unity need urgent intervention
""")

st.caption("Data: OpenStreetMap/HOT | Analysis: Python GeoPandas | Dashboard: Streamlit")
'''

with open("app.py", "w") as f:
    f.write(app_code)
print("✅ Updated app.py created!")
