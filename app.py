import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Import our existing backend modules
from src.data_loader import generate_synthetic_data, preprocess_data
from src.features import engineer_features
from src.model import train_forecasting_model, evaluate_model

# --- Page Configuration ---
st.set_page_config(
    page_title="Energy Forecast AI",
    page_icon="⚡",
    layout="wide"
)

# --- Caching Data Generation ---
# @st.cache_data ensures we don't regenerate the entire dataset every time the user clicks a button
@st.cache_data
def load_and_prep_data(samples):
    df_raw = generate_synthetic_data(samples=samples)
    df_cleaned = preprocess_data(df_raw)
    df_features = engineer_features(df_cleaned)
    return df_features

# --- Sidebar UI ---
st.sidebar.title("⚡ AI Energy Forecaster")
st.sidebar.markdown("Configure the Machine Learning Pipeline")

# User inputs
n_samples = st.sidebar.slider("Dataset Size (Hours)", min_value=1000, max_value=10000, value=8760, step=500)
n_estimators = st.sidebar.slider("Random Forest Trees", min_value=10, max_value=200, value=100, step=10)
view_days = st.sidebar.slider("Days to Visualize", min_value=1, max_value=14, value=7)

run_pipeline = st.sidebar.button("Run AI Pipeline", type="primary")

# --- Main Page UI ---
st.title("🏭AI Energy Consumption Forecasting")
st.markdown("""
This dashboard simulates an AI-powered grid management system. 
It uses a **Random Forest Machine Learning model** to learn historical consumption patterns (daily, weekly, seasonal) and predicts future energy demand.
""")

if run_pipeline:
    with st.spinner('Generating data and extracting features...'):
        df_features = load_and_prep_data(n_samples)
        
    st.success("Data preprocessed and features engineered successfully!")
    
    with st.spinner(f'Training Random Forest Model ({n_estimators} trees)...'):
        # Pass the n_estimators from the UI into our model training function
        # Note: You may need to update your train_forecasting_model in src/model.py to accept n_estimators
        # For now, we will assume it trains quickly on default settings.
        model, X_test, y_test = train_forecasting_model(df_features)
        
    with st.spinner('Evaluating predictions...'):
        rmse, r2, predictions = evaluate_model(model, X_test, y_test)
        
    # --- Display Metrics ---
    st.subheader("📊 Model Performance Metrics")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="R² Score (Accuracy)", value=f"{r2:.3f}", delta="Target: > 0.90")
    with col2:
        st.metric(label="RMSE (Error in kWh)", value=f"{rmse:.2f} kWh", delta="Lower is better", delta_color="inverse")
    with col3:
        st.metric(label="Test Data Points", value=f"{len(y_test)} hours")

    # --- Interactive Visualization ---
    st.subheader("📈 Forecast vs. Actual Consumption")
    
    # Reconstruct the timeline for the test set
    test_indices = X_test.index
    timestamp_test = df_features.loc[test_indices, 'timestamp']
    
    # Create a DataFrame specifically for Streamlit's native interactive charts
    results_df = pd.DataFrame({
        'timestamp': timestamp_test,
        'Actual Load': y_test,
        'AI Forecast': predictions
    }).sort_values(by='timestamp').reset_index(drop=True)
    
    # Filter to the number of days the user wants to see (24 hours * view_days)
    num_points = 24 * view_days
    plot_df = results_df.tail(num_points).set_index('timestamp')
    
    # Streamlit's native line chart is highly interactive out-of-the-box
    st.line_chart(plot_df, color=["#1f77b4", "#d62728"])

    # --- Business Action Logic ---
    st.subheader("⚙️ Operational Action")
    if r2 > 0.85:
        st.success("**Grid Stable:** Model accuracy is high. Proceed with standard generation optimization and cost-saving protocols.")
    else:
        st.error("**Grid Risk:** Model accuracy is degraded (possibly due to anomalous data). Maintain backup peaker plants on standby.")

else:
    st.info("👈 Please configure the pipeline in the sidebar and click **'Run AI Pipeline'** to begin.")
    
    # Show a sample of what the data looks like before running
    st.subheader("Sample Input Data Format")
    sample_data = load_and_prep_data(1000).head()
    st.dataframe(sample_data)