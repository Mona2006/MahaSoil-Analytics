import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MahaSoil Analytics",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* GLOBAL TYPOGRAPHY */

html, body, [class*="css"], .stApp,
p, label, input, button, textarea,
[data-testid="stMarkdownContainer"],
[data-testid="stMetric"] {
    font-family: "Times New Roman", Times, serif !important;
}

/* MAIN BACKGROUND */

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #F5F5EF !important;
    color: #263B30 !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADINGS */

h1, h2, h3, h4 {
    font-family: "Times New Roman", Times, serif !important;
    color: #173F35 !important;
    font-weight: 700 !important;
}

/* BODY TEXT */

p, label, .stMarkdown {
    color: #40594A !important;
    font-size: 16px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #173F35 !important;
    border-right: 1px solid #315D4C;
}

[data-testid="stSidebar"] * {
    color: #F5F5EF !important;
    font-family: "Times New Roman", Times, serif !important;
}

[data-testid="stSidebar"] [aria-checked="true"] {
    background-color: #315D4C !important;
    border-radius: 8px;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #E1E7DD !important;
    border-radius: 12px !important;
    padding: 20px !important;
    box-shadow: 0 3px 12px rgba(23, 63, 53, 0.05);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #718074 !important;
    font-size: 15px !important;
}

[data-testid="stMetricValue"] {
    color: #173F35 !important;
    font-family: "Times New Roman", Times, serif !important;
    font-size: 30px !important;
    font-weight: bold !important;
}

/* SELECT BOXES */

.stSelectbox > div > div {
    background-color: #FFFFFF !important;
    border-radius: 8px !important;
    color: #173F35 !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #173F35 !important;
    -webkit-text-fill-color: #173F35 !important;
    font-family: "Times New Roman", Times, serif !important;
}

.stSelectbox input {
    color: #173F35 !important;
    -webkit-text-fill-color: #173F35 !important;
}

[data-baseweb="popover"] * {
    color: #173F35 !important;
    font-family: "Times New Roman", Times, serif !important;
}

/* DATA TABLES */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E1E7DD !important;
    border-radius: 10px !important;
}

/* BUTTONS */

.stButton button,
.stDownloadButton button {
    background-color: #315D4C !important;
    color: #FFFFFF !important;
    border: 1px solid #315D4C !important;
    border-radius: 8px !important;
    font-family: "Times New Roman", Times, serif !important;
    padding: 8px 18px !important;
}

.stButton button *,
.stDownloadButton button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-family: "Times New Roman", Times, serif !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #173F35 !important;
    border-color: #173F35 !important;
}

/* INFORMATION BOXES */

[data-testid="stAlert"] {
    border-radius: 10px !important;
}

/* DIVIDERS */

hr {
    border-color: #DCE4D9 !important;
}

/* FOOTER */

footer {
    visibility: hidden;
}

/* RESPONSIVE LAYOUT */

@media (max-width: 900px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. DATA LOADING FUNCTION
# ==========================================

def get_data(filename, folder=None):

    if folder is None:
        folder = OUTPUT_DIR

    file_path = folder / filename

    if file_path.exists():
        try:
            return pd.read_csv(file_path)
        except Exception as error:
            st.error(f"Unable to read {filename}: {error}")
            return pd.DataFrame()

    st.warning(f"File not found: {file_path}")
    return pd.DataFrame()


# ==========================================
# 5. LOAD PROJECT DATASETS
# ==========================================

village_data = get_data(
    "village_micronutrient_analysis.csv",
    OUTPUT_DIR
)

hotspot_data = get_data(
    "final_nutrient_hotspots.csv",
    OUTPUT_DIR
)

macro_data = get_data(
    "district_macro_nutrient_analysis.csv",
    DATA_DIR
)

micro_data = get_data(
    "district_micronutrient_deficiency.csv",
    DATA_DIR
)

yearly_macro = get_data(
    "yearly_macro_nutrient_summary.csv",
    DATA_DIR
)

yearly_micro = get_data(
    "yearly_micronutrient_summary.csv",
    DATA_DIR
)

ph_ec_data = get_data(
    "soil_ph_ec_yearly_summary.csv",
    OUTPUT_DIR
)

q1_data = get_data(
    "q1_soil_ph_npk_distribution.csv",
    DATA_DIR
)

q1_percentage = get_data(
    "q1_soil_ph_npk_percentage.csv",
    DATA_DIR
)
# ==========================================
# MACHINE LEARNING DATA AND MODEL
# ==========================================

ml_data = get_data(
    "village_nutrient_deficiency.csv",
    DATA_DIR
)

MODEL_PATH = BASE_DIR / "models" / "best_soil_deficiency_model.joblib"

try:
    soil_model = joblib.load(MODEL_PATH)
    model_loaded = True

except Exception as error:
    soil_model = None
    model_loaded = False
    st.error(f"Unable to load ML model: {error}")

# ==========================================
# 6. HELPER FUNCTIONS
# ==========================================

def show_table(data, title=None):

    if title:
        st.subheader(title)

    if data is not None and not data.empty:

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )

        csv = data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV",
            data=csv,
            file_name="mahasoil_analysis.csv",
            mime="text/csv",
            key=f"download_{id(data)}"
        )

    else:
        st.info("No data available for this section.")


