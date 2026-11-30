
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

def load_data():
    """
    Load Delta's historical fuel data and jet fuel price data
    
    Returns:
        delta_data: DataFrame with annual Delta fuel metrics
        fuel_prices: DataFrame with monthly jet fuel spot prices
    """
    # Load Delta's annual data from 10-K filings
    delta_data = pd.read_csv('delta_fuel_data.csv')
    
    # Load monthly jet fuel spot prices
    fuel_prices = pd.read_csv('jet_fuel_prices.csv')
    fuel_prices['Date'] = pd.to_datetime(fuel_prices['Date'])
    
    return delta_data, fuel_prices


def calculate_risk_metrics(delta_data, fuel_prices):
    """
    Calculate key risk metrics for fuel price exposure
    
    Economic Reasoning:
    - Volatility measures price uncertainty (higher = more risk)
    - Operating leverage shows how sensitive profits are to cost changes
    - Fuel cost as % of revenue shows exposure magnitude
    
    Returns:
        Dictionary with key risk metrics
    """
    # Calculate fuel price volatility (standard deviation)
    price_volatility = fuel_prices['Price_Per_Gallon'].std()
    
    # Calculate coefficient of variation (volatility relative to mean)
    price_mean = fuel_prices['Price_Per_Gallon'].mean()
    cv = price_volatility / price_mean
    
    # Calculate operating leverage for latest year (2024)
    latest_year = delta_data[delta_data['Year'] == 2024].iloc[0]
    fuel_cost_pct_revenue = (latest_year['Total_Cost_Millions'] / 
                             latest_year['Operating_Revenue_Millions']) * 100
    
    # Calculate how much operating income changes with $1 fuel price change
    gallons = latest_year['Gallons_Millions']
    cost_per_dollar_change = gallons 
    
    # Operating income sensitivity: % of operating income at risk per $1 fuel change
    operating_income = latest_year['Operating_Income_Millions']
    operating_income_sensitivity = (cost_per_dollar_change / operating_income) * 100
    
    metrics = {
        'price_volatility': price_volatility,
        'coefficient_of_variation': cv,
        'fuel_cost_pct_revenue': fuel_cost_pct_revenue,
        'cost_per_dollar_change': cost_per_dollar_change,
        'operating_income_sensitivity': operating_income_sensitivity,
        'min_price': fuel_prices['Price_Per_Gallon'].min(),
        'max_price': fuel_prices['Price_Per_Gallon'].max(),
        'price_range': fuel_prices['Price_Per_Gallon'].max() - fuel_prices['Price_Per_Gallon'].min()
    }
    
    return metrics


def monte_carlo_fuel_price(current_price, volatility, drift, years=1, 
                           simulations=10000, monthly_steps=12):
    """
    Simple Monte Carlo simulation for future fuel prices
    Uses Geometric Brownian Motion (standard for commodity prices)
    
    Economic Reasoning:
    - Fuel prices follow random walk with drift (trend) and volatility
    - We simulate many possible future paths to understand risk
    - This captures both upside and downside scenarios
    """
    dt = 1/monthly_steps  
    n_steps = int(years * monthly_steps)
    
    final_prices = np.zeros(simulations)
    
    for i in range(simulations):
        price = current_price
        
        for step in range(n_steps):
           
            shock = np.random.normal(0, 1)
            
            # Geometric Brownian Motion formula
            # New Price = Old Price * exp(drift*dt + volatility*sqrt(dt)*shock)
            price = price * np.exp((drift - 0.5*volatility**2)*dt + 
                                   volatility*np.sqrt(dt)*shock)
        
        final_prices[i] = price
    
    return final_prices

def calculate_var_cvar(results, confidence=0.95):
    
    var = np.percentile(results, confidence * 100)
    
    cvar = results[results >= var].mean()
    
    return var, cvar

