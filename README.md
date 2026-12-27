# 🌱 MahaSoil Analytics
### Maharashtra Soil Quality and Fertility Analysis Dashboard

MahaSoil Analytics is a data-driven project designed to analyze soil quality, fertility, nutrient deficiencies, and soil moisture patterns across Maharashtra, India.

The project uses Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, and Streamlit to transform real-world agricultural soil datasets into meaningful insights through statistical analysis and interactive visualizations.

---

## 📌 Project Overview

Soil quality plays an important role in agricultural productivity and sustainable farming. Understanding soil nutrient levels, pH categories, and moisture variations can help identify potential soil fertility challenges.

MahaSoil Analytics explores soil quality patterns across Maharashtra, identifies potential nutrient deficiency hotspots, and studies soil moisture variations across different districts and months.

## 🎯 Project Objectives

- Analyze soil pH and NPK nutrient category distributions.
- Study district-wise soil moisture variations.
- Identify unusual variations in soil parameters.
- Detect potential micronutrient deficiency hotspots.
- Present findings through interactive dashboards and visualizations.
- Support data-driven understanding of soil quality and fertility.

## ❓ Key Research Questions

**Q1. Soil pH and NPK Analysis**

What is the distribution of soil pH categories and Nitrogen, Phosphorus, and Potassium levels?

**Q2. Soil Moisture Analysis**

How does soil moisture vary across different districts and months in Maharashtra?

**Q3. Soil Parameter Variation**

Which soil parameters show unusual variations across agricultural locations, and where are potential micronutrient deficiency hotspots?

## 📊 Dataset Information

The project uses real-world agricultural datasets covering Maharashtra.

| Dataset | Description |
|---|---|
| Soil Nutrient Analysis | Soil nutrient category and sample-count information |
| Soil Moisture Maharashtra 2020 | Daily soil moisture observations across Maharashtra |
| Micronutrient Analysis | Village-level nutrient deficiency information used for hotspot analysis |

**Geographical Scope:** Maharashtra, India

### Data Sources

- [India Data Portal – Soil Nutrient Analysis](https://indiadataportal.com/p/soil-health-card/r/moafw-soil_health_card-vl-yr-abc)
- [Open Government Data Platform – Daily Soil Moisture Data](https://data.gov.in/catalog/daily-data-soil-moisture)
- [DiCRA – Soil Moisture Data](https://dicra.nabard.org/stac/api-stac/collections/soilm/maharashtra)
- [Soil Health Card Portal](https://soilhealth.dac.gov.in/nutrient-dashboard)

*Refer to the original dataset pages for dataset descriptions, coverage, and download information.*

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
5. **Statistical Analysis:** Used descriptive statistics, standard deviation, correlation analysis where appropriate, and the Interquartile Range (IQR) method.
6. **Data Visualization:** Created charts to understand soil nutrient distributions, moisture trends, and deficiency patterns.
7. **Dashboard Development:** Integrated the analysis into an interactive Streamlit application.
8. **Data Storytelling:** Presented the analytical questions, findings, and recommendations through a dedicated Project Story page.

## 📈 Key Analysis and Visualizations

### 1. Soil pH and NPK Distribution

- Soil pH category distribution.
- Nitrogen, Phosphorus, and Potassium category analysis.
- Nutrient-level percentage comparison.

### 2. District-wise Soil Moisture Analysis

- District-wise average soil moisture.
- Monthly soil moisture trend.
- District-level moisture distribution.
- Statistical analysis of soil moisture measurements.

### 3. Micronutrient Deficiency Analysis

- Nutrient deficiency comparison.
- Village-level deficiency hotspot identification.
- IQR-based statistical outlier analysis.
- District-wise nutrient deficiency patterns.

## 📌 Important Findings

### Q1. Soil pH and NPK Analysis

- 95.22% of recorded soil pH categories were classified as Neutral.
- Nitrogen had a high proportion of Low-category records at 85.84%.
- Phosphorus was predominantly Medium at 53.39%.
- Potassium was predominantly High at 66.41%.

### Q2. Soil Moisture Analysis

- Nanded recorded the highest district average soil moisture at 32.55.
- Nagpur followed with an average of 32.51.
- Monthly average soil moisture increased from 15.48 in January to 41.20 in September 2020.

### Q3. Micronutrient Deficiency Analysis

- The IQR method identified 3,467 village-level statistical hotspot records.
- Copper accounted for 1,973 hotspot records.
- Manganese accounted for 1,494 hotspot records.

*These findings describe the analyzed datasets and should not be interpreted as proof of agricultural causation or confirmed agronomic deficiency thresholds.*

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

## 📁 Project Structure

```text
MahaSoil-Analytics/
│
├── .devcontainer/
├── Data/
├── metadata/
├── outputs/
├── processed/
│
├── app.py
├── requirements.txt
├── README.md
├── 01_Dataset_Design.ipynb
├── 01_Dataset_Design.py.ipynb
├── MahaSoil_Analytics_Project_Report.pdf
├── Legacy Dashboard.csv
├── soil_moisture.csv
├── soil_samples.csv
└── Soil_Nutrient_Analysis_codebook.xlsx
```

*The structure above reflects the repository's current top-level files and folders. Refer to the repository for their contents.*

## 💻 Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/Mona2006/MahaSoil-Analytics.git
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

## 🚀 Live Dashboard

Explore the interactive MahaSoil Analytics dashboard:

🌱 **[Open Live Dashboard](https://mahasoil-analytics.streamlit.app/)**

**GitHub Repository:** [Mona2006/MahaSoil-Analytics](https://github.com/Mona2006/MahaSoil-Analytics)

## 👩‍💻 Project Information

- **Project Name:** MahaSoil Analytics
- **Domain:** Data Analytics and Data Visualization
- **Course:** B.E. Information Technology
- **Academic Year:** 2026–2027
- **Geographical Scope:** Maharashtra, India

## 📜 License

This project is developed for academic and educational purposes.

---

⭐ If you find this project useful, consider giving the repository a star!
