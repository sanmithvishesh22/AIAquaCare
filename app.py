import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go

# =========================
# LOAD TRAINED FILES
# =========================
model = joblib.load("aquaguard_model.pkl")
scaler = joblib.load("aquaguard_scaler.pkl")
feature_names = joblib.load("feature_names.pkl")
safe_template = joblib.load("safe_template.pkl")

# =========================
# PAGE SETTINGS
# =========================
st.set_page_config(page_title="AquaGuard", layout="wide")
st.title("💧 AquaGuard — Smart Water Quality Predictor")
st.markdown("Modify any parameters you have. Remaining values use a safe baseline.")
st.write("---")

# =========================
# START WITH SAFE BASELINE 
# =========================
user_input = safe_template.to_dict()

# =========================
# SELECT FEATURES TO MODIFY
# =========================
selected_features = st.multiselect(
    "Select Parameters You Want To Modify",
    feature_names
)

cols = st.columns(4)

for i, feature in enumerate(selected_features):
    with cols[i % 4]:
        user_input[feature] = st.number_input(
            feature.capitalize(),
            min_value=0.0,
            value=float(safe_template[feature]),
            format="%.6f"
        )

st.write("---")

# =========================
# PREDICTION
# =========================
if st.button("🔍 Predict Water Quality"):

    # -------------------------
    # Prepare Input
    # -------------------------
    input_df = pd.DataFrame([user_input])
    input_df = input_df[feature_names]
    input_scaled = scaler.transform(input_df)

    # -------------------------
    # Get Probabilities
    # -------------------------
    probability = model.predict_proba(input_scaled)[0]
    safe_prob = probability[1]
    unsafe_prob = probability[0]

    safe_percent = safe_prob * 100
    unsafe_percent = unsafe_prob * 100

    st.write("---")
    st.subheader("💡 Prediction Result")

    # -------------------------
    # Severity Classification
    # -------------------------
    if safe_percent >= 75:
        category = "🟢 SAFE"
        gauge_color = "#2ecc71"
    elif safe_percent >= 50:
        category = "🟡 MODERATE"
        gauge_color = "#f1c40f"
    elif safe_percent >= 25:
        category = "🟠 POOR"
        gauge_color = "#e67e22"
    else:
        category = "🔴 HAZARDOUS"
        gauge_color = "#e74c3c"

    # -------------------------
    # Circular Gauge (Dynamic Color)
    # -------------------------
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=safe_percent,
        number={'suffix': "%"},
        title={'text': "Water Safety Score"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': gauge_color},
            'steps': [
                {'range': [0, 25], 'color': "#ffcccc"},
                {'range': [25, 50], 'color': "#ffe0b3"},
                {'range': [50, 75], 'color': "#fff3b0"},
                {'range': [75, 100], 'color': "#d4edda"}
            ],
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

    # -------------------------
    # Display Severity Result
    # -------------------------
    st.markdown(f"## Water Quality Status: {category}")

    # -------------------------
    # Probability Breakdown
    # -------------------------
    st.write("### Probability Breakdown")
    st.write({
        "Safe %": round(safe_percent, 2),
        "Unsafe %": round(unsafe_percent, 2)
    })

    # -------------------------
    # Trend Comparison
    # -------------------------
    st.subheader("📊 Comparison vs SAFE Baseline")

    safe_template = joblib.load("safe_template.pkl")

    comparison_df = pd.DataFrame({
        "Your Input": input_df.iloc[0],
        "SAFE Baseline": safe_template
    })

    # Show top 6 important features only
    comparison_df = comparison_df.head(6)

    st.bar_chart(comparison_df)

    # -------------------------
    # Info Footer
    # -------------------------
    st.info(
        f"{len(selected_features)} parameter(s) modified. "
        f"{len(feature_names) - len(selected_features)} kept at safe baseline."
    )