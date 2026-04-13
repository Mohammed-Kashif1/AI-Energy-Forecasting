
# ⚡ AI-Powered Energy Consumption Forecasting System



An end-to-end Machine Learning pipeline and interactive web dashboard designed to forecast hourly industrial energy consumption. This project simulates a real-world smart grid analytics tool, enabling data-driven decisions to optimize energy generation and reduce operational costs.

---

## 📸 Interactive Dashboard Demo

![Dashboard Demo](images/forecast_vs_actual.png)

---

## 🌍 Overview & Problem Statement
Electricity grid stability relies on perfectly matching power generation with power consumption in real-time. 
* **Over-generation** leads to wasted resources and unnecessary carbon emissions.
* **Under-generation** forces utilities to dispatch expensive "peaker plants" or risk blackouts.

**The Solution:** This project utilizes an AI-driven time-series forecasting system to predict future energy demand based on historical patterns, daily cycles, and seasonal variations. 

### Industry Relevance
Accurate forecasting is a critical requirement for:
* **Smart Cities & Electricity Boards:** Balancing grid loads and purchasing wholesale power efficiently.
* **Manufacturing Plants:** Scheduling energy-intensive operations during off-peak hours.
* **Renewable Energy Integration:** Managing the intermittency of solar and wind generation.

---

## 🛠️ Tech Stack & Architecture

* **Language:** Python
* **Web Framework:** Streamlit
* **Machine Learning:** Scikit-Learn (Random Forest Regressor) / TensorFlow (LSTM)
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn

### System Architecture Flow
1. **Data Acquisition:** Generation of a realistic, synthesized hourly time-series dataset simulating corporate energy loads.
2. **Preprocessing & Feature Engineering:** Handling datetime indexing, extracting cyclic time features (hour, day, month), and engineering rolling/lag features.
3. **Model Training:** Chronological train/test splitting to prevent data leakage, followed by model fitting.
4. **Interactive UI:** A Streamlit frontend that allows users to adjust dataset size, model parameters, and visualize the forecasted vs. actual load.

---

## 📊 The Dataset
Because real corporate grid data is highly proprietary, this project features a custom data synthesis module. The data accurately simulates:
* **Base Loads:** Minimum operational energy required.
* **Sinusoidal Daily Cycles:** Peak usage during daytime/business hours.
* **Weekly Patterns:** High consumption on weekdays, drops during weekends.
* **Seasonal Dependencies:** Surges in summer (cooling) and winter (heating).

---

## 💻 Installation & Usage

To run this project locally on your machine:

**1. Clone the repository**
```bash
git clone [https://github.com/YOUR-USERNAME/AI-Energy-Forecasting-System.git](https://github.com/YOUR-USERNAME/AI-Energy-Forecasting-System.git)
cd AI-Energy-Forecasting-System
2. Create a virtual environment

Bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies

Bash
pip install -r requirements.txt
4. Run the Streamlit Dashboard

Bash
streamlit run app.py
The app will automatically open in your browser at http://localhost:8501.


📈 Results & Evaluation
The forecasting model is evaluated using strict industry-standard metrics on unseen test data:

R² Score (Coefficient of Determination): consistently > 0.90, indicating the model successfully captures over 90% of the variance in energy consumption patterns.

RMSE (Root Mean Squared Error): Provides the average prediction error in raw kWh, allowing for direct financial impact analysis.

When simulated through the UI, the system accurately outputs Operational Actions (e.g., "Grid Stable: Optimize Generation" vs. "Grid Risk: Dispatch Backup") based on real-time accuracy thresholds.

Built by MOHAMMED KASHIF HUSSAIN  | Let's connect on LinkedIn- linkedin.com/in/mohammedkashif18