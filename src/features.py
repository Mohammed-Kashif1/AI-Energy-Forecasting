def engineer_features(df):
    """
    Creates new input features (X) derived from the raw 'timestamp' 
    and 'consumption_kwh' columns that help the model identify patterns.
    """
    print("Engineering features...")
    df_engineered = df.copy()
    
    # --- Time-Based Features ---
    # Model learns: "Is it night vs. day?"
    df_engineered['hour'] = df_engineered['timestamp'].dt.hour
    # Model learns: "Is it a weekday (usually higher energy usage) vs. weekend?"
    df_engineered['day_of_week'] = df_engineered['timestamp'].dt.dayofweek
    # Model learns: "Is it summer or winter?" (Seasonal loads)
    df_engineered['month'] = df_engineered['timestamp'].dt.month
    
    # --- Lag-Based Features ---
    # "What was the consumption 1 hour ago?" (Short-term trend)
    df_engineered['lag_1h'] = df_engineered['consumption_kwh'].shift(1)
    
    # --- Rolling Window Features ---
    # "What was the average consumption over the last 6 hours?" (Smooths noise)
    df_engineered['rolling_mean_6h'] = df_engineered['consumption_kwh'].rolling(window=6).mean()

    # CRITICAL STEP for Lag/Rolling: Shift and Rolling generate NaN for initial rows. We must drop them.
    df_engineered = df_engineered.dropna().reset_index(drop=True)
    
    print(f"Feature engineering complete. Shape: {df_engineered.shape}")
    return df_engineered