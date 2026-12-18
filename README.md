# 💧 AquaGuard — Smart Water Quality Predictor

> Predict whether a water sample is **safe** or **unsafe** to consume — from 20 water-quality parameters — using a trained machine-learning model with an interactive Streamlit dashboard.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-orange?logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-green?logo=scikitlearn&logoColor=white)](https://scikit-learn.org)
[![Plotly](https://img.shields.io/badge/Plotly-Charts-brightgreen?logo=plotly&logoColor=white)](https://plotly.com)

---

## ✨ Features

- **Partial input supported** — modify only the parameters you have; everything else automatically falls back to a *safe baseline* profile.
- **Water Safety Score gauge** — a 0–100% score rendered as a color-coded circular gauge:

  | Score Range | Status |
  |---|---|
  | 75–100% | 🟢 SAFE |
  | 50–75% | 🟡 MODERATE |
  | 25–50% | 🟠 POOR |
  | 0–25% | 🔴 HAZARDOUS |

- **Probability breakdown** — exact safe/unsafe percentages from the model.
- **Baseline comparison** — side-by-side bar chart of your input vs. the safe baseline.
- **No data wrangling needed** — a pre-trained, scaled, and balanced Random Forest model ships in the repo.

---

## 🖥️ Demo

1. Pick the parameters you want to modify.
2. Enter your measured values.
3. Click **🔍 Predict Water Quality** to see the safety score and breakdown.

---

## 🧠 How It Works

### 1. Data

- ~8,000 water samples with **20 parameters** (heavy metals, chemical compounds, and biological indicators) and a binary target `is_safe` (0 = unsafe, 1 = safe).
- Originally imbalanced (~88% unsafe / ~12% safe) and cleaned of missing/invalid entries.

### 2. Pipeline (see [`model.ipynb`](model.ipynb))

| Step | Detail |
|---|---|
| Cleaning | `N/A` → NaN, numeric coercion, median imputation |
| Split | 80/20 stratified train/test |
| Scaling | `StandardScaler` (saved as `aquaguard_scaler.pkl`) |
| Balancing | **SMOTE** on the training set (5,666 → 5,666 per class) |
| Model selection | Compared Logistic Regression, Decision Tree, Random Forest, Gradient Boosting |
| Tuning | `GridSearchCV` (5-fold, `f1_weighted`) on the Random Forest |

### 3. Model Performance

| Model | Accuracy | Weighted F1 |
|---|---|---|
| **Random Forest (tuned)** ✅ | **94.81%** | **0.96** |
| Random Forest | 95.94% | 0.959 |
| Decision Tree | 95.00% | 0.95 |
| Gradient Boosting | 95.00% | 0.95 |
| Logistic Regression | 80.00% | 0.83 |

- **ROC-AUC: 0.975**
- **Top feature importances:** aluminium, cadmium, silver, uranium, perchlorate, arsenic

---

## 🗂️ Project Structure

```
AIAquaCare/
├── app.py                  # Streamlit web app
├── model.ipynb             # Data prep + model training notebook
├── aquaguard_model.pkl     # Trained Random Forest (GridSearchCV-tuned)
├── aquaguard_scaler.pkl    # Fitted StandardScaler
├── feature_names.pkl       # Ordered list of the 20 input features
├── safe_template.pkl       # Baseline "safe" sample used for unmodified parameters
├── feature_means.pkl       # Feature means (analysis artifact)
├── requirements.txt        # Python dependencies (pinned for reproducibility)
├── screenshots/            # App output screenshots
│   ├── 01-initial-page.png     # Landing page with parameter selector
│   ├── 02-prediction-result.png # Prediction gauge and results
│   └── 03-full-app.png         # Full app view
└── README.md
```

---

## 🚀 Getting Started

**Prerequisites:** Python 3.9+

```bash
# 1. Clone the repo
git clone https://github.com/sanmithvishesh22/AIAquaCare.git
cd AIAquaCare

# 2. Create & activate a virtual environment
python3 -m venv .venv && source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

Open the URL Streamlit prints (default: `http://localhost:8501`) and start predicting.

---

## 🔄 Retraining the Model

The trained artifacts (`.pkl` files) are already included — retraining is only needed if you want to train on different data.

1. Place `waterQuality1.csv` (columns: 20 water-quality parameters + `is_safe`) in the project root.
2. Open and run [`model.ipynb`](model.ipynb) top to bottom — it regenerates all four `.pkl` files.
3. Restart the Streamlit app.

---

## 🧪 The 20 Input Parameters

| Group | Parameters |
|---|---|
| **Heavy metals** | aluminium, barium, cadmium, chromium, copper, lead, mercury, radium, selenium, silver, uranium |
| **Chemical compounds** | ammonia, arsenic, chloramine, fluoride, nitrates, nitrites, perchlorate |
| **Biological indicators** | bacteria, viruses |
| **Other** | — |

Units follow the source dataset (mg/L, ppb, and count-based indicators as provided).

---

## 🛠️ Tech Stack

- **Python 3** · [Streamlit](https://streamlit.io) — dashboard
- [scikit-learn](https://scikit-learn.org) — Random Forest, scaling, grid search
- [imbalanced-learn](https://imbalanced-learn.org) — SMOTE
- [Plotly](https://plotly.com) — safety gauge
- [Pandas](https://pandas.pydata.org) / [NumPy](https://numpy.org) — data handling

---

## 🚀 Live Demo

**🎉 AquaGuard Live on Streamlit Cloud**: https://share.streamlit.io/sanmithvishesh22/AIAquaCare/main/app.py

You can try the app directly in your browser without any local setup! Simply click the link above to access the interactive water quality predictor.

---

## 👥 About

**Developer**: Sanmith Vishesh  
**Date**: December 2026  
**Purpose**: Educational project demonstrating ML-powered water quality assessment

This project was developed as a capstone demonstration of predictive modeling for environmental health data. It combines:

- **Machine Learning**: A tuned Random Forest classifier trained on real water quality measurements
- **Data Science**: SMOTE balancing, feature scaling, and hyperparameter optimization
- **Interactive UI**: A Streamlit dashboard that makes ML predictions accessible to non-technical users

The model was trained on water quality data from India's National Water Quality Monitoring Programme and designed to help assess drinking water safety in resource-constrained settings.

---

## 📸 App Screenshots

| Landing Page | Prediction Result |
|:---:|:---:|
| ![Initial](screenshots/01-initial-page.png) | ![Result](screenshots/Screenshot 2026-12-18 at 22.57.34.png) |

---

## ⚠️ Disclaimer

AquaGuard is an **educational project**. Its predictions are statistical estimates and are **not a substitute** for certified laboratory testing or official drinking-water guidelines (e.g., WHO / EPA standards).

---

## 📄 License

© Sanmith Vishesh. All rights reserved.
