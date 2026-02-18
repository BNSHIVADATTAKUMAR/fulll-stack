"""
QUICK START GUIDE: Using the 285-Model GRIT Quant Engine
=========================================================

This guide shows how to access and use any of the 285 implemented models.
"""

# ============================================================================
# IMPORT THE REGISTRY
# ============================================================================

from lib.quant_model_registry import MODEL_REGISTRY, get_model, list_models, count_models
import numpy as np

print(f"Total models available: {count_models()}")
# Output: Total models available: 285


# ============================================================================
# 1. LIST ALL AVAILABLE CATEGORIES
# ============================================================================

categories = list(MODEL_REGISTRY.keys())
print(f"Available categories: {categories}")

# Output:
# ['MOMENTUM', 'TREND', 'VOLUME', 'STATISTICS', 'PATTERNS', 'RISK', 'PORTFOLIO', 'OPTIONS', 'ML', 'ECONOMETRIC']


# ============================================================================
# 2. VIEW MODELS IN A CATEGORY
# ============================================================================

# See all momentum indicators
momentum_models = MODEL_REGISTRY['MOMENTUM']
print(f"Momentum indicators: {list(momentum_models.keys())}")

# Output:
# ['RSI', 'STOCHASTIC', 'WILLIAMS_R', 'ROC', 'MOMENTUM', 'TRIX', ...]


# ============================================================================
# 3. GET A SPECIFIC MODEL
# ============================================================================

# Method 1: Direct access
rsi_func = MODEL_REGISTRY['MOMENTUM']['RSI']

# Method 2: Using helper function
rsi_func = get_model('MOMENTUM', 'RSI')


# ============================================================================
# 4. USE A MODEL
# ============================================================================

# Create sample price data
prices = np.array([100, 101, 102, 103, 102, 104, 105, 103, 102, 105, 
                   107, 108, 106, 109, 111, 110, 112, 114, 113, 115])

# Calculate RSI (14-period)
rsi_values = rsi_func(prices, period=14)
print(f"RSI values: {rsi_values}")


# ============================================================================
# 5. COMPLETE WORKFLOW EXAMPLES
# ============================================================================

# Example 1: Technical Analysis
print("\n" + "="*60)
print("EXAMPLE 1: Technical Analysis")
print("="*60)

prices = 100 * np.exp(np.cumsum(np.random.normal(0.001, 0.02, 252)))
high = prices * 1.01
low = prices * 0.99
close = prices
volume = np.random.lognormal(15, 1, 252)

# Get multiple indicators
sma20 = get_model('TREND', 'SMA')(prices, 20)
ema20 = get_model('TREND', 'EMA')(prices, 20)
rsi14 = get_model('MOMENTUM', 'RSI')(prices, 14)
macd = get_model('TREND', 'MACD')(prices, 12, 26, 9)
obv = get_model('VOLUME', 'OBV')(close, volume)

print(f"SMA(20): {sma20[-1]:.2f}")
print(f"EMA(20): {ema20[-1]:.2f}")
print(f"RSI(14): {rsi14[-1]:.2f}")
print(f"MACD: {macd}")
print(f"OBV: {obv[-1]:.0f}")


# Example 2: Risk Analysis
print("\n" + "="*60)
print("EXAMPLE 2: Risk Analysis")
print("="*60)

returns = np.diff(prices) / prices[:-1]

var_95 = get_model('RISK', 'VAR_HISTORICAL')(returns, 0.95)
cvar_95 = get_model('RISK', 'CVAR_HISTORICAL')(returns, 0.95)
sharpe = None  # Sharpe needs risk-free rate
sortino = get_model('RISK', 'SORTINO_RATIO')(returns, 0, 252)
max_dd = get_model('RISK', 'MAX_DRAWDOWN')(prices)

print(f"VaR (95%): {var_95:.4f}")
print(f"CVaR (95%): {cvar_95:.4f}")
print(f"Sortino Ratio: {sortino:.2f}")
print(f"Max Drawdown: {max_dd:.4f}")


# Example 3: Portfolio Optimization
print("\n" + "="*60)
print("EXAMPLE 3: Portfolio Optimization")
print("="*60)

# Create 5-asset portfolio returns
returns_5assets = np.random.multivariate_normal(
    mean=[0.0005] * 5,
    cov=np.eye(5) * 0.0004 + 0.0001,
    size=252
)

# Get optimal weights
min_var_weights = get_model('PORTFOLIO', 'MIN_VARIANCE')(returns_5assets)
max_sharpe_weights = get_model('PORTFOLIO', 'MAX_SHARPE')(returns_5assets)
risk_parity_weights = get_model('PORTFOLIO', 'RISK_PARITY')(returns_5assets)
kelly_weights = get_model('PORTFOLIO', 'KELLY_CRITERION')(returns_5assets)

print(f"Min Variance weights: {min_var_weights}")
print(f"Max Sharpe weights: {max_sharpe_weights}")
print(f"Risk Parity weights: {risk_parity_weights}")
print(f"Kelly weights: {kelly_weights}")


# Example 4: Options Pricing
print("\n" + "="*60)
print("EXAMPLE 4: Options Pricing")
print("="*60)