def scenario_analysis(base_data, scenarios):
    results = []
    
    # Economic assumption: Price elasticity of demand = -1.2
    # Meaning: 10% fare increase → 12% demand decrease
    demand_elasticity = -1.2
    
    for scenario_name, fuel_price in scenarios.items():

        fuel_cost = fuel_price * base_data['gallons']
        fuel_cost_change = fuel_cost - base_data['base_fuel_cost']
        
        fare_increase_pct = fuel_cost_change / base_data['revenue']
        
        demand_change_pct = fare_increase_pct * demand_elasticity
        
        new_revenue = base_data['revenue'] * (1 + demand_change_pct)
        
        operating_income = new_revenue - fuel_cost - base_data['other_costs']
        
        operating_margin = (operating_income / new_revenue) * 100
        
        results.append({
            'Scenario': scenario_name,
            'Fuel_Price': fuel_price,
            'Fuel_Cost_M': fuel_cost,
            'Revenue_M': new_revenue,
            'Operating_Income_M': operating_income,
            'Operating_Margin_Pct': operating_margin
        })
    
    return pd.DataFrame(results)

def plot_historical_trends(delta_data, fuel_prices):
    """
    Create comprehensive visualization of historical trends
    """
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Delta Airlines Fuel Risk Analysis (2022-2024)', 
                 fontsize=16, fontweight='bold')
    
    ax1 = axes[0, 0]
    ax1.plot(fuel_prices['Date'], fuel_prices['Price_Per_Gallon'], 
             linewidth=2, color='darkblue', label='Spot Price')
    
    mean_price = fuel_prices['Price_Per_Gallon'].mean()
    ax1.axhline(mean_price, color='green', linestyle='--', 
                label=f'Mean: ${mean_price:.2f}')
    
    std_price = fuel_prices['Price_Per_Gallon'].std()
    ax1.fill_between(fuel_prices['Date'], 
                     mean_price - std_price, 
                     mean_price + std_price,
                     alpha=0.2, color='gray', label='±1 Std Dev')
    
    ax1.set_title('Jet Fuel Spot Prices (Monthly)', fontweight='bold')
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Price ($/Gallon)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    ax2 = axes[0, 1]
    colors = ['#d62728', '#ff7f0e', '#2ca02c']
    bars = ax2.bar(delta_data['Year'], delta_data['Pct_Of_OpEx'], 
                   color=colors, edgecolor='black', linewidth=1.5)
    ax2.set_title('Fuel as % of Operating Expenses', fontweight='bold')
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Percentage (%)')
    ax2.set_ylim(0, 30)
    
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    ax3 = axes[1, 0]
    operating_margin = (delta_data['Operating_Income_Millions'] / 
                       delta_data['Operating_Revenue_Millions']) * 100
    ax3.plot(delta_data['Year'], operating_margin, marker='o', 
             linewidth=3, markersize=10, color='darkgreen')
    ax3.fill_between(delta_data['Year'], 0, operating_margin, 
                     alpha=0.3, color='green')
    ax3.set_title('Operating Margin Trend', fontweight='bold')
    ax3.set_xlabel('Year')
    ax3.set_ylabel('Operating Margin (%)')
    ax3.grid(True, alpha=0.3)
    
    for i, (year, margin) in enumerate(zip(delta_data['Year'], operating_margin)):
        ax3.annotate(f'{margin:.1f}%', 
                    xy=(year, margin), 
                    xytext=(0, 10), 
                    textcoords='offset points',
                    ha='center', fontweight='bold')
    
    ax4 = axes[1, 1]
    x = delta_data['Total_Cost_Millions']
    y = delta_data['Operating_Income_Millions']
    ax4.scatter(x, y, s=200, c=delta_data['Year'], cmap='viridis', 
                edgecolors='black', linewidth=2)
    
    for i, year in enumerate(delta_data['Year']):
        ax4.annotate(str(year), (x.iloc[i], y.iloc[i]), 
                    ha='center', va='center', fontweight='bold', color='white')
    
    ax4.set_title('Fuel Cost vs Operating Income', fontweight='bold')
    ax4.set_xlabel('Total Fuel Cost ($ Millions)')
    ax4.set_ylabel('Operating Income ($ Millions)')
    ax4.grid(True, alpha=0.3)
    
    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    ax4.plot(x, p(x), "r--", alpha=0.8, linewidth=2, label='Trend')
    ax4.legend()
    
    plt.tight_layout()
    plt.savefig('outputs/historical_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/historical_analysis.png")
    return fig

def plot_monte_carlo_results(simulated_prices, current_price, var_95, cvar_95):
    """
    Visualize Monte Carlo simulation results
    """
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle('Monte Carlo Simulation: Future Fuel Price Risk', 
                 fontsize=16, fontweight='bold')
    
    ax1 = axes[0]
    n, bins, patches = ax1.hist(simulated_prices, bins=50, 
                                 color='skyblue', edgecolor='black', 
                                 alpha=0.7, density=True)
    
    ax1.axvline(current_price, color='green', linestyle='--', 
                linewidth=2, label=f'Current Price: ${current_price:.2f}')
    
    ax1.axvline(var_95, color='orange', linestyle='--', 
                linewidth=2, label=f'95% VaR: ${var_95:.2f}')
    
    ax1.axvline(cvar_95, color='red', linestyle='--', 
                linewidth=2, label=f'95% CVaR: ${cvar_95:.2f}')
    
    for i, patch in enumerate(patches):
        if bins[i] >= var_95:
            patch.set_facecolor('red')
            patch.set_alpha(0.4)
    
    ax1.set_title('Simulated Price Distribution (1-Year Horizon)', fontweight='bold')
    ax1.set_xlabel('Fuel Price ($/Gallon)')
    ax1.set_ylabel('Probability Density')
    ax1.legend(loc='upper right')
    ax1.grid(True, alpha=0.3)
    
    ax2 = axes[1]
    percentiles = [5, 10, 25, 50, 75, 90, 95, 99]
    percentile_values = [np.percentile(simulated_prices, p) for p in percentiles]
    
    colors_bar = ['green' if p <= 50 else 'orange' if p <= 90 else 'red' 
                  for p in percentiles]
    bars = ax2.barh(percentiles, percentile_values, color=colors_bar, 
                    edgecolor='black', linewidth=1.5)
    
    ax2.axvline(current_price, color='blue', linestyle='--', 
                linewidth=2, label=f'Current: ${current_price:.2f}')
    
    ax2.set_title('Price Percentiles', fontweight='bold')
    ax2.set_xlabel('Fuel Price ($/Gallon)')
    ax2.set_ylabel('Percentile')
    
    for i, (p, v) in enumerate(zip(percentiles, percentile_values)):
        ax2.text(v, p, f'  ${v:.2f}', va='center', fontweight='bold')
    
    ax2.legend()
    ax2.grid(True, alpha=0.3, axis='x')
    
    plt.tight_layout()
    plt.savefig('outputs/monte_carlo_simulation.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/monte_carlo_simulation.png")
    return fig

def plot_scenario_analysis(scenario_results):
    """
    Visualize scenario analysis results
    """
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle('Scenario Analysis: Impact on Financial Performance', 
                 fontsize=16, fontweight='bold')
    
    color_map = {
        'Bull (Low Fuel)': 'green',
        'Base Case': 'blue',
        'Bear (High Fuel)': 'orange',
        'Extreme Crisis': 'red'
    }
    colors = [color_map[s] for s in scenario_results['Scenario']]
    
    ax1 = axes[0]
    bars = ax1.bar(range(len(scenario_results)), 
                   scenario_results['Operating_Income_M'],
                   color=colors, edgecolor='black', linewidth=2)
    ax1.set_xticks(range(len(scenario_results)))
    ax1.set_xticklabels(scenario_results['Scenario'], rotation=15, ha='right')
    ax1.set_title('Operating Income by Scenario', fontweight='bold')
    ax1.set_ylabel('Operating Income ($ Millions)')
    ax1.grid(True, alpha=0.3, axis='y')
    
    for i, (bar, row) in enumerate(zip(bars, scenario_results.itertuples())):
        height = bar.get_height()
        
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:.0f}M', ha='center', va='bottom', fontweight='bold')
        
        ax1.text(bar.get_x() + bar.get_width()/2., 0,
                f'${row.Fuel_Price:.2f}/gal', ha='center', va='top', 
                fontsize=8, style='italic')
    
    
    ax2 = axes[1]
    bars = ax2.bar(range(len(scenario_results)), 
                   scenario_results['Operating_Margin_Pct'],
                   color=colors, edgecolor='black', linewidth=2)
    ax2.set_xticks(range(len(scenario_results)))
    ax2.set_xticklabels(scenario_results['Scenario'], rotation=15, ha='right')
    ax2.set_title('Operating Margin by Scenario', fontweight='bold')
    ax2.set_ylabel('Operating Margin (%)')
    ax2.axhline(0, color='black', linewidth=1)
    ax2.grid(True, alpha=0.3, axis='y')
    
    
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', 
                va='bottom' if height > 0 else 'top', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('outputs/scenario_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/scenario_analysis.png")
    return fig


def print_risk_summary(metrics, var_95, cvar_95, current_price, scenario_results):
    """
    Print executive summary of risk analysis
    """
    print("\n" + "="*70)
    print("DELTA AIRLINES FUEL RISK ANALYSIS - EXECUTIVE SUMMARY")
    print("="*70)
    
    print("\n1. FUEL PRICE VOLATILITY")
    print("-" * 70)
    print(f"Current Price:           ${current_price:.2f}/gallon")
    print(f"3-Year Average:          ${metrics['min_price']+(metrics['max_price']-metrics['min_price'])/2:.2f}/gallon")
    print(f"Price Range:             ${metrics['min_price']:.2f} - ${metrics['max_price']:.2f}")
    print(f"Volatility (Std Dev):    ${metrics['price_volatility']:.2f}")
    print(f"Coefficient of Variation: {metrics['coefficient_of_variation']:.2%}")
    
    print("\n2. FINANCIAL EXPOSURE (2024 Data)")
    print("-" * 70)
    print(f"Fuel Cost as % of Revenue:     {metrics['fuel_cost_pct_revenue']:.1f}%")
    print(f"Cost Impact per $1 Price Change: ${metrics['cost_per_dollar_change']:.0f}M")
    print(f"Operating Income Sensitivity:    {metrics['operating_income_sensitivity']:.1f}%")
    print(f"  → A $1/gallon price increase reduces operating income by {metrics['operating_income_sensitivity']:.1f}%")
    
    print("\n3. RISK METRICS (Monte Carlo Simulation)")
    print("-" * 70)
    print(f"95% Value at Risk (VaR):   ${var_95:.2f}/gallon")
    print(f"  → 95% confident price won't exceed this level")
    print(f"95% Conditional VaR (CVaR): ${cvar_95:.2f}/gallon")
    print(f"  → If prices exceed VaR, expected price is ${cvar_95:.2f}")
    print(f"Upside Risk from Current:   ${var_95 - current_price:.2f} (+{((var_95/current_price)-1)*100:.1f}%)")
    
    print("\n4. SCENARIO ANALYSIS RESULTS")
    print("-" * 70)
    for _, row in scenario_results.iterrows():
        print(f"{row['Scenario']:20s}: Op Income = ${row['Operating_Income_M']:6.0f}M, "
              f"Margin = {row['Operating_Margin_Pct']:5.1f}%")
    
    print("\n5. KEY ECONOMIC INSIGHTS")
    print("-" * 70)
    print("• High Operating Leverage: Delta's profits are highly sensitive to fuel costs")
    print("• Limited Hedging: Only Monroe inventory is hedged, leaving significant exposure")
    print("• Price Pass-Through Limited: Demand elasticity constrains fare increases")
    print("• Improving Trend: Operating margins improving despite fuel cost pressures")
    
    print("\n" + "="*70 + "\n")


def main():
    """
    Main execution function - runs the complete analysis
    """
    print("\n" + "="*70)
    print("DELTA AIRLINES FUEL RISK ANALYSIS")
    print("="*70 + "\n")
    
    import os
    os.makedirs('outputs', exist_ok=True)
    
    print("Step 1: Loading data...")
    delta_data, fuel_prices = load_data()
    print(f"✓ Loaded {len(delta_data)} years of Delta data")
    print(f"✓ Loaded {len(fuel_prices)} months of fuel prices")
    
    print("\nStep 2: Calculating risk metrics...")
    metrics = calculate_risk_metrics(delta_data, fuel_prices)
    print("✓ Risk metrics calculated")
    
    print("\nStep 3: Running Monte Carlo simulation (10,000 scenarios)...")
    current_price = fuel_prices['Price_Per_Gallon'].iloc[-1]  
    volatility = metrics['price_volatility']
    drift = 0  
    
    simulated_prices = monte_carlo_fuel_price(
        current_price=current_price,
        volatility=volatility,
        drift=drift,
        years=1,
        simulations=10000
    )
    
    var_95, cvar_95 = calculate_var_cvar(simulated_prices, confidence=0.95)
    print("✓ Monte Carlo simulation complete")
    
    print("\nStep 4: Running scenario analysis...")
    latest_year = delta_data[delta_data['Year'] == 2024].iloc[0]
    
    base_params = {
        'revenue': latest_year['Operating_Revenue_Millions'],
        'gallons': latest_year['Gallons_Millions'],
        'base_fuel_cost': latest_year['Total_Cost_Millions'],
        'other_costs': (latest_year['Operating_Revenue_Millions'] - 
                       latest_year['Operating_Income_Millions'] - 
                       latest_year['Total_Cost_Millions'])
    }
    
    scenarios = {
        'Bull (Low Fuel)': 2.00,      # Optimistic
        'Base Case': current_price,    # Current price
        'Bear (High Fuel)': 3.25,      # Pessimistic
        'Extreme Crisis': 4.00         # Crisis scenario
    }
    
    scenario_results = scenario_analysis(base_params, scenarios)
    print("✓ Scenario analysis complete")
    
    print("\nStep 5: Creating visualizations...")
    plot_historical_trends(delta_data, fuel_prices)
    plot_monte_carlo_results(simulated_prices, current_price, var_95, cvar_95)
    plot_scenario_analysis(scenario_results)
    print("✓ All visualizations saved to outputs/ folder")
    
    print_risk_summary(metrics, var_95, cvar_95, current_price, scenario_results)
    
    print("Step 6: Saving results...")
    scenario_results.to_csv('outputs/scenario_results.csv', index=False)
   
    sim_stats = pd.DataFrame({
        'Metric': ['Mean', 'Median', '5th Percentile', '95th Percentile', 
                   'VaR 95%', 'CVaR 95%', 'Std Dev'],
        'Value': [simulated_prices.mean(), np.median(simulated_prices),
                 np.percentile(simulated_prices, 5), np.percentile(simulated_prices, 95),
                 var_95, cvar_95, simulated_prices.std()]
    })
    sim_stats.to_csv('outputs/simulation_statistics.csv', index=False)
    print("✓ Results saved to CSV files")
    
    print("\n" + "="*70)
    print("ANALYSIS COMPLETE!")
    print("="*70)
    print("\nFiles created:")
    print("  • outputs/historical_analysis.png")
    print("  • outputs/monte_carlo_simulation.png")
    print("  • outputs/scenario_analysis.png")
    print("  • outputs/scenario_results.csv")
    print("  • outputs/simulation_statistics.csv")
    print("\n")


if __name__ == "__main__":
    main()
