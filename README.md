# 🌱 MahaSoil Analytics
### Maharashtra Soil Quality and Fertility Analysis Dashboard

## 📌 Project Overview

MahaSoil Analytics is a data-driven project developed to analyze soil quality, fertility, nutrient deficiencies and soil moisture patterns across Maharashtra, India.

The project combines data analytics, statistical analysis, interactive visualizations and machine learning to transform soil datasets into meaningful insights.

It also includes a machine-learning model that estimates nutrient deficiency percentages using historical village-level records.

## 🎯 Objectives

- Analyze soil nutrient levels and fertility patterns.
- Study soil pH and NPK distributions.
- Perform district-wise and monthly soil moisture analysis.
- Identify micronutrient deficiency hotspots.
- Compare multiple machine-learning regression algorithms.
- Predict estimated nutrient deficiency percentages.
- Present insights through an interactive dashboard.

## 🛠️ Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Scikit-learn
- Streamlit
- SciPy
- Joblib

## 📂 Project Structure

```text
MahaSoil_Analytics/
│
├── app.py
├── prepare_ml_dataset.py
├── train_ml_models.py
├── optimize_ml_model.py
├── evaluate_ml_model.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   │   └── government/
│   └── processed/
│       ├── soil-nutrient-analysis.csv
│       ├── soil_moisture_clean.csv
│       └── village_nutrient_deficiency.csv
│
├── models/
│   └── best_soil_deficiency_model.joblib
│
└── reports/
    ├── ml_model_comparison.csv
    ├── model_evaluation_summary.csv
    └── charts/
```

## 📊 Main Dashboard Features

1. Overview – Project summary and key information.
2. Project Story – Analytical findings and insights.
3. Micronutrient Analysis – Micronutrient deficiency analysis.
4. Macro Nutrient Analysis – Macronutrient distribution.
5. Soil pH & EC Analysis – Soil acidity and electrical conductivity.
6. Soil pH & NPK Comparison – Comparison of soil pH and NPK categories.
7. Hotspot Explorer – Identification of unusual deficiency patterns.
8. Data Explorer – Interactive dataset exploration.
9. Soil Deficiency Prediction – Machine-learning-based deficiency estimation.

## 🤖 Machine Learning Implementation

The project uses village-level micronutrient records to calculate deficiency percentages.

**Input features:**
- Year
- District
- Block
- Nutrient

**Target variable:**
- Nutrient deficiency percentage

### Algorithms Compared

- Dummy Regressor
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### Final Random Forest Evaluation

| Metric | Result |
|---|---:|
| MAE | 17.9741 |
| RMSE | 25.5766 |
| R² Score | 0.6036 |

Random Forest achieved the best reported performance among the four evaluated models.

The model output is an estimate based on historical records, not a laboratory soil-test result or an agronomic diagnosis.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Mona2006/MahaSoil-Analytics.git
cd MahaSoil-Analytics
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Prepare the ML dataset

```bash
python prepare_ml_dataset.py
```

### 4. Train the ML models

```bash
python train_ml_models.py
```

### 5. Optimize the model

```bash
python optimize_ml_model.py
```

### 6. Evaluate the model

```bash
python evaluate_ml_model.py
```

### 7. Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard should open at:

`http://localhost:8501`

**Note:** The processed datasets and trained model must be available at their expected project paths before running the dashboard. If you already have the saved model, you do not need to retrain it just to launch the dashboard.

## 📈 Key Findings

- Nitrogen records show a high proportion in the Low category.
- Phosphorus records are predominantly in the Medium category.
- Potassium records are predominantly in the High category.
- Nanded and Nagpur show high average soil moisture in the analyzed dataset.
- Monthly average soil moisture increases during the available monsoon-period observations.
- Copper and Manganese were identified in the statistical hotspot analysis.

## ⚠️ Limitations

- Analysis depends on the coverage and quality of available datasets.
- Nutrient categories and counts are not equivalent to direct laboratory concentrations.
- ML predictions are estimates and require field validation.
- Statistical hotspots do not automatically represent official agronomic deficiency classifications.

## 🚀 Future Scope

- Integrate updated soil-testing datasets.
- Add more environmental and agricultural features.
- Improve prediction performance with independent validation.
- Add downloadable analytical reports.
- Deploy the dashboard online.
- Expand the analysis to additional regions and years.

## 📚 Data Sources

- Government soil nutrient analysis dataset.
- DiCRA Maharashtra soil-moisture dataset.
- Soil Health Card Legacy Dashboard: https://soilhealth.dac.gov.in/dashboard

*Add the exact original download/catalogue URLs for the nutrient and moisture datasets before submission.*

## 👩‍💻 Project Information

**Project:** MahaSoil Analytics  
**Department:** Information Technology  
**Class:** T.Y. B.Tech.  
**Academic Year:** 2026–2027  
**Institution:** Zeal College of Engineering and Research, Pune

---

**MahaSoil Analytics – Turning Soil Data into Meaningful Insights.** 🌱