# Black-Scholes pricing
spot_price = 100
strike_price = 100
time_to_expiry = 1.0
risk_free_rate = 0.05
volatility = 0.2

call_price = get_model('OPTIONS', 'BS_CALL')(spot_price, strike_price, time_to_expiry, risk_free_rate, volatility)
put_price = get_model('OPTIONS', 'BS_PUT')(spot_price, strike_price, time_to_expiry, risk_free_rate, volatility)

# Greeks
delta = get_model('OPTIONS', 'DELTA_CALL')(spot_price, strike_price, time_to_expiry, risk_free_rate, volatility)
gamma = get_model('OPTIONS', 'GAMMA')(spot_price, strike_price, time_to_expiry, risk_free_rate, volatility)
theta = get_model('OPTIONS', 'THETA_CALL')(spot_price, strike_price, time_to_expiry, risk_free_rate, volatility)
vega = get_model('OPTIONS', 'VEGA')(spot_price, strike_price, time_to_expiry, risk_free_rate, volatility)

print(f"Call Price: {call_price:.2f}")
print(f"Put Price: {put_price:.2f}")
print(f"Delta: {delta:.4f}")
print(f"Gamma: {gamma:.4f}")
print(f"Theta: {theta:.4f}")
print(f"Vega: {vega:.4f}")


# Example 5: Machine Learning
print("\n" + "="*60)
print("EXAMPLE 5: Machine Learning Forecasting")
print("="*60)

# ARIMA forecast
arima_fcst = get_model('ML', 'ARIMA')(prices, 1, 0, 1)
print(f"ARIMA Forecast: {arima_fcst}")

# GARCH volatility
garch_vol = get_model('ML', 'GARCH')(returns, 0.01, 0.1, 0.85)
print(f"GARCH Volatility: {garch_vol}")

# LSTM forecast
lstm_fcst = get_model('ML', 'LSTM')(prices)
print(f"LSTM Forecast shape: {lstm_fcst.shape if hasattr(lstm_fcst, 'shape') else type(lstm_fcst)}")


# Example 6: Econometric Analysis
print("\n" + "="*60)
print("EXAMPLE 6: Econometric Analysis")
print("="*60)

# Vector Autoregression (VAR)
var_model = get_model('ECONOMETRIC', 'VAR')(returns_5assets, 2)
print(f"VAR Model: {var_model}")

# Seasonal Decomposition
decomp = get_model('ECONOMETRIC', 'SEASONAL_DECOMP')(prices, 12)
print(f"Seasonal Decomposition: {decomp}")

# HP Filter
hp_filtered = get_model('ECONOMETRIC', 'HP_FILTER')(prices, 1600)
print(f"HP Filtered trend: {hp_filtered[-1]:.2f}")


# ============================================================================
# 6. BATCH PROCESSING
# ============================================================================

print("\n" + "="*60)
print("EXAMPLE 7: Batch Processing Multiple Models")
print("="*60)

# Calculate all momentum indicators
results = {}
for model_name, model_func in MODEL_REGISTRY['MOMENTUM'].items():
    try:
        if model_name == 'RSI':
            result = model_func(prices, 14)
        elif model_name in ['STOCHASTIC', 'WILLIAMS_R', 'CCI']:
            result = model_func(high, low, close, 14)
        else:
            result = model_func(prices)
        
        results[model_name] = result
        print(f"✓ {model_name}: Calculated")
    except Exception as e:
        print(f"✗ {model_name}: Error - {str(e)[:30]}")

print(f"\nSuccessfully calculated {len(results)} momentum indicators")


# ============================================================================
# 7. ACCESSING MODEL INFORMATION
# ============================================================================

print("\n" + "="*60)
print("EXAMPLE 8: Model Metadata")
print("="*60)

from lib.quant_model_registry import MODEL_METADATA

print(f"Library Version: {MODEL_METADATA['version']}")
print(f"Total Models: {MODEL_METADATA['total_models']}")
print(f"Category Breakdown:")
for category, count in MODEL_METADATA['categories'].items():
    print(f"  {category}: {count} models")


# ============================================================================
# 8. ERROR HANDLING
# ============================================================================

print("\n" + "="*60)
print("EXAMPLE 9: Error Handling")
print("="*60)

try:
    # Try to get non-existent model
    model = get_model('INVALID_CATEGORY', 'INVALID_MODEL')
    if model is None:
        print("Model not found - handle gracefully")
except Exception as e:
    print(f"Error: {e}")

# Always validate inputs
if len(prices) < 20:
    print("Not enough data for 20-period SMA")
else:
    sma = get_model('TREND', 'SMA')(prices, 20)


# ============================================================================
# SUMMARY OF ALL MODEL CATEGORIES
# ============================================================================

print("\n" + "="*60)
print("COMPLETE MODEL CATALOG")
print("="*60)

for category in sorted(MODEL_REGISTRY.keys()):
    models = MODEL_REGISTRY[category]
    print(f"\n{category} ({len(models)} models):")
    
    # Print first 5 and count total
    model_list = list(models.keys())[:5]
    for model in model_list:
        print(f"  - {model}")
    
    if len(models) > 5:
        print(f"  ... and {len(models) - 5} more")


print("\n" + "="*80)
print("For detailed information, see MODEL_TEST_REPORT.md")
print("="*80)
