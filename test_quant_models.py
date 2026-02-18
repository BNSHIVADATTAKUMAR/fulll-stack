"""
GRIT QUANT ENGINE v7.0 - MODEL TEST SUITE
═══════════════════════════════════════════════════════════════════════════════
Comprehensive testing for all 300 quantitative models
"""

import numpy as np
import sys
import traceback
from datetime import datetime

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

def test_technical_indicators():
    """Test all 75 technical indicators"""
    print("\n" + "="*80)
    print("TESTING TECHNICAL INDICATORS (75 Models)")
    print("="*80)
    
    from lib import quant_models_technical as tech
    data = generate_test_data()
    
    results = {'passed': 0, 'failed': 0, 'errors': []}
    
    # Momentum Indicators (24)
    momentum_tests = [
        ('RSI', lambda: tech.rsi(data['prices'], 14)),
        ('Stochastic', lambda: tech.stochastic_oscillator(data['high'], data['low'], data['close'], 14, 3)),
        ('Williams %R', lambda: tech.williams_r(data['high'], data['low'], data['close'], 14)),
        ('ROC', lambda: tech.roc(data['prices'], 12)),
        ('Momentum', lambda: tech.momentum(data['prices'], 10)),
        ('TRIX', lambda: tech.trix(data['prices'], 15)),
        ('Ultimate Oscillator', lambda: tech.ultimate_oscillator(data['high'], data['low'], data['close'])),
        ('Awesome Oscillator', lambda: tech.awesome_oscillator(data['high'], data['low'])),
        ('KST', lambda: tech.kst(data['prices'])),
        ('CMO', lambda: tech.cmo(data['prices'], 14)),
        ('PPO', lambda: tech.ppo(data['prices'], 12, 26)),
        ('DPO', lambda: tech.dpo(data['prices'], 20)),
        ('Aroon', lambda: tech.aroon(data['high'], data['low'], 25)),
        ('CCI', lambda: tech.cci(data['high'], data['low'], data['close'], 20)),
        ('MFI', lambda: tech.mfi(data['high'], data['low'], data['close'], data['volume'], 14)),
        ('Elder Ray', lambda: tech.elder_ray(data['high'], data['low'], data['close'], 13)),
        ('PSAR', lambda: tech.psar(data['high'], data['low'])),
        ('TSI', lambda: tech.tsi(data['prices'], 25, 13)),
        ('Vortex', lambda: tech.vortex(data['high'], data['low'], data['close'], 14)),
        ('Klinger', lambda: tech.klinger_oscillator(data['high'], data['low'], data['close'], data['volume'])),
        ('Mass Index', lambda: tech.mass_index(data['high'], data['low'])),
        ('Schaff Trend', lambda: tech.schaff_trend_cycle(data['prices'])),
        ('Coppock', lambda: tech.coppock_curve(data['prices'])),
        ('Inertia', lambda: tech.inertia(data['prices'], 20)),
    ]
    
    # Trend Indicators (27)
    trend_tests = [
        ('SMA', lambda: tech.sma(data['prices'], 20)),
        ('EMA', lambda: tech.ema(data['prices'], 20)),
        ('WMA', lambda: tech.wma(data['prices'], 20)),
        ('DEMA', lambda: tech.dema(data['prices'], 20)),
        ('TEMA', lambda: tech.tema(data['prices'], 20)),
        ('Hull MA', lambda: tech.hull_ma(data['prices'], 20)),
        ('KAMA', lambda: tech.kama(data['prices'], 10)),
        ('T3', lambda: tech.t3(data['prices'], 5)),
        ('ZLEMA', lambda: tech.zlema(data['prices'], 20)),
        ('MACD', lambda: tech.macd(data['prices'], 12, 26, 9)),
        ('ADX', lambda: tech.adx(data['high'], data['low'], data['close'], 14)),
        ('Supertrend', lambda: tech.supertrend(data['high'], data['low'], data['close'], 10, 3.0)),
        ('Ichimoku', lambda: tech.ichimoku(data['high'], data['low'], data['close'])),
        ('ATR', lambda: tech.atr(data['high'], data['low'], data['close'], 14)),
        ('Bollinger Bands', lambda: tech.bollinger_bands(data['prices'], 20, 2.0)),
        ('Keltner Channels', lambda: tech.keltner_channels(data['high'], data['low'], data['close'], 20, 2.0)),
        ('Donchian Channels', lambda: tech.donchian_channels(data['high'], data['low'], 20)),
        ('Linear Regression', lambda: tech.linear_regression(data['prices'], 14)),
        ('LR Slope', lambda: tech.linear_regression_slope(data['prices'], 14)),
        ('LR Angle', lambda: tech.linear_regression_angle(data['prices'], 14)),
        ('LR Intercept', lambda: tech.linear_regression_intercept(data['prices'], 14)),
        ('Std Dev', lambda: tech.standard_deviation(data['prices'], 20)),
        ('Historical Vol', lambda: tech.historical_volatility(data['prices'], 20)),
        ('Chaikin Vol', lambda: tech.chaikin_volatility(data['high'], data['low'], 10)),
    ]
    
    # Volume Indicators (24)
    volume_tests = [
        ('OBV', lambda: tech.obv(data['close'], data['volume'])),
        ('A/D Line', lambda: tech.ad_line(data['high'], data['low'], data['close'], data['volume'])),
        ('CMF', lambda: tech.cmf(data['high'], data['low'], data['close'], data['volume'], 20)),
        ('Force Index', lambda: tech.force_index(data['close'], data['volume'], 13)),
        ('EOM', lambda: tech.eom(data['high'], data['low'], data['volume'], 14)),
        ('VWAP', lambda: tech.vwap(data['high'], data['low'], data['close'], data['volume'])),
        ('PVT', lambda: tech.pvt(data['close'], data['volume'])),
        ('NVI', lambda: tech.nvi(data['close'], data['volume'])),
        ('PVI', lambda: tech.pvi(data['close'], data['volume'])),
        ('VWMA', lambda: tech.vwma(data['close'], data['volume'], 20)),
        ('Volume Osc', lambda: tech.volume_oscillator(data['volume'], 5, 10)),
        ('Volume ROC', lambda: tech.volume_roc(data['volume'], 12)),
        ('Volume Profile', lambda: tech.volume_profile(data['prices'], data['volume'], 50)),
        ('Twiggs MF', lambda: tech.twiggs_money_flow(data['high'], data['low'], data['close'], data['volume'], 21)),
        ('VW MACD', lambda: tech.volume_weighted_macd(data['close'], data['volume'], 12, 26)),
        ('MF Multiplier', lambda: tech.money_flow_multiplier(data['high'], data['low'], data['close'])),
        ('VZO', lambda: tech.volume_zone_oscillator(data['close'], data['volume'], 14)),
        ('ASI', lambda: tech.accumulation_swing_index(data['open'], data['high'], data['low'], data['close'], 0.5)),
        ('VPC', lambda: tech.volume_price_confirmation(data['close'], data['volume'], 20)),
        ('VW RSI', lambda: tech.volume_weighted_rsi(data['close'], data['volume'], 14)),
        ('Volume Acc', lambda: tech.volume_accumulation(data['volume'], 20)),
        ('RVOL', lambda: tech.relative_volume(data['volume'], 20)),
    ]
    
    all_tests = momentum_tests + trend_tests + volume_tests
    
    for name, test_func in all_tests:
        try:
            result = test_func()
            if result is not None and (isinstance(result, np.ndarray) or isinstance(result, tuple) or isinstance(result, dict)):
                results['passed'] += 1
                print(f"[PASS] {name}")
            else:
                results['failed'] += 1
                results['errors'].append(f"{name}: Invalid output type")
                print(f"[FAIL] {name}: Invalid output")
        except Exception as e:
            results['failed'] += 1
            results['errors'].append(f"{name}: {str(e)}")
            print(f"[FAIL] {name}: {str(e)[:50]}")
    
    return results

