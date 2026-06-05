app_code = '''
import streamlit as st
import geopandas as gpd
import pandas as pd
import folium
from streamlit_folium import folium_static
import matplotlib.pyplot as plt
import zipfile
import os

st.set_page_config(
    page_title="South Sudan Health Access",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 South Sudan — Health Facility Access Dashboard")
st.markdown("**Built with Python GeoPandas + Folium | Data: OpenStreetMap/HOT 2026**")

# Load data
@st.cache_data
def load_data():
    # Extract and load health facilities
    if not os.path.exists("health_facilities"):
        with zipfile.ZipFile("hotosm_ssd_health_facilities_osm_shp.zip","r") as z:
            z.extractall("health_facilities")
    health = gpd.read_file("health_facilities/health_facilities_points.shp")
    health = health.to_crs("EPSG:4326")
    return health

health = load_data()

# Metrics row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Facilities", len(health))
col2.metric("States Mapped", "10")
col3.metric("Critical States", "9")
col4.metric("Worst State", "Warrap (1)")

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
    st.subheader(f"🗺️ All {len(health)} Health Facilities")
    
    m = folium.Map(location=[7.0, 30.5], zoom_start=6,
                   tiles="CartoDB positron")
    
    # Add ALL real facility points
    for idx, row in health.iterrows():
        if row.geometry is not None:
            # Get facility name and type
            name = str(row.get("name","Health Facility"))
            amenity = str(row.get("amenity","facility"))
            
            # Color by type
            color = "red" if amenity == "hospital" else \
                    "orange" if amenity == "clinic" else \
                    "blue" if amenity == "pharmacy" else "green"
            
            folium.CircleMarker(
                location=[row.geometry.y, row.geometry.x],
                radius=5,
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=0.8,
                popup=folium.Popup(
                    f"<b>{name}</b><br>Type: {amenity}",
                    max_width=200
                ),
                tooltip=name
            ).add_to(m)
    
    # Legend
    legend_html = """
    <div style="position:fixed;bottom:30px;left:30px;z-index:1000;
         background:white;padding:10px;border:2px solid black;
         border-radius:5px;font-size:11px;">
    <b>Facility Type</b><br>
    <span style="color:red">●</span> Hospital<br>
    <span style="color:orange">●</span> Clinic<br>
    <span style="color:blue">●</span> Pharmacy<br>
    <span style="color:green">●</span> Other
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))
    folium_static(m, width=580, height=450)

st.divider()

# Filter by facility type
st.subheader("🔍 Explore Facilities")
if "amenity" in health.columns:
    facility_types = ["All"] + sorted(health["amenity"].dropna().unique().tolist())
    selected = st.selectbox("Filter by facility type:", facility_types)
    
    if selected != "All":
        filtered = health[health["amenity"] == selected]
    else:
        filtered = health
    
    st.dataframe(
        filtered[["name","amenity"]].fillna("Unknown").reset_index(drop=True),
        use_container_width=True
    )

st.divider()

# Key findings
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
print("✅ Updated app.py ready!")
