import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import os
from datetime import datetime

# --- Configuration for File Output and Monte Carlo Simulation ---
OUTPUT_DIR = 'delta_fx_analysis'
NOW_STR = datetime.now().strftime("%Y%m%d_%H%M%S")
N_SIMULATIONS = 10000  # Number of Monte Carlo paths
PROJECTION_DAYS = 252  # Trading days for 2025 projection
CONFIDENCE_LEVEL = 0.95 # VaR Confidence Level (95%)

# Create the output directory if it doesn't exist
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)
    print(f"Created output directory: {OUTPUT_DIR}")

# --- 1. Simulated Historical Data Generation (2022-2024) ---
# NOTE: In a real-world scenario, the daily FX data (df_rates) and the
# annual exposure data (historic_exposure) would be pulled from SEC filings.
dates = pd.date_range(start='2022-01-01', periods=756, freq='D')
np.random.seed(42)

# Simulated FX Rates (USD/Foreign Currency - e.g., 1.08 USD per EUR)
initial_rates = {'EUR': 1.08, 'GBP': 1.25, 'JPY': 0.0068}
df_rates = pd.DataFrame(index=dates)

# Simulate daily returns for historical path
vol_factors = {'EUR': 0.08, 'GBP': 0.10, 'JPY': 0.15}
drift_factors = {'EUR': 0.005, 'GBP': 0.01, 'JPY': -0.05}

for currency, initial_rate in initial_rates.items():
    mu = drift_factors[currency] / 252
    sigma = vol_factors[currency] / np.sqrt(252)
    
    returns = np.random.normal(mu, sigma, size=len(dates))
    price_path = initial_rate * np.exp(np.cumsum(returns))
    df_rates[f'FX_{currency}_USD'] = price_path

# Get the last known rate for 2024 (start of 2025 projection)
LATEST_RATES = df_rates.iloc[-1].to_dict()

# Simulated Annual Net FX Exposure (USD Mn) for Historical Analysis
historic_exposure = pd.DataFrame({
    'Year': [2022, 2023, 2024],
    # Total Net FX Exposure (USD Mn) - A simplification of Delta's total foreign currency risk portfolio
    'Net_FX_Exposure_Mn': [600, 750, 850], 
    # Simulated Historical FX Loss/Gain (USD Mn) due to rate changes
    'FX_Gain_Loss_Mn': [-25, 10, -15] 
}).set_index('Year')

# Exposure for 2025 Projection (Simplified: based on 2024 value)
EXPOSURE = {
    'EUR': 500,  
    'GBP': 250,  
    'JPY': 100,  
}
TOTAL_EXPOSURE_MN = sum(EXPOSURE.values())

print("### Delta Airlines Comprehensive FX Risk Analysis (Historic & Monte Carlo) ###\n")

# --- 2. Historical Analysis (2022, 2023, 2024) ---

print("## 📈 2a. Historical Net FX Exposure & Impact (2022-2024) ##")
print(historic_exposure)
print("\n---")

# Store Historical Analysis
historic_path = os.path.join(OUTPUT_DIR, f'fx_historic_analysis_{NOW_STR}.csv')
historic_exposure.to_csv(historic_path)
print(f"✅ Saved Historical Analysis to: {historic_path}")


# --- 3. Volatility and Correlation Estimation (For GBM) ---

log_returns_daily = np.log(df_rates / df_rates.shift(1)).dropna()
DAILY_DRIFT = log_returns_daily.mean()
DAILY_VOLATILITY = log_returns_daily.std()
annualized_volatility = DAILY_VOLATILITY * np.sqrt(252)
correlation_matrix = log_returns_daily.corr()

# Store Volatility and Correlation (omitted print for brevity)
volatility_df = (annualized_volatility * 100).round(4).to_frame(name='Annualized_Volatility_Perc')
volatility_path = os.path.join(OUTPUT_DIR, f'fx_annualized_volatility_{NOW_STR}.csv')
volatility_df.to_csv(volatility_path)
correlation_path = os.path.join(OUTPUT_DIR, f'fx_correlation_matrix_{NOW_STR}.csv')
correlation_matrix.round(4).to_csv(correlation_path)

# --- 4. Geometric Brownian Motion (GBM) for 2025 Projection ---

def gbm_projection(S0, mu, sigma, N, I, dt):
    """Simulates I paths for a price S over N steps using GBM."""
    drift = (mu - 0.5 * sigma**2) * dt
    diffusion = sigma * np.sqrt(dt) * np.random.standard_normal((N, I))
    log_returns = drift + diffusion
    log_paths = np.cumsum(log_returns, axis=0)
    simulated_paths = S0 * np.exp(log_paths)
    return simulated_paths