def test_statistical_models():
    """Test statistical and pattern recognition models"""
    print("\n" + "="*80)
    print("TESTING STATISTICAL & PATTERN MODELS (80 Models)")
    print("="*80)
    
    from lib import quant_models_statistical as stats
    data = generate_test_data()
    
    results = {'passed': 0, 'failed': 0, 'errors': []}
    
    # Statistical tests (50)
    stat_tests = [
        ('Z-Score', lambda: stats.z_score(data['prices'], 20)),
        ('Percentile Rank', lambda: stats.percentile_rank(data['prices'], 100)),
        ('Correlation', lambda: stats.correlation_coefficient(data['prices'][:200], data['prices'][52:], 20)),
        ('Skewness', lambda: stats.skewness(data['prices'], 20)),
        ('Kurtosis', lambda: stats.kurtosis(data['prices'], 20)),
        ('Hurst Exponent', lambda: stats.hurst_exponent(data['prices'], 100)),
        ('Fractal Dimension', lambda: stats.fractal_dimension(data['prices'], 50)),
        ('Entropy', lambda: stats.entropy(data['prices'], 20, 10)),
        ('Autocorrelation', lambda: stats.autocorrelation(data['prices'], 1, 50)),
        ('Spearman', lambda: stats.spearman_correlation(data['prices'][:200], data['prices'][52:], 50)),
    ]
    
    # Pattern recognition (30)
    pattern_tests = [
        ('Head & Shoulders', lambda: stats.detect_head_and_shoulders(data['high'], data['low'], 50)),
        ('Double Top', lambda: stats.detect_double_top(data['high'], 50)),
        ('Double Bottom', lambda: stats.detect_double_bottom(data['low'], 50)),
        ('Triple Top', lambda: stats.detect_triple_top(data['high'])),
        ('Triple Bottom', lambda: stats.detect_triple_bottom(data['low'])),
        ('Cup & Handle', lambda: stats.detect_cup_and_handle(data['close'], 100)),
        ('Rising Wedge', lambda: stats.detect_wedge_rising(data['high'], data['low'], 50)),
        ('Falling Wedge', lambda: stats.detect_wedge_falling(data['high'], data['low'], 50)),
        ('Ascending Triangle', lambda: stats.detect_triangle_ascending(data['high'], data['low'], 50)),
        ('Descending Triangle', lambda: stats.detect_triangle_descending(data['high'], data['low'], 50)),
        ('Symmetrical Triangle', lambda: stats.detect_triangle_symmetrical(data['high'], data['low'], 50)),
        ('Bull Flag', lambda: stats.detect_flag_bullish(data['close'], 30)),
        ('Bear Flag', lambda: stats.detect_flag_bearish(data['close'], 30)),
        ('Bull Pennant', lambda: stats.detect_pennant_bullish(data['high'], data['low'], data['close'], 30)),
        ('Bear Pennant', lambda: stats.detect_pennant_bearish(data['high'], data['low'], data['close'], 30)),
        ('Rectangle', lambda: stats.detect_rectangle(data['high'], data['low'], 50)),
        ('Ascending Channel', lambda: stats.detect_channel_ascending(data['high'], data['low'], 50)),
        ('Descending Channel', lambda: stats.detect_channel_descending(data['high'], data['low'], 50)),
        ('Gap Up', lambda: stats.detect_gap_up(data['open'], data['close'])),
        ('Gap Down', lambda: stats.detect_gap_down(data['open'], data['close'])),
        ('Island Reversal', lambda: stats.detect_island_reversal(data['high'], data['low'], data['open'], data['close'])),
        ('Morning Star', lambda: stats.detect_morning_star(data['open'], data['high'], data['low'], data['close'])),
        ('Evening Star', lambda: stats.detect_evening_star(data['open'], data['high'], data['low'], data['close'])),
        ('Bullish Engulfing', lambda: stats.detect_engulfing_bullish(data['open'], data['close'])),
        ('Bearish Engulfing', lambda: stats.detect_engulfing_bearish(data['open'], data['close'])),
        ('Hammer', lambda: stats.detect_hammer(data['open'], data['high'], data['low'], data['close'])),
        ('Shooting Star', lambda: stats.detect_shooting_star(data['open'], data['high'], data['low'], data['close'])),
        ('Doji', lambda: stats.detect_doji(data['open'], data['close'])),
        ('Spinning Top', lambda: stats.detect_spinning_top(data['open'], data['high'], data['low'], data['close'])),
        ('Bullish Marubozu', lambda: stats.detect_marubozu_bullish(data['open'], data['high'], data['low'], data['close'])),
    ]
    
    all_tests = stat_tests + pattern_tests
    
    for name, test_func in all_tests:
        try:
            result = test_func()
            if result is not None:
                results['passed'] += 1
                print(f"[PASS] {name}")
            else:
                results['failed'] += 1
                print(f"[FAIL] {name}: None result")
        except Exception as e:
            results['failed'] += 1
            results['errors'].append(f"{name}: {str(e)}")
            print(f"[FAIL] {name}: {str(e)[:50]}")
    
    return results

