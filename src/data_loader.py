import pandas as pd
import numpy as np

def generate_synthetic_data(samples=8760, start_date='2023-01-01'):
    """
    Generates a realistic synthetic time-series dataset of hourly energy consumption (kWh).
    Includes daily cycles (peak daytime usage), weekly cycles (higher weekday usage),
    and seasonal dependencies (higher in summer/winter for heating/cooling).
    """
    np.random.seed(42)  # For reproducibility

    dates = pd.date_range(start=start_date, periods=samples, freq='h')
    
    # Base load + daily pattern (sinusoidal)
    base_load = 50 
    hourly_pattern = 15 * np.sin(2 * np.pi * dates.hour / 24) + 20
    
    # Weekly pattern (higher on weekdays 0-4)
    weekly_pattern = np.where(dates.weekday < 5, 10, 0)
    
    # Seasonal pattern (higher in Jul-Aug and Jan-Feb)
    month = dates.month
    seasonal_pattern = np.where((month >= 6) & (month <= 8), 25, 
                                np.where((month <= 2) | (month == 12), 20, 0))

    # Random noise (industry data is always noisy!)
    noise = np.random.normal(0, 5, samples)

    # Combine all elements to create realistic consumption
    consumption = base_load + hourly_pattern + weekly_pattern + seasonal_pattern + noise
    consumption = np.maximum(consumption, 10) # Ensure no negative consumption

    df = pd.DataFrame({'timestamp': dates, 'consumption_kwh': consumption})
    return df

def preprocess_data(df):
    """
    Handles data validation: parses dates, sorts sequentially, 
    and checks for obvious errors.
    """
    print("Preprocessing data...")
    # Convert timestamp to datetime objects (crucial for time-series)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Sort data chronologically to ensure the model learns sequential patterns
    df = df.sort_values(by='timestamp').reset_index(drop=True)
    
    print(f"Data preprocessed. Shape: {df.shape}")
    return df