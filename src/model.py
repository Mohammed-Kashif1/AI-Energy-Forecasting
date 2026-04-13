from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import joblib
import os

def train_forecasting_model(df, target_col='consumption_kwh'):
    """
    Trains a Random Forest Regressor to forecast energy consumption.
    Splits data chronologically (train/test) to validate forecasting performance.
    """
    print("Training model...")
    # Define features (X) and target (y)
    # Exclude timestamp (not a numeric feature) and the target column itself
    X = df.drop(columns=[target_col, 'timestamp'])
    y = df[target_col]

    # Chronological Split (CRITICAL for time-series: don't shuffle!)
    # Train on first 80%, test on the remaining 20%
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

    # Initialize and train the Random Forest model
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    print("Model training complete.")
    return model, X_test, y_test

def evaluate_model(model, X_test, y_test):
    """
    Calculates key metrics (RMSE, R2) to assess forecasting accuracy.
    """
    print("Evaluating model...")
    predictions = model.predict(X_test)
    
    # RMSE: Shows average prediction error in the same units as consumption (kWh)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    
    # R-squared: Shows the proportion of variance explained by the model (0 to 1)
    r2 = r2_score(y_test, predictions)
    
    print(f"Model Evaluation Metrics:\nRMSE: {rmse:.2f} kWh\nR2 Score: {r2:.2f}")
    return rmse, r2, predictions

def save_model(model, filename='random_forest_model.joblib', folder='models'):
    """
    Saves the trained model to a file for later use (Persistence).
    """
    if not os.path.exists(folder):
        os.makedirs(folder)
    path = os.path.join(folder, filename)
    joblib.dump(model, path)
    print(f"Model saved to: {path}")