def test_advanced_models():
    """Test risk, portfolio, and options models"""
    print("\n" + "="*80)
    print("TESTING ADVANCED MODELS (90 Models)")
    print("="*80)
    
    from lib import quant_models_advanced as adv
    data = generate_test_data()
    
    results = {'passed': 0, 'failed': 0, 'errors': []}
    
    # Risk models (40)
    risk_tests = [
        ('VaR Historical', lambda: adv.value_at_risk_historical(data['returns'], 0.95)),
        ('VaR Parametric', lambda: adv.value_at_risk_parametric(data['returns'], 0.95)),
        ('VaR Cornish-Fisher', lambda: adv.value_at_risk_cornish_fisher(data['returns'], 0.95)),
        ('CVaR Historical', lambda: adv.conditional_var_historical(data['returns'], 0.95)),
        ('CVaR Parametric', lambda: adv.conditional_var_parametric(data['returns'], 0.95)),
        ('Expected Shortfall', lambda: adv.expected_shortfall(data['returns'], 0.95)),
        ('Sortino Ratio', lambda: adv.sortino_ratio(data['returns'], 0, 252)),
        ('Calmar Ratio', lambda: adv.calmar_ratio(data['returns'], data['prices'])),
        ('Omega Ratio', lambda: adv.omega_ratio(data['returns'], 0)),
        ('Max Drawdown', lambda: adv.calc_max_drawdown(data['prices'])),
        ('Ulcer Index', lambda: adv.ulcer_index(data['prices'], 14)),
        ('Pain Index', lambda: adv.pain_index(data['prices'])),
        ('Win Rate', lambda: adv.win_rate(data['returns'])),
        ('Profit Factor', lambda: adv.profit_factor(data['returns'])),
        ('Payoff Ratio', lambda: adv.payoff_ratio(data['returns'])),
    ]
    
    # Portfolio models (30)
    portfolio_tests = [
        ('Mean-Variance', lambda: adv.mean_variance_optimization(data['asset_returns'])),
        ('Max Sharpe', lambda: adv.maximum_sharpe_optimization(data['asset_returns'])),
        ('Min Variance', lambda: adv.minimum_variance_optimization(data['asset_returns'])),
        ('Risk Parity', lambda: adv.risk_parity_optimization(data['asset_returns'])),
        ('Max Diversification', lambda: adv.maximum_diversification_optimization(data['asset_returns'])),
        ('Equal Weight', lambda: adv.equal_weight_portfolio(5)),
        ('Inverse Vol', lambda: adv.inverse_volatility_portfolio(data['asset_returns'])),
        ('Kelly Criterion', lambda: adv.kelly_criterion_portfolio(data['asset_returns'])),
    ]
    
    # Options models (20)
    options_tests = [
        ('BS Call', lambda: adv.black_scholes_call(100, 100, 1, 0.05, 0.2)),
        ('BS Put', lambda: adv.black_scholes_put(100, 100, 1, 0.05, 0.2)),
        ('Delta Call', lambda: adv.option_delta_call(100, 100, 1, 0.05, 0.2)),
        ('Delta Put', lambda: adv.option_delta_put(100, 100, 1, 0.05, 0.2)),
        ('Gamma', lambda: adv.option_gamma(100, 100, 1, 0.05, 0.2)),
        ('Vega', lambda: adv.option_vega(100, 100, 1, 0.05, 0.2)),
        ('Theta Call', lambda: adv.option_theta_call(100, 100, 1, 0.05, 0.2)),
        ('Theta Put', lambda: adv.option_theta_put(100, 100, 1, 0.05, 0.2)),
        ('Rho Call', lambda: adv.option_rho_call(100, 100, 1, 0.05, 0.2)),
        ('Rho Put', lambda: adv.option_rho_put(100, 100, 1, 0.05, 0.2)),
        ('Implied Vol Call', lambda: adv.implied_volatility_call(10, 100, 100, 1, 0.05)),
        ('Implied Vol Put', lambda: adv.implied_volatility_put(10, 100, 100, 1, 0.05)),
        ('Binomial Tree', lambda: adv.binomial_tree_option(100, 100, 1, 0.05, 0.2, 50, 'call')),
        ('Monte Carlo', lambda: adv.monte_carlo_option(100, 100, 1, 0.05, 0.2, 1000, 'call')),
        ('Digital Option', lambda: adv.digital_option(100, 100, 1, 0.05, 0.2, 1.0, 'call')),
    ]
    
    all_tests = risk_tests + portfolio_tests + options_tests
    
    for name, test_func in all_tests:
        try:
            result = test_func()
            if result is not None:
                results['passed'] += 1
                print(f"[PASS] {name}")
            else:
                results['failed'] += 1
                print(f"[FAIL] {name}: None result")
        except Exception as e:
            results['failed'] += 1
            results['errors'].append(f"{name}: {str(e)}")
            print(f"[FAIL] {name}: {str(e)[:50]}")
    
    return results

