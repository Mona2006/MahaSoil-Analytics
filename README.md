# 🌱 MahaSoil Analytics
### Maharashtra Soil Quality and Fertility Analysis Dashboard

MahaSoil Analytics is a data-driven project designed to analyze soil quality, fertility, nutrient deficiencies, and soil moisture patterns across Maharashtra, India.

The project uses Python, Pandas, Matplotlib, Seaborn, Plotly, and Streamlit to transform agricultural soil datasets into meaningful insights through statistical analysis and interactive visualizations.

---

## 📌 Project Overview

Soil quality plays an important role in agricultural productivity and sustainable farming. Understanding soil nutrient levels, pH categories, and moisture variations can help identify potential soil fertility challenges.

MahaSoil Analytics analyzes real-world soil datasets to explore geographical variations, identify nutrient deficiency hotspots, and understand soil moisture patterns across Maharashtra.

## 🎯 Project Objectives

- Analyze soil pH and NPK nutrient category distributions.
- Study district-wise soil moisture variations.
- Identify unusual variations in soil parameters.
- Detect potential micronutrient deficiency hotspots.
- Present findings through interactive dashboards and visualizations.
- Support data-driven understanding of soil quality and fertility.

## Technology Used: Python, Pandas, NumPy, Matplotlib, Seaborn, Streamlit. ##

## ❓ Key Research Questions

**Q1. Soil pH and NPK Analysis**

What is the distribution of soil pH categories and Nitrogen, Phosphorus, and Potassium levels?

**Q2. Soil Moisture Analysis**

How does soil moisture vary across different districts and months in Maharashtra?

**Q3. Soil Parameter Variation**

Which soil parameters show unusual variations across agricultural locations, and where are potential micronutrient deficiency hotspots?

## 📊 Dataset Information

The project uses real-world agricultural datasets.

| Dataset | Description |
|---|---|
| Soil Nutrient Analysis | Soil nutrient category and sample-count information |
| Soil Moisture Maharashtra 2020 | Soil moisture observations across Maharashtra |
| Micronutrient Analysis | Village-level nutrient deficiency information |

**Geographical Scope:** Maharashtra, India

**Data Sources:**
- India Data Portal – Soil Nutrient Analysis
- DiCRA (Data in Climate Resilient Agriculture) – Soil Moisture
- Government agricultural soil-health data

*Add the verified original dataset URLs here before final submission.*

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Data analysis and experimentation |

## 🔍 Project Methodology

1. **Data Collection:** Collected agricultural soil nutrient and moisture datasets.
2. **Data Inspection:** Examined dataset dimensions, columns, data types, missing values, and duplicates.
3. **Data Cleaning:** Handled invalid records, duplicate observations, and data-quality issues.
4. **Exploratory Data Analysis:** Applied descriptive statistics and distribution analysis.
5. **Statistical Analysis:** Used correlation analysis, standard deviation, and the Interquartile Range (IQR) method.
6. **Data Visualization:** Created charts to understand soil nutrient distributions, moisture trends, and deficiency patterns.
7. **Dashboard Development:** Integrated the analysis into an interactive Streamlit application.

## 📈 Key Analysis and Visualizations

### 1. Soil pH and NPK Distribution
- Soil pH category distribution.
- Nitrogen, Phosphorus, and Potassium category analysis.
- Nutrient-level percentage comparison.

### 2. District-wise Soil Moisture Analysis
- District-wise average soil moisture.
- Monthly soil moisture trend.
- District-level moisture distribution using boxplots.
- Correlation heatmap of moisture measurements.

### 3. Micronutrient Deficiency Analysis
- Nutrient deficiency comparison.
- Village-level deficiency hotspot identification.
- IQR-based statistical outlier analysis.
- District-wise nutrient deficiency patterns.

## 📁 Project Structure

```text
MahaSoil-Analytics/
│
├── app.py
├── requirements.txt
├── README.md
├── 01_Dataset_Design.ipynb
│
└── data/
    ├── raw/
    │   ├── government/
    │   └── ...
    │
    ├── processed/
    │   ├── maharashtra_soil_nutrients_clean.csv
    │   ├── soil_moisture_clean.csv
    │   ├── q1_soil_ph_npk_distribution.csv
    │   ├── q1_soil_ph_npk_percentage.csv
    │   ├── q2_district_soil_moisture.csv
    │   └── ...
    │
    └── metadata/
```

## 💻 Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/MahaSoil-Analytics.git
```

### Step 2: Navigate to the project directory

```bash
cd MahaSoil-Analytics
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

### Step 5: Open the dashboard

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 📌 Important Findings

- Soil pH category counts were predominantly classified as Neutral in the analyzed government dataset.
- Nitrogen had a high proportion of Low-category counts.
- Soil moisture averages varied across Maharashtra districts.
- Monthly soil moisture averages increased during the observed monsoon-season months.
- Copper and Manganese showed statistically identified deficiency hotspots in the village-level analysis.

*These findings describe the analyzed datasets and should not be interpreted as proof of agricultural causation.*

## ⚠️ Limitations

- The datasets cover different geographical and temporal scopes.
- The soil moisture dataset covers January to September 2020, not the entire year.
- Nutrient category counts do not represent direct numerical nutrient concentrations.
- Statistical outliers identified using IQR are not automatically agronomic deficiency thresholds.
- The analysis identifies patterns and associations, not causal relationships.

## 🚀 Future Scope

- Integrate additional years of soil data.
- Include rainfall and weather information.
- Develop district-level soil fertility comparison tools.
- Add interactive geographical maps.
- Explore machine learning models for soil-quality classification.
- Provide location-specific agricultural insights.

## 👩‍💻 Project Information

**Project Name:** MahaSoil Analytics  
**Domain:** Data Analytics and Data Visualization  
**Course:** B.E. Information Technology  
**Academic Year:** 2026–2027  
**Geographical Scope:** Maharashtra, India

## 🚀 Live Dashboard

**Explore the interactive MahaSoil Analytics dashboard:**

**🌱 Open Live Dashboard**
https://mahasoil-analytics.streamlit.app/

**GitHub Repository:** MahaSoil-Analytics

---

## 📜 License

This project is developed for academic and educational purposes.

---

⭐ If you find this project useful, consider giving the repository a star!