def show_chart(fig):

    fig.update_layout(
        template="plotly_white",

        font=dict(
            family="Times New Roman",
            size=14,
            color="#263B30"
        ),

        title=dict(
            font=dict(
                family="Times New Roman",
                size=22,
                color="#173F35"
            ),
            x=0.02,
            xanchor="left"
        ),

        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        height=460,

        margin=dict(
            l=45,
            r=35,
            t=75,
            b=65
        ),

        legend=dict(
            title="",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),

        hoverlabel=dict(
            bgcolor="#173F35",
            font=dict(
                family="Times New Roman",
                size=14,
                color="#FFFFFF"
            )
        )
    )

    for trace in fig.data:

        if trace.type == "bar":

            trace.marker.line.color = "#FFFFFF"
            trace.marker.line.width = 1.2
            trace.opacity = 0.92

            if len(trace.x) <= 15:
                trace.texttemplate = "%{y:,.1f}"
                trace.textposition = "outside"
                trace.cliponaxis = False

    fig.update_xaxes(
        showgrid=False,
        showline=True,
        linecolor="#DCE4D9",
        tickfont=dict(
            family="Times New Roman",
            size=12,
            color="#40594A"
        )
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#EDF1EB",
        zeroline=False,
        tickfont=dict(
            family="Times New Roman",
            size=12,
            color="#40594A"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )




# ==========================================
# 7. DASHBOARD HEADER
# ==========================================

st.title("🌱 MahaSoil Analytics")

st.markdown(
    "### Maharashtra Soil Quality and Fertility Analysis"
)






# ==========================================
# 8. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🌱 MahaSoil Analytics")

st.sidebar.markdown("---")


page = st.sidebar.radio(
    "Dashboard Navigation",
    [
        "Overview",
        "Project Story",
        "Micronutrient Analysis",
        "Macro Nutrient Analysis",
        "Soil pH & EC Analysis",
        "Soil pH & NPK Comparison",
        "Hotspot Explorer",
        "Data Explorer",
        "Soil Deficiency Prediction"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Soil Quality and Fertility Analysis | Maharashtra"
)



# ==========================================
# 9. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.header("Dashboard Overview")

    st.write(
        "Explore the overall soil nutrient status "
        "and fertility patterns across Maharashtra."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if not village_data.empty:
            st.metric("Village Records", f"{len(village_data):,}")
        else:
            st.metric("Village Records", "N/A")

    with col2:
        if not village_data.empty and "district_name" in village_data.columns:
            st.metric("Districts", village_data["district_name"].nunique())
        else:
            st.metric("Districts", "N/A")

    with col3:
        if not village_data.empty and "nutrient_name" in village_data.columns:
            st.metric("Nutrients", village_data["nutrient_name"].nunique())
        else:
            st.metric("Nutrients", "N/A")

    with col4:
        if not hotspot_data.empty:
            st.metric("Hotspot Records", f"{len(hotspot_data):,}")
        else:
            st.metric("Hotspot Records", "N/A")

    st.divider()

    st.subheader("Project Analysis Areas")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 1. Soil Nutrient Analysis")
        st.write(
            "Study nitrogen, phosphorus, potassium "
            "and micronutrient distribution."
        )

        st.markdown("#### 2. Soil pH and EC Analysis")
        st.write(
            "Explore soil acidity, alkalinity, neutrality "
            "and electrical conductivity patterns."
        )

    with col2:
        st.markdown("#### 3. Soil Fertility Hotspots")
        st.write(
            "Identify locations showing unusual "
            "nutrient deficiency patterns."
        )

        st.markdown("#### 4. Data Exploration")
        st.write(
            "Explore available datasets and download "
            "analysis results."
        )

    st.divider()

    if not yearly_macro.empty:
        st.subheader("Yearly Macro Nutrient Summary")
        show_table(yearly_macro)


# ==========================================
# 10. PROJECT STORY PAGE
# ==========================================

elif page == "Project Story":

    st.header("🌱 The Story of Maharashtra's Soil")

    st.write(
        "Soil is one of the most important natural resources "
        "for agriculture. Its nutrient composition, pH level "
        "and moisture conditions influence soil fertility."
    )

    st.write(
        "MahaSoil Analytics explores soil quality and fertility "
        "patterns across Maharashtra using real-world soil "
        "nutrient and soil moisture datasets."
    )

    st.divider()

    st.subheader("Maharashtra Soil at a Glance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Neutral Soil pH",
            "95.22%",
            help="Percentage of records classified as Neutral."
        )

    with col2:
        st.metric(
            "Low Nitrogen",
            "85.84%",
            help="Percentage of nitrogen records in the Low category."
        )

    with col3:
        st.metric(
            "Nutrient Hotspots",
            "3,467",
            help="Village-level statistical hotspot records."
        )

    st.divider()

    st.subheader("1. Understanding the Problem")

    st.write(
        "Variations in soil nutrients, pH and moisture can "
        "affect agricultural soil conditions. Understanding "
        "these variations can help identify areas that may "
        "require further investigation and soil management."
    )

    st.subheader("2. Exploring the Data")

    st.write(
        "The project uses government soil nutrient records "
        "and Maharashtra soil moisture observations. "
        "The datasets were inspected, cleaned and analyzed "
        "to identify meaningful patterns."
    )

    st.divider()

    st.subheader("3. What Did the Analysis Reveal?")

    st.markdown("### Question 1: Soil pH and NPK Distribution")

    st.write(
        "The analysis showed that 95.22% of soil pH records "
        "were classified as Neutral. Nitrogen showed a "
        "significant Low category share of 85.84%. "
        "Phosphorus was mainly Medium at 53.39%, while "
        "Potassium was mainly High at 66.41%."
    )

    st.info(
        "These results represent the distribution of recorded "
        "soil categories, not direct numerical correlations "
        "between pH and nutrient concentrations."
    )

    st.markdown("#### Soil Nutrient Category Distribution")

    nutrient_story_data = pd.DataFrame({
        "Nutrient": ["Nitrogen", "Phosphorus", "Potassium"],
        "Low": [85.84, 21.55, 4.30],
        "Medium": [12.70, 53.39, 29.28],
        "High": [1.46, 25.07, 66.41]
    })

    st.bar_chart(
        nutrient_story_data.set_index("Nutrient")
    )

    st.caption(
        "Percentage distribution of Low, Medium and High "
        "nutrient categories."
    )

    st.markdown("### Question 2: Soil Moisture Across Locations")

    st.write(
        "District-wise analysis showed differences in average "
        "soil moisture. Nanded recorded the highest district "
        "average at 32.55, followed by Nagpur at 32.51. "
        "Monthly average moisture increased from 15.48 in "
        "January to 41.20 in September 2020."
    )

    st.markdown("#### Monthly Soil Moisture Trend (2020)")

    monthly_story_data = pd.DataFrame({
        "Month": [
            "January", "February", "March",
            "April", "May", "June",
            "July", "August", "September"
        ],
        "Average Soil Moisture": [
            15.48, 14.77, 16.68, 19.54,
            21.94, 34.65, 40.17, 40.56, 41.20
        ]
    })

    st.line_chart(
        monthly_story_data.set_index("Month")
    )

    st.caption(
        "Source: Maharashtra soil moisture observations, 2020. "
        "Values represent monthly average soil moisture."
    )
    st.markdown("### Question 3: Unusual Soil Parameter Variations")

    st.write(
        "The micronutrient analysis identified statistical "
        "outliers in copper and manganese deficiency records. "
        "Using the IQR method, 3,467 village-level hotspot "
        "records were identified after applying the minimum "
        "record threshold."
    )

    st.warning(
        "Statistical hotspots indicate unusual patterns in "
        "the dataset. They should not be treated as confirmed "
        "agronomic deficiency thresholds."
    )

    st.markdown("#### Micronutrient Hotspot Distribution")

    hotspot_story_data = pd.DataFrame({
        "Micronutrient": ["Copper", "Manganese"],
        "Hotspot Records": [1973, 1494]
    })

    st.bar_chart(
        hotspot_story_data.set_index("Micronutrient")
    )

    st.caption(
        "Copper: 1,973 hotspot records | "
        "Manganese: 1,494 hotspot records."
    )

    st.divider()


    st.subheader("4. Key Findings")

    st.markdown("""
    - Neutral soil pH was the dominant recorded category.
    - Low nitrogen was common in the analyzed nutrient records.
    - Soil moisture varied across districts and months.
    - Copper and manganese showed statistical deficiency hotspots.
    """)

    st.subheader("5. Recommendations")

    st.markdown("""
    - Encourage regular soil testing across agricultural areas.
    - Give attention to locations with higher recorded nutrient deficiencies.
    - Monitor soil moisture patterns across districts and seasons.
    - Use location-specific soil information when planning nutrient management.
    - Conduct further field investigations before making agricultural decisions.
    """)

    st.divider()

    st.subheader("6. Conclusion")

    st.write(
        "MahaSoil Analytics demonstrates how data analysis "
        "and visualization can help explore soil quality and "
        "fertility patterns across Maharashtra. The findings "
        "highlight differences in nutrient categories, soil "
        "moisture and micronutrient deficiency records. "
        "The dashboard provides an analytical starting point "
        "for understanding soil conditions and supporting "
        "further investigation."
    )

    st.success(
        "From raw soil data to meaningful insights — "
        "MahaSoil Analytics turns data into a story."
    )



# ==========================================
# 10. MICRONUTRIENT ANALYSIS
# ==========================================

elif page == "Micronutrient Analysis":

    st.header("Micronutrient Analysis")

    st.write(
        "Analyze micronutrient deficiency patterns "
        "across Maharashtra."
    )

    if not micro_data.empty:

        st.subheader("District-wise Micronutrient Data")
        show_table(micro_data)

    if not yearly_micro.empty:

        st.subheader("Yearly Micronutrient Summary")
        show_table(yearly_micro)

    if not village_data.empty:

        st.subheader("Nutrient-wise Village Analysis")

        if "nutrient_name" in village_data.columns:

            nutrients = sorted(
                village_data["nutrient_name"]
                .dropna()
                .unique()
            )

            selected_nutrient = st.selectbox(
                "Select Micronutrient",
                nutrients
            )

            filtered = village_data[
                village_data["nutrient_name"]
                == selected_nutrient
            ]

            show_table(filtered)

            if (
                "Deficiency_Percentage" in filtered.columns
                and "district_name" in filtered.columns
            ):

                district_avg = (
                    filtered.groupby("district_name")
                    ["Deficiency_Percentage"]
                    .mean()
                    .reset_index()
                )

                fig = px.bar(
                    district_avg,
                    x="district_name",
                    y="Deficiency_Percentage",
                    title=f"{selected_nutrient} Deficiency by District",
                    color_discrete_sequence=["#668A73"]
                )

                show_chart(fig)

    if village_data.empty and micro_data.empty:
        st.warning("Micronutrient datasets are unavailable.")


# ==========================================
# 11. MACRO NUTRIENT ANALYSIS
# ==========================================

elif page == "Macro Nutrient Analysis":

    st.header("Macro Nutrient Analysis")

    st.write(
        "Explore nitrogen, phosphorus and potassium "
        "distribution across Maharashtra."
    )

    if not macro_data.empty:

        st.subheader("District-wise Macro Nutrient Analysis")
        show_table(macro_data)

    if not yearly_macro.empty:

        st.subheader("Yearly Macro Nutrient Summary")
        show_table(yearly_macro)

    if not macro_data.empty:

        numeric_columns = macro_data.select_dtypes(
            include="number"
        ).columns.tolist()

        if numeric_columns:

            selected_column = st.selectbox(
                "Select numerical parameter",
                numeric_columns
            )

            category_columns = [
                col for col in macro_data.columns
                if col not in numeric_columns
            ]

            if category_columns:

                selected_category = st.selectbox(
                    "Select grouping category",
                    category_columns
                )

                grouped = (
                    macro_data.groupby(selected_category)
                    [selected_column]
                    .mean()
                    .reset_index()
                )

                fig = px.bar(
                    grouped,
                    x=selected_category,
                    y=selected_column,
                    title=f"{selected_column} by {selected_category}",
                    color_discrete_sequence=["#668A73"]
                )

                show_chart(fig)

    if macro_data.empty and yearly_macro.empty:
        st.warning("Macro nutrient datasets are unavailable.")


# ==========================================
# 12. SOIL pH AND EC ANALYSIS
# ==========================================

elif page == "Soil pH & EC Analysis":

    st.header("Soil pH and Electrical Conductivity Analysis")

    st.write(
        "Explore soil pH and electrical conductivity "
        "patterns over the available years."
    )

    if not ph_ec_data.empty:

        show_table(
            ph_ec_data,
            "Soil pH and EC Yearly Summary"
        )

        numeric_columns = ph_ec_data.select_dtypes(
            include="number"
        ).columns.tolist()

        category_columns = [
            col for col in ph_ec_data.columns
            if col not in numeric_columns
        ]

        if numeric_columns and category_columns:

            selected_value = st.selectbox(
                "Select parameter",
                numeric_columns
            )

            selected_group = st.selectbox(
                "Select category",
                category_columns
            )

            fig = px.bar(
                ph_ec_data,
                x=selected_group,
                y=selected_value,
                title=f"{selected_value} Analysis",
                color_discrete_sequence=["#668A73"]
            )

            show_chart(fig)

    else:
        st.info("Soil pH and EC summary file is not available.")


# ==========================================
# 13. SOIL pH AND NPK COMPARISON
# ==========================================

elif page == "Soil pH & NPK Comparison":

    st.header("Soil pH and NPK Category Comparison")

    st.write(
        "Compare the distribution of soil pH, "
        "nitrogen, phosphorus and potassium categories."
    )

    st.info(
        "Note: The available dataset contains category counts. "
        "These results show category distribution, not direct "
        "laboratory measurements or statistical correlation."
    )
    if not q1_data.empty:

        show_table(
            q1_data,
            "Soil pH and NPK Category Distribution"
        )

    if not q1_percentage.empty:

        st.subheader("Nutrient Category Percentage Distribution")

        show_table(q1_percentage)

        if "nutrient_name" in q1_percentage.columns:

            numeric_columns = q1_percentage.select_dtypes(
                include="number"
            ).columns.tolist()

            if numeric_columns:

                value_column = st.selectbox(
                    "Select percentage column",
                    numeric_columns
                )

                fig = px.bar(
                    q1_percentage,
                    x="nutrient_name",
                    y=value_column,
                    title="Soil pH and NPK Category Percentages",
                    color="nutrient_name",
                    color_discrete_sequence=[
                        "#315D4C",
                        "#668A73",
                        "#B4774E",
                        "#A5B99B"
                    ]
                )

                show_chart(fig)

    if q1_data.empty and q1_percentage.empty:
        st.warning("Q1 analysis files are not available.")


# ==========================================
# 14. HOTSPOT EXPLORER
# ==========================================

elif page == "Hotspot Explorer":

    st.header("Soil Nutrient Hotspot Explorer")

    st.write(
        "Explore villages and nutrients showing "
        "unusually high deficiency patterns."
    )

    if not hotspot_data.empty:

        st.subheader("Nutrient Hotspot Records")

        show_table(hotspot_data)

        if "nutrient_name" in hotspot_data.columns:

            nutrient_counts = (
                hotspot_data["nutrient_name"]
                .value_counts()
                .reset_index()
            )

            nutrient_counts.columns = [
                "nutrient_name",
                "Hotspot_Count"
            ]

            fig = px.bar(
                nutrient_counts,
                x="nutrient_name",
                y="Hotspot_Count",
                title="Nutrient-wise Hotspot Count",
                color_discrete_sequence=["#B4774E"]
            )

            show_chart(fig)

        st.info(
            "Hotspots are identified using statistical "
            "outlier analysis. They should not be interpreted "
            "as universal agronomic deficiency thresholds."
        )

    else:
        st.warning("Hotspot dataset is unavailable.")


# ==========================================
# 15. DATA EXPLORER
# ==========================================

elif page == "Data Explorer":

    st.header("Data Explorer")

    st.write(
        "Explore the processed datasets used "
        "in the MahaSoil Analytics project."
    )

    dataset_options = {
        "Village Micronutrient Analysis": village_data,
        "Final Nutrient Hotspots": hotspot_data,
        "District Macro Nutrient Analysis": macro_data,
        "District Micronutrient Deficiency": micro_data,
        "Yearly Macro Nutrient Summary": yearly_macro,
        "Yearly Micronutrient Summary": yearly_micro,
        "Soil pH and EC Analysis": ph_ec_data,
        "Soil pH and NPK Distribution": q1_data,
        "Soil pH and NPK Percentages": q1_percentage
    }

    selected_dataset = st.selectbox(
        "Select Dataset",
        list(dataset_options.keys())
    )

    selected_data = dataset_options[selected_dataset]

    if not selected_data.empty:

        st.subheader(selected_dataset)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Rows",
                f"{selected_data.shape[0]:,}"
            )

        with col2:
            st.metric(
                "Total Columns",
                selected_data.shape[1]
            )

        show_table(selected_data)

    else:
        st.warning(
            "This dataset is empty or unavailable."
        )


# ==========================================
# 16. SOIL DEFICIENCY PREDICTION
# ==========================================

elif page == "Soil Deficiency Prediction":

    st.header("🌱 Soil Nutrient Deficiency Prediction")

    st.write(
        "Use the trained Random Forest machine learning model "
        "to estimate the nutrient deficiency percentage "
        "for a selected location in Maharashtra."
    )

    st.divider()

    if not model_loaded:
        st.error("The trained machine learning model is unavailable.")

    elif ml_data.empty:
        st.error("The ML dataset is unavailable.")

    else:

        st.subheader("Select Location and Nutrient")

        col1, col2 = st.columns(2)

        with col1:

            year_options = sorted(
                ml_data["year"].dropna().unique(),
                key=str
            )

            selected_year = st.selectbox(
                "Select Year",
                year_options
            )

            year_filtered = ml_data[
                ml_data["year"] == selected_year
            ]

            district_options = sorted(
                year_filtered["district_name"]
                .dropna()
                .unique()
            )

            selected_district = st.selectbox(
                "Select District",
                district_options
            )

        with col2:

            district_filtered = year_filtered[
                year_filtered["district_name"] == selected_district
            ]

            block_options = sorted(
                district_filtered["block_name"]
                .dropna()
                .unique()
            )

            selected_block = st.selectbox(
                "Select Block",
                block_options
            )

            block_filtered = district_filtered[
                district_filtered["block_name"] == selected_block
            ]

            nutrient_options = sorted(
                block_filtered["nutrient_name"]
                .dropna()
                .unique()
            )

            selected_nutrient = st.selectbox(
                "Select Nutrient",
                nutrient_options
            )

        st.divider()

        if st.button("Predict Soil Deficiency", type="primary"):

            input_data = pd.DataFrame({
                "year": [selected_year],
                "district_name": [selected_district],
                "block_name": [selected_block],
                "nutrient_name": [selected_nutrient]
            })

            try:

                prediction = soil_model.predict(input_data)[0]

                st.subheader("Prediction Result")

                st.metric(
                    "Estimated Nutrient Deficiency",
                    f"{prediction:.2f}%"
                )

                if prediction >= 70:
                    st.warning(
                        "The model estimates a relatively high "
                        "nutrient deficiency percentage. "
                        "Further soil testing is recommended."
                    )

                elif prediction >= 40:
                    st.info(
                        "The model estimates a moderate "
                        "nutrient deficiency percentage."
                    )

                else:
                    st.success(
                        "The model estimates a relatively "
                        "low nutrient deficiency percentage."
                    )

                st.progress(
                    min(max(float(prediction), 0.0), 100.0) / 100.0
                )

                st.caption(
                    "This is a machine-learning estimate based on "
                    "historical village-level records. It is not "
                    "a laboratory soil test result or an agronomic diagnosis."
                )

                st.write("**Selected Input Details**")

                st.dataframe(
                    input_data,
                    use_container_width=True,
                    hide_index=True
                )

            except Exception as error:

                st.error(
                    f"Prediction failed: {error}"
                )

# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#668A73;">
        <p>
            MahaSoil Analytics |
            Maharashtra Soil Quality and Fertility Analysis
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