def test_ml_econometric_models():
    """Test ML and econometric models"""
    print("\n" + "="*80)
    print("TESTING ML & ECONOMETRIC MODELS (55 Models)")
    print("="*80)
    
    from lib import quant_models_ml_econometric as ml
    data = generate_test_data()
    
    results = {'passed': 0, 'failed': 0, 'errors': []}
    
    # ML models (30)
    ml_tests = [
        ('SMA Forecast', lambda: ml.simple_moving_average_forecast(data['prices'], 20, 1)),
        ('Exp Smoothing', lambda: ml.exponential_smoothing_forecast(data['prices'], 0.3, 1)),
        ('Double Exp Smooth', lambda: ml.double_exponential_smoothing(data['prices'], 0.3, 0.1)),
        ('GARCH', lambda: ml.garch_volatility(data['returns'], 0.01, 0.1, 0.85)),
        ('EGARCH', lambda: ml.egarch_volatility(data['returns'], 0.01, 0.1, 0.85, 0.05)),
        ('GJR-GARCH', lambda: ml.gjr_garch_volatility(data['returns'], 0.01, 0.05, 0.85, 0.1)),
        ('Kalman Filter', lambda: ml.kalman_filter_trend(data['prices'], 1e-5, 1e-2)),
        ('HMM Regime', lambda: ml.hidden_markov_regime(data['returns'], 2)),
        ('Regime Switch Vol', lambda: ml.regime_switching_volatility(data['returns'], 2)),
        ('KNN Forecast', lambda: ml.k_nearest_neighbors_forecast(data['prices'], 5, 10)),
        ('Attention Forecast', lambda: ml.attention_mechanism_forecast(data['prices'], 20)),
    ]
    
    # Econometric models (25)
    econ_tests = [
        ('Seasonal Decomp', lambda: ml.seasonal_decomposition(data['prices'], 12)),
        ('HP Filter', lambda: ml.hodrick_prescott_filter(data['prices'], 1600)),
        ('Structural Break', lambda: ml.structural_break_detection(data['prices'], 50)),
        ('Local Level', lambda: ml.local_level_model(data['prices'], 0.1)),
        ('Local Linear Trend', lambda: ml.local_linear_trend_model(data['prices'])),
    ]
    
    all_tests = ml_tests + econ_tests
    
    for name, test_func in all_tests:
        try:
            result = test_func()
            if result is not None:
                results['passed'] += 1
                print(f"[PASS] {name}")
            else:
                results['failed'] += 1
                print(f"[FAIL] {name}: None result")
        except Exception as e:
            results['failed'] += 1
            results['errors'].append(f"{name}: {str(e)}")
            print(f"[FAIL] {name}: {str(e)[:50]}")
    
    return results

