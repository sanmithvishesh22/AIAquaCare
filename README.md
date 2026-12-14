# AquaGuard — Smart Water Quality Predictor

An interactive Streamlit application that predicts drinking water safety using a machine learning model trained on 8,000+ water quality samples from India's National Water Quality Monitoring Programme.

## 🚀 Quick Start

```bash
git clone https://github.com/sanmithvishesh22/AIAquaCare.git
cd AIAquaCare
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## 📁 Project Structure

```
├── app.py                    # Streamlit web application (22 interactive parameters)
├── model.ipynb              # Full Jupyter notebook with model training & analysis
├── waterQuality1.csv        # Raw dataset (8,000 samples, 21 features)
├── aquaguard_model.pkl      # Trained RandomForest classifier
├── aquaguard_scaler.pkl     # StandardScaler fitted on training data
├── feature_names.pkl        # List of 20 water quality parameters
├── safe_template.pkl        # Default safe baseline values
├── feature_means.pkl        # Mean values for each parameter
├── requirements.txt         # Python dependencies (pinned for reproducibility)
└── screenshots/             # App output screenshots
    ├── 01-initial-page.png     # Landing page with parameter selector
    ├── 02-prediction-result.png # Prediction gauge and results
    └── 03-full-app.png         # Full app view
```

## 🎯 Features

- **20 Water Parameters** assessed: aluminium, ammonia, arsenic, barium, cadmium, chloramine, chromium, copper, fluoride, bacteria, viruses, lead, nitrates, nitrites, mercury, perchlorate, radium, selenium, silver, uranium
- **Safety Categories**: SAFE, MODERATE, POOR, HAZARDOUS (based on predicted probability)
- **Interactive Inputs**: Modify any subset of parameters; others default to safe baseline
- **Visual Feedback**: Color-coded gauge showing safety score, probability breakdown, and comparison chart vs safe baseline

## 📊 Model Performance

| Metric | Value |
|---|---|
| **Final Model** | RandomForestClassifier |
| **Accuracy** | 94.81% |
| **ROC-AUC** | 0.975 |
| **F1 Score** | 0.959 |

### Feature Importance (Top 5)
1. aluminium  
2. cadmium  
3. silver  
4. uranium  
5. perchlorate  

## 🧪 How the Model Works

```
Raw CSV → Clean & Impute → Train/Test Split → SMOTE (class imbalance) → 
Scale → Hyperparameter Tuning → RandomForest → Evaluation → Serialize
```

- **Class Distribution**: 7,084 unsafe samples, 912 safe samples (88% unsafe)
- **SMOTE**: Oversampled minority class to balance training data
- **Best Parameters**: n_estimators=200, max_depth=10, random_state=42

## 📸 App Screenshots

| Landing Page | Prediction Result |
|:---:|:---:|
| ![Initial](screenshots/01-initial-page.png) | ![Result](screenshots/02-prediction-result.png) |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Run tests locally (if applicable)
4. Submit a pull request

## 📜 License

This project is provided for educational purposes.

## 🧭 Navigation

- **main** branch: Production-ready Streamlit app and serializable models
- `model.ipynb`: Detailed training notebook with visualizations
- `waterQuality1.csv`: Source dataset (public water quality records)