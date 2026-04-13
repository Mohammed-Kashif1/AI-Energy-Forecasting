import os
from src.data_loader import generate_synthetic_data, preprocess_data
from src.features import engineer_features
from src.model import train_forecasting_model, evaluate_model, save_model
from src.visualize import plot_actual_vs_predicted

def main():
    print("--- Starting AI-Powered Energy Forecasting Pipeline ---")
    
    # 1. Ensure output folders exist
    for folder in ['data', 'models', 'images', 'outputs']:
        if not os.path.exists(folder):
            os.makedirs(folder)

    # 2. Data Acquisition
    # Create synthetic data (replicates real corporate use case without needing access)
    df_raw = generate_synthetic_data()
    df_raw.to_csv('data/synthetic_energy_data.csv', index=False)
    print("Data synthesized and saved.")

    # 3. Preprocessing
    df_cleaned = preprocess_data(df_raw)

    # 4. Feature Engineering
    df_features = engineer_features(df_cleaned)

    # 5. Model Training
    model, X_test, y_test = train_forecasting_model(df_features)

    # 6. Evaluation
    rmse, r2, predictions = evaluate_model(model, X_test, y_test)

    # 7. Persistence (Save the trained model)
    save_model(model)

    # 8. Visualization
    # Link timestamps back to X_test for proper plotting
    test_indices = X_test.index
    timestamp_test = df_features.loc[test_indices, 'timestamp']
    plot_actual_vs_predicted(timestamp_test, y_test, predictions)

    print("--- Pipeline Execution Complete. Forecast Generated successfully! ---")

if __name__ == "__main__":
    main()