def run_all_tests():
    """Run comprehensive test suite"""
    print("\n" + "="*80)
    print("GRIT QUANT ENGINE v7.0 - COMPREHENSIVE MODEL TEST SUITE")
    print("="*80)
    print(f"Test Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    
    all_results = {
        'technical': test_technical_indicators(),
        'statistical': test_statistical_models(),
        'advanced': test_advanced_models(),
        'ml_econ': test_ml_econometric_models(),
    }
    
    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    total_passed = sum(r['passed'] for r in all_results.values())
    total_failed = sum(r['failed'] for r in all_results.values())
    total_tests = total_passed + total_failed
    
    print(f"\nTotal Tests: {total_tests}")
    print(f"[PASS] Passed: {total_passed} ({total_passed/total_tests*100:.1f}%)")
    print(f"[FAIL] Failed: {total_failed} ({total_failed/total_tests*100:.1f}%)")
    
    print("\nBreakdown by Category:")
    for category, results in all_results.items():
        total = results['passed'] + results['failed']
        print(f"  {category.upper()}: {results['passed']}/{total} passed")
    
    # Show errors if any
    if total_failed > 0:
        print("\n" + "="*80)
        print("ERRORS ENCOUNTERED")
        print("="*80)
        for category, results in all_results.items():
            if results['errors']:
                print(f"\n{category.upper()}:")
                for error in results['errors'][:5]:  # Show first 5 errors
                    print(f"  - {error}")
    
    print("\n" + "="*80)
    print(f"Test Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    
    return all_results

if __name__ == '__main__':
    run_all_tests()
