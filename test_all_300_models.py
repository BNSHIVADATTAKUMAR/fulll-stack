"""
COMPREHENSIVE TEST: ALL 285 IMPLEMENTED MODELS
Tests every model in the registry to identify failures
"""

import numpy as np
import sys
import traceback
from datetime import datetime
from lib.quant_model_registry import MODEL_REGISTRY, count_models

# Generate synthetic test data
np.random.seed(42)

def generate_test_data():
    """Generate realistic test data for model validation"""
    n = 252  # 1 year of daily data
    
    # Price data (random walk with drift)
    returns = np.random.normal(0.0005, 0.02, n)
    prices = 100 * np.exp(np.cumsum(returns))
    
    # OHLCV data
    high = prices * (1 + np.abs(np.random.normal(0, 0.01, n)))
    low = prices * (1 - np.abs(np.random.normal(0, 0.01, n)))
    open_ = prices + np.random.normal(0, 0.5, n)
    close = prices
    volume = np.random.lognormal(15, 1, n)
    
    # Multi-asset data for portfolio tests
    n_assets = 5
    asset_returns = np.random.multivariate_normal(
        mean=[0.0005] * n_assets,
        cov=np.eye(n_assets) * 0.0004 + 0.0001,
        size=n
    )
    
    return {
        'prices': prices,
        'returns': returns,
        'high': high,
        'low': low,
        'open': open_,
        'close': close,
        'volume': volume,
        'asset_returns': asset_returns,
        'n': n
    }

def get_model_test_args(category, model_name):
    """Get appropriate arguments for testing each model"""
    data = generate_test_data()
    
    # Define test patterns for each category
    tests = {
        # TECHNICAL - MOMENTUM
        'MOMENTUM': {
            'RSI': (data['prices'], 14),
            'STOCHASTIC': (data['high'], data['low'], data['close'], 14, 3),
            'WILLIAMS_R': (data['high'], data['low'], data['close'], 14),
            'ROC': (data['prices'], 12),
            'MOMENTUM': (data['prices'], 10),
            'TRIX': (data['prices'], 15),
            'ULTIMATE_OSCILLATOR': (data['high'], data['low'], data['close']),
            'AWESOME_OSCILLATOR': (data['high'], data['low']),
            'KST': (data['prices'],),
            'CMO': (data['prices'], 14),
            'PPO': (data['prices'], 12, 26),
            'DPO': (data['prices'], 20),
            'AROON': (data['high'], data['low'], 25),
            'CCI': (data['high'], data['low'], data['close'], 20),
            'MFI': (data['high'], data['low'], data['close'], data['volume'], 14),
            'ELDER_RAY': (data['high'], data['low'], data['close'], 13),
            'PSAR': (data['high'], data['low']),
            'TSI': (data['prices'], 25, 13),
            'VORTEX': (data['high'], data['low'], data['close'], 14),
            'KLINGER': (data['high'], data['low'], data['close'], data['volume']),
            'MASS_INDEX': (data['high'], data['low']),
            'SCHAFF_TREND': (data['prices'],),
            'COPPOCK': (data['prices'],),
            'INERTIA': (data['prices'], 20),
        },
        
        # TECHNICAL - TREND
        'TREND': {
            'SMA': (data['prices'], 20),
            'EMA': (data['prices'], 20),
            'WMA': (data['prices'], 20),
            'DEMA': (data['prices'], 20),
            'TEMA': (data['prices'], 20),
            'HULL_MA': (data['prices'], 20),
            'KAMA': (data['prices'], 10),
            'T3': (data['prices'], 5),
            'ZLEMA': (data['prices'], 20),
            'MACD': (data['prices'], 12, 26, 9),
            'ADX': (data['high'], data['low'], data['close'], 14),
            'SUPERTREND': (data['high'], data['low'], data['close'], 10, 3.0),
            'ICHIMOKU': (data['high'], data['low'], data['close']),
            'ATR': (data['high'], data['low'], data['close'], 14),
            'BOLLINGER_BANDS': (data['prices'], 20, 2.0),
            'KELTNER_CHANNELS': (data['high'], data['low'], data['close'], 20, 2.0),
            'DONCHIAN_CHANNELS': (data['high'], data['low'], 20),
            'LINEAR_REGRESSION': (data['prices'], 14),
            'LINEAR_REG_SLOPE': (data['prices'], 14),
            'LINEAR_REG_ANGLE': (data['prices'], 14),
            'LINEAR_REG_INTERCEPT': (data['prices'], 14),
            'STD_DEV': (data['prices'], 20),
            'HISTORICAL_VOL': (data['prices'], 20),
            'CHAIKIN_VOL': (data['high'], data['low'], 10),
        },
        
        # TECHNICAL - VOLUME
        'VOLUME': {
            'OBV': (data['close'], data['volume']),
            'AD_LINE': (data['high'], data['low'], data['close'], data['volume']),
            'CMF': (data['high'], data['low'], data['close'], data['volume'], 20),
            'FORCE_INDEX': (data['close'], data['volume'], 13),
            'EOM': (data['high'], data['low'], data['volume'], 14),
            'VWAP': (data['high'], data['low'], data['close'], data['volume']),
            'PVT': (data['close'], data['volume']),
            'NVI': (data['close'], data['volume']),
            'PVI': (data['close'], data['volume']),
            'VWMA': (data['close'], data['volume'], 20),
            'VOLUME_OSC': (data['volume'], 5, 10),
            'VOLUME_ROC': (data['volume'], 12),
            'KLINGER_VOL': (data['high'], data['low'], data['close'], data['volume']),
            'VOLUME_PROFILE': (data['prices'], data['volume'], 50),
            'TWIGGS_MF': (data['high'], data['low'], data['close'], data['volume'], 21),
            'ELDER_FORCE': (data['close'], data['volume'], 13),
            'VW_MACD': (data['close'], data['volume'], 12, 26),
            'MF_MULTIPLIER': (data['high'], data['low'], data['close']),
            'VZO': (data['close'], data['volume'], 14),
            'ASI': (data['open'], data['high'], data['low'], data['close'], 0.5),
            'VPC': (data['close'], data['volume'], 20),
            'VW_RSI': (data['close'], data['volume'], 14),
            'VOLUME_ACC': (data['volume'], 20),
            'RVOL': (data['volume'], 20),
        },
        
        # STATISTICAL
        'STATISTICS': {
            'Z_SCORE': (data['prices'], 20),
            'PERCENTILE_RANK': (data['prices'], 100),
            'CORRELATION': (data['prices'][:200], data['prices'][52:], 20),
            'COVARIANCE': (data['prices'][:200], data['prices'][52:]),
            'R_SQUARED': (data['prices'], 14),
            'SKEWNESS': (data['prices'], 20),
            'KURTOSIS': (data['prices'], 20),
            'JARQUE_BERA': (data['prices'],),
            'ANDERSON_DARLING': (data['prices'],),
            'SHAPIRO_WILK': (data['prices'],),
            'HURST_EXPONENT': (data['prices'], 100),
            'FRACTAL_DIMENSION': (data['prices'], 50),
            'ENTROPY': (data['prices'], 20, 10),
            'APPROX_ENTROPY': (data['prices'], 5, 0.2),
            'SAMPLE_ENTROPY': (data['prices'], 2, 0.2),
            'DFA': (data['prices'],),
            'AUTOCORRELATION': (data['prices'], 1, 50),
            'PARTIAL_AUTOCORR': (data['prices'], 10, 50),
            'LJUNG_BOX': (data['prices'], 10),
            'ADF_TEST': (data['prices'],),
            'PP_TEST': (data['prices'],),
            'GRANGER_CAUSALITY': (data['prices'][:200], data['prices'][52:], 5),
            'JOHANSEN_COINT': (data['asset_returns'][:, :2],),
            'VARIANCE_RATIO': (data['prices'],),
            'RUNS_TEST': (data['prices'],),
            'BDS_TEST': (data['prices'], 2),
            'KS_TEST': (data['returns'],),
            'MANN_WHITNEY': (data['prices'][:100], data['prices'][152:]),
            'WILCOXON': (data['prices'][:100] - data['prices'][100:200],),
            'KRUSKAL_WALLIS': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'FRIEDMAN': (data['asset_returns'][:, :3].T,),
            'CHI_SQUARE': (data['prices'][:100], data['prices'][:100]),
            'LEVENE': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'BARTLETT': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'FLIGNER': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'MOOD': (data['prices'][:100], data['prices'][100:]),
            'ANSARI_BRADLEY': (data['prices'][:100], data['prices'][100:]),
            'SPEARMAN': (data['prices'][:200], data['prices'][52:], 50),
            'KENDALL_TAU': (data['prices'][:200], data['prices'][52:]),
            'POINT_BISERIAL': (data['prices'] > np.median(data['prices']), data['prices']),
            'MUTUAL_INFO': (data['prices'][:50], data['prices'][50:100]),
            'TRANSFER_ENTROPY': (data['prices'][:200], data['prices'][52:], 5),
            'COPULA_CORR': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'DISTANCE_CORR': (data['prices'][:200], data['prices'][52:]),
            'MIC': (data['prices'][:100], data['prices'][:100] * 2 + np.random.normal(0, 5, 100)),
        },
        
        # PATTERNS
        'PATTERNS': {
            'HEAD_SHOULDERS': (data['high'], data['low'], 50),
            'DOUBLE_TOP': (data['high'], 50),
            'DOUBLE_BOTTOM': (data['low'], 50),
            'TRIPLE_TOP': (data['high'],),
            'TRIPLE_BOTTOM': (data['low'],),
            'CUP_HANDLE': (data['close'], 100),
            'RISING_WEDGE': (data['high'], data['low'], 50),
            'FALLING_WEDGE': (data['high'], data['low'], 50),
            'ASCENDING_TRIANGLE': (data['high'], data['low'], 50),
            'DESCENDING_TRIANGLE': (data['high'], data['low'], 50),
            'SYMMETRICAL_TRIANGLE': (data['high'], data['low'], 50),
            'BULL_FLAG': (data['close'], 30),
            'BEAR_FLAG': (data['close'], 30),
            'BULL_PENNANT': (data['high'], data['low'], data['close'], 30),
            'BEAR_PENNANT': (data['high'], data['low'], data['close'], 30),
            'RECTANGLE': (data['high'], data['low'], 50),
            'ASCENDING_CHANNEL': (data['high'], data['low'], 50),
            'DESCENDING_CHANNEL': (data['high'], data['low'], 50),
            'GAP_UP': (data['open'], data['close']),
            'GAP_DOWN': (data['open'], data['close']),
            'ISLAND_REVERSAL': (data['high'], data['low'], data['open'], data['close']),
            'MORNING_STAR': (data['open'], data['high'], data['low'], data['close']),
            'EVENING_STAR': (data['open'], data['high'], data['low'], data['close']),
            'BULLISH_ENGULFING': (data['open'], data['close']),
            'BEARISH_ENGULFING': (data['open'], data['close']),
            'HAMMER': (data['open'], data['high'], data['low'], data['close']),
            'SHOOTING_STAR': (data['open'], data['high'], data['low'], data['close']),
            'DOJI': (data['open'], data['close']),
            'SPINNING_TOP': (data['open'], data['high'], data['low'], data['close']),
            'MARUBOZU': (data['open'], data['high'], data['low'], data['close']),
        },
        
        # RISK
        'RISK': {
            'VAR_HISTORICAL': (data['returns'], 0.95),
            'VAR_PARAMETRIC': (data['returns'], 0.95),
            'VAR_CORNISH_FISHER': (data['returns'], 0.95),
            'CVAR_HISTORICAL': (data['returns'], 0.95),
            'CVAR_PARAMETRIC': (data['returns'], 0.95),
            'EXPECTED_SHORTFALL': (data['returns'], 0.95),
            'TAIL_COND_EXP': (data['returns'], 0.95),
            'LOWER_PARTIAL_MOMENT': (data['returns'], 2, 0),
            'HIGHER_PARTIAL_MOMENT': (data['returns'], 2, 0),
            'DOWNSIDE_DEV': (data['returns'], 0),
            'UPSIDE_DEV': (data['returns'], 0),
            'OMEGA_RATIO': (data['returns'], 0),
            'SORTINO_RATIO': (data['returns'], 0, 252),
            'CALMAR_RATIO': (data['returns'], data['prices']),
            'STERLING_RATIO': (data['returns'], data['prices']),
            'BURKE_RATIO': (data['returns'], data['prices']),
            'PAIN_INDEX': (data['prices'],),
            'ULCER_INDEX': (data['prices'], 14),
            'MARTIN_RATIO': (data['returns'], data['prices']),
            'PAIN_RATIO': (data['returns'], data['prices']),
            'KAPPA_RATIO': (data['returns'], 2, 0),
            'GAIN_LOSS_RATIO': (data['returns'],),
            'UPSIDE_POTENTIAL': (data['returns'], 0),
            'VAR_SKEWNESS': (data['returns'],),
            'TAIL_RATIO': (data['returns'],),
            'COMMON_SENSE_RATIO': (data['returns'], data['prices']),
            'OUTLIER_WIN_RATIO': (data['returns'],),
            'RECOVERY_FACTOR': (data['returns'], data['prices']),
            'PAYOFF_RATIO': (data['returns'],),
            'WIN_RATE': (data['returns'],),
            'LOSS_RATE': (data['returns'],),
            'AVG_WIN': (data['returns'],),
            'AVG_LOSS': (data['returns'],),
            'LARGEST_WIN': (data['returns'],),
            'LARGEST_LOSS': (data['returns'],),
            'CONSECUTIVE_WINS': (data['returns'],),
            'CONSECUTIVE_LOSSES': (data['returns'],),
            'PROFIT_FACTOR': (data['returns'],),
            'MAX_DRAWDOWN': (data['prices'],),
        },
        
        # PORTFOLIO
        'PORTFOLIO': {
            'MEAN_VARIANCE': (data['asset_returns'],),
            'MAX_SHARPE': (data['asset_returns'],),
            'MIN_VARIANCE': (data['asset_returns'],),
            'RISK_PARITY': (data['asset_returns'],),
            'MAX_DIVERSIFICATION': (data['asset_returns'],),
            'HRP': (np.cov(data['asset_returns'].T),),
            'BLACK_LITTERMAN': (data['asset_returns'], np.array([1,1,1,1,1])),
            'EQUAL_WEIGHT': (5,),
            'INVERSE_VOL': (data['asset_returns'],),
            'MAX_RETURN': (data['asset_returns'],),
            'MIN_CORRELATION': (data['asset_returns'],),
            'CVAR_OPT': (data['asset_returns'],),
            'MAD_OPT': (data['asset_returns'],),
            'ROBUST_OPT': (data['asset_returns'],),
            'RESAMPLED_EFFICIENCY': (data['asset_returns'],),
            'OMEGA_OPT': (data['asset_returns'],),
            'SORTINO_OPT': (data['asset_returns'],),
            'MAX_DECORRELATION': (data['asset_returns'],),
            'MOST_DIVERSIFIED': (data['asset_returns'],),
            'MIN_TRACKING_ERROR': (data['asset_returns'], data['asset_returns'][:, 0]),
            'MAX_INFO_RATIO': (data['asset_returns'], data['asset_returns'][:, 0]),
            'KELLY_CRITERION': (data['asset_returns'],),
            'MAX_UTILITY': (data['asset_returns'],),
            'MINIMAX': (data['asset_returns'],),
            'CDAR': (data['asset_returns'], data['prices'][:len(data['asset_returns'])]),
            'ENTROPY_POOLING': (data['asset_returns'], np.eye(5)),
        },
        
        # OPTIONS
        'OPTIONS': {
            'BS_CALL': (100, 100, 1, 0.05, 0.2),
            'BS_PUT': (100, 100, 1, 0.05, 0.2),
            'DELTA_CALL': (100, 100, 1, 0.05, 0.2),
            'DELTA_PUT': (100, 100, 1, 0.05, 0.2),
            'GAMMA': (100, 100, 1, 0.05, 0.2),
            'VEGA': (100, 100, 1, 0.05, 0.2),
            'THETA_CALL': (100, 100, 1, 0.05, 0.2),
            'THETA_PUT': (100, 100, 1, 0.05, 0.2),
            'RHO_CALL': (100, 100, 1, 0.05, 0.2),
            'RHO_PUT': (100, 100, 1, 0.05, 0.2),
            'IMPLIED_VOL_CALL': (10, 100, 100, 1, 0.05),
            'IMPLIED_VOL_PUT': (10, 100, 100, 1, 0.05),
            'BINOMIAL_TREE': (100, 100, 1, 0.05, 0.2, 50, 'call'),
            'MONTE_CARLO_OPT': (100, 100, 1, 0.05, 0.2, 1000, 'call'),
            'AMERICAN_OPT': (100, 100, 1, 0.05, 0.2, 50),
            'BARRIER_OPT': (100, 100, 1, 0.05, 0.2, 110, 1000, 'call'),
            'ASIAN_OPT': (100, 100, 1, 0.05, 0.2, 50),
            'LOOKBACK_OPT': (100, 100, 1, 0.05, 0.2, 50),
            'DIGITAL_OPT': (100, 100, 1, 0.05, 0.2, 1.0, 'call'),
            'CHOOSER_OPT': (100, 100, 1, 1, 0.05, 0.2),
        },
        
        # ML
        'ML': {
            'SMA_FORECAST': (data['prices'], 20, 1),
            'EXP_SMOOTHING': (data['prices'], 0.3, 1),
            'DOUBLE_EXP_SMOOTH': (data['prices'], 0.3, 0.1),
            'TRIPLE_EXP_SMOOTH': (data['prices'], 0.3, 0.1, 0.1),
            'ARIMA': (data['prices'], 1, 0, 1),
            'GARCH': (data['returns'], 0.01, 0.1, 0.85),
            'EGARCH': (data['returns'], 0.01, 0.1, 0.85, 0.05),
            'GJR_GARCH': (data['returns'], 0.01, 0.05, 0.85, 0.1),
            'KALMAN_FILTER': (data['prices'], 1e-5, 1e-2),
            'PARTICLE_FILTER': (data['prices'],),
            'HMM_REGIME': (data['returns'], 2),
            'REGIME_SWITCH_VOL': (data['returns'], 2),
            'NEURAL_NET': (data['prices'],),
            'RANDOM_FOREST': (data['prices'], data['prices']),
            'GRADIENT_BOOSTING': (data['prices'], 10, 0.1),
            'SVR': (data['prices'][:100], data['prices'][100:200]),
            'KNN': (data['prices'], 5, 10),
            'GAUSSIAN_PROCESS': (data['prices'],),
            'LSTM': (data['prices'],),
            'AUTOENCODER_ANOMALY': (data['prices'],),
            'VAE': (data['prices'],),
            'GAN': (data['prices'],),
            'RL_SIGNAL': (data['prices'],),
            'DQN_SIGNAL': (data['prices'],),
            'ATTENTION': (data['prices'], 20),
            'TRANSFORMER': (data['prices'], 20, 4),
            'ENSEMBLE': (data['prices'],),
            'STACKING': (data['prices'][:200], data['prices'][200:]),
        },
        
        # ECONOMETRIC
        'ECONOMETRIC': {
            'VAR': (data['asset_returns'], 2),
            'COINTEGRATION': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'ECM': (data['prices'][:100], data['prices'][:100]),
            'IRF': (data['asset_returns'][:, :2], 2, 10),
            'VARIANCE_DECOMP': (data['asset_returns'][:, :2], 2),
            'DYNAMIC_FACTOR': (data['asset_returns'], 1),
            'STATE_SPACE': (data['prices'],),
            'ARCH': (data['returns'], 1),
            'TAR': (data['prices'], 1),
            'STAR': (data['prices'], 1, 0.5),
            'MARKOV_SWITCHING': (data['prices'],),
            'COPULA_GARCH': (data['asset_returns'][:, 0], data['asset_returns'][:, 1]),
            'REALIZED_VOL': (data['high'], data['low'], data['close']),
            'HAR': (data['prices'],),
            'JUMP_DIFFUSION': (data['prices'],),
            'STOCHASTIC_VOL': (data['prices'],),
            'LOCAL_LEVEL': (data['prices'], 0.1),
            'LOCAL_LINEAR_TREND': (data['prices'],),
            'STRUCTURAL_BREAK': (data['prices'], 50),
            'SEASONAL_DECOMP': (data['prices'], 12),
            'X13_ARIMA': (data['prices'], 12),
            'BEVERIDGE_NELSON': (data['prices'],),
            'HP_FILTER': (data['prices'], 1600),
            'BAXTER_KING': (data['prices'],),
            'CF_FILTER': (data['prices'],),
        },
    }
    
    return tests.get(category, {}).get(model_name, ())

def test_all_models():
    """Test every model in the registry"""
    print("\n" + "="*100)
    print("COMPREHENSIVE MODEL TEST - ALL 285 MODELS")
    print("="*100)
    print(f"Test Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*100)
    
    results = {
        'passed': [],
        'failed': [],
        'errors': {},
    }
    
    total_models = 0
    tested_models = 0
    
    for category, models in MODEL_REGISTRY.items():
        print(f"\n[{category}] Testing {len(models)} models...")
        category_passed = 0
        category_failed = 0
        
        for model_name, model_func in models.items():
            total_models += 1
            try:
                args = get_model_test_args(category, model_name)
                if args:
                    result = model_func(*args)
                    tested_models += 1
                    if result is not None:
                        results['passed'].append(f"{category}:{model_name}")
                        category_passed += 1
                        print(f"  [OK] {model_name}")
                    else:
                        results['failed'].append(f"{category}:{model_name}")
                        category_failed += 1
                        print(f"  [FAIL] {model_name} - None result")
                        results['errors'][f"{category}:{model_name}"] = "None result"
                else:
                    print(f"  [SKIP] {model_name} - No test args defined")
            except Exception as e:
                results['failed'].append(f"{category}:{model_name}")
                category_failed += 1
                error_msg = str(e)[:80]
                print(f"  [ERROR] {model_name} - {error_msg}")
                results['errors'][f"{category}:{model_name}"] = error_msg
        
        print(f"  Category Result: {category_passed} passed, {category_failed} failed")
    
    # Summary
    print("\n" + "="*100)
    print("TEST SUMMARY")
    print("="*100)
    print(f"Total Models in Registry: {total_models}")
    print(f"Models Tested: {tested_models}")
    print(f"Passed: {len(results['passed'])} ({len(results['passed'])/tested_models*100:.1f}%)" if tested_models > 0 else "Passed: 0")
    print(f"Failed: {len(results['failed'])} ({len(results['failed'])/tested_models*100:.1f}%)" if tested_models > 0 else "Failed: 0")
    
    if results['failed']:
        print(f"\n[FAILURES - {len(results['failed'])} models]")
        for failed_model in results['failed'][:20]:  # Show first 20 failures
            error = results['errors'].get(failed_model, "Unknown error")
            print(f"  {failed_model}: {error}")
        if len(results['failed']) > 20:
            print(f"  ... and {len(results['failed']) - 20} more failures")
    
    print("\n" + "="*100)
    print(f"Test Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*100)
    
    return results

if __name__ == '__main__':
    test_all_models()