# Run GBM simulation for each currency
T = 1.0 / 252 # Step size is one trading day
simulated_fx_rates = {}
for currency in ['EUR', 'GBP', 'JPY']:
    S0 = LATEST_RATES[f'FX_{currency}_USD']
    mu = DAILY_DRIFT[f'FX_{currency}_USD']
    sigma = DAILY_VOLATILITY[f'FX_{currency}_USD']
    simulated_paths = gbm_projection(S0, mu, sigma, PROJECTION_DAYS, N_SIMULATIONS, T)
    simulated_fx_rates[currency] = simulated_paths

# --- 5. Monte Carlo VaR and CVaR for 2025 ---

final_projected_rates = pd.DataFrame({c: simulated_fx_rates[c][-1, :] for c in ['EUR', 'GBP', 'JPY']})

pnl_change_mn = 0
for currency, exposure_mn in EXPOSURE.items():
    initial_rate = LATEST_RATES[f'FX_{currency}_USD']
    pnl_change_mn += exposure_mn * (final_projected_rates[currency] - initial_rate)

losses_mn = -pnl_change_mn
VaR_95 = losses_mn.quantile(CONFIDENCE_LEVEL).round(2)
tail_losses = losses_mn[losses_mn > VaR_95]
CVaR_95 = tail_losses.mean().round(2)

# Store VaR/CVaR Summary
var_path = os.path.join(OUTPUT_DIR, f'fx_var_cvar_mc_{NOW_STR}.txt')
with open(var_path, 'w') as f:
    f.write(f"--- Delta Airlines Monte Carlo FX Risk Summary (2025 Projection) ---\n")
    f.write(f"Confidence Level: {CONFIDENCE_LEVEL*100:.0f}%\n")
    f.write(f"Total Projected Net FX Exposure: ${TOTAL_EXPOSURE_MN:.2f} Mn\n")
    f.write("-------------------------------------------------------------------\n")
    f.write(f"95% Value-at-Risk (VaR): ${VaR_95:.2f} Mn\n")
    f.write(f"95% Conditional VaR (CVaR): ${CVaR_95:.2f} Mn\n")
print(f"✅ Saved Monte Carlo VaR/CVaR Summary to: {var_path}")

# --- 6. Graph Generation (Historical & Projection Trends) ---

# Prepare data for line graph
trend_data = historic_exposure[['Net_FX_Exposure_Mn']].copy()
# Add 2025 Projection for exposure (using the simplified total exposure)
trend_data.loc[2025] = TOTAL_EXPOSURE_MN

# Plotting the historical and projected FX exposure trend
plt.figure(figsize=(10, 6))

# Historical Data
plt.plot(trend_data.index[:-1], trend_data['Net_FX_Exposure_Mn'][:-1],
         'o-', color='darkgreen', label='Historical Net FX Exposure (2022-2024)')

# Projection (from 2024 to 2025)
plt.plot(trend_data.index[-2:], trend_data['Net_FX_Exposure_Mn'][-2:],
         '--', color='red', label='2025 Projection')

# Monte Carlo VaR as a point of comparison (normalized to a yearly max loss proxy)
# We show the maximum potential loss (VaR) relative to the exposure size
plt.plot(2025, VaR_95, 's', color='blue', markersize=8, label=f'95% VaR: ${VaR_95:.2f} Mn')
plt.annotate(f'VaR', (2025, VaR_95), textcoords="offset points", xytext=(-20,10), ha='center', color='blue')


plt.title('✈️ Delta Airlines Net FX Exposure Trend & 2025 VaR', fontsize=14)
plt.xlabel('Year')
plt.ylabel('Net FX Exposure / Risk (USD Millions)')
plt.xticks(trend_data.index)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()

# Save the Graph
graph_path = os.path.join(OUTPUT_DIR, f'fx_trend_analysis_graph_{NOW_STR}.png')
plt.savefig(graph_path)
plt.close()
print(f"✅ Saved FX Trend Analysis Graph to: {graph_path}")

# --- 7. Loss Distribution Graph (Monte Carlo VaR) ---

plt.figure(figsize=(10, 6))
plt.hist(losses_mn, bins=50, density=True, alpha=0.7, color='skyblue', label='Simulated Loss Distribution')
plt.axvline(VaR_95, color='red', linestyle='--', linewidth=2, label=f'95% VaR: ${VaR_95:.2f} Mn')
plt.axvline(CVaR_95, color='purple', linestyle=':', linewidth=2, label=f'95% CVaR: ${CVaR_95:.2f} Mn')

plt.title('2025 Projected FX Loss Distribution (Monte Carlo GBM)', fontsize=14)
plt.xlabel('FX Loss (USD Millions)')
plt.ylabel('Density')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
loss_dist_path = os.path.join(OUTPUT_DIR, f'fx_loss_distribution_mc_{NOW_STR}.png')
plt.savefig(loss_dist_path)
plt.close()
print(f"✅ Saved Loss Distribution Graph to: {loss_dist_path}")

print("\n---")
print(f"✨ All analysis files have been successfully generated and stored in the **{OUTPUT_DIR}** folder.")
print("")