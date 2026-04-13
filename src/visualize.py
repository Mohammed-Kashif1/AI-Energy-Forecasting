import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd

def plot_actual_vs_predicted(timestamp_test, y_test, predictions, num_points=168, folder='images'):
    """
    Generates a line plot comparing actual vs. predicted consumption.
    num_points=168 restricts the view to one week (hourly) for clarity.
    """
    print("Generating visualization...")
    if not os.path.exists(folder):
        os.makedirs(folder)
        
    results_df = pd.DataFrame({
        'timestamp': timestamp_test,
        'Actual': y_test,
        'Predicted': predictions
    }).sort_values(by='timestamp').reset_index(drop=True)

    # Select only the last 'num_points' for the chart
    plot_df = results_df.tail(num_points)

    plt.figure(figsize=(14, 7))
    sns.lineplot(data=plot_df, x='timestamp', y='Actual', label='Actual Consumption', color='blue', alpha=0.6)
    sns.lineplot(data=plot_df, x='timestamp', y='Predicted', label='Forecasted Demand', color='red', linestyle='--')
    
    plt.title('Energy Consumption: Actual vs. AI Forecast (One Week View)')
    plt.xlabel('Date & Hour')
    plt.ylabel('Consumption (kWh)')
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    
    # Save the plot for GitHub README documentation
    save_path = os.path.join(folder, 'forecast_vs_actual.png')
    plt.savefig(save_path)
    print(f"Visualization saved to: {save_path}")
    plt.show()