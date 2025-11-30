import numpy as np
from typing import List, Dict

def calculate_rmse(errors: List[float]) -> float:
    """Calcule la RMSE (Root Mean Square Error)"""
    if not errors:
        return 0.0
    return float(np.sqrt(np.mean(np.array(errors) ** 2)))

def calculate_mae(errors: List[float]) -> float:
    """Calcule la MAE (Mean Absolute Error)"""
    if not errors:
        return 0.0
    return float(np.mean(np.abs(np.array(errors))))

def calculate_bias(errors: List[float]) -> float:
    """Calcule le biais moyen"""
    if not errors:
        return 0.0
    return float(np.mean(np.array(errors)))

def calculate_std(errors: List[float]) -> float:
    """Calcule l'écart-type des erreurs"""
    if not errors or len(errors) < 2:
        return 0.0
    return float(np.std(np.array(errors), ddof=1))

def calculate_calibration_metrics(per_point_results: List[Dict]) -> Dict[str, float]:
    """Calcule des métriques complètes de calibration"""
    if not per_point_results:
        return {}
    
    vol_errors = [point['Delta_Vol'] for point in per_point_results]
    price_errors = [point['Delta_Prix'] for point in per_point_results]
    
    return {
        'vol_bias': calculate_bias(vol_errors),
        'vol_std': calculate_std(vol_errors),
        'vol_rmse': calculate_rmse(vol_errors),
        'vol_mae': calculate_mae(vol_errors),
        'price_bias': calculate_bias(price_errors),
        'price_std': calculate_std(price_errors),
        'price_rmse': calculate_rmse(price_errors),
        'price_mae': calculate_mae(price_errors)
    }

def calculate_r_squared(actual: List[float], predicted: List[float]) -> float:
    """Calcule le R²"""
    if not actual or not predicted or len(actual) != len(predicted):
        return 0.0
    
    actual = np.array(actual)
    predicted = np.array(predicted)
    
    ss_res = np.sum((actual - predicted) ** 2)
    ss_tot = np.sum((actual - np.mean(actual)) ** 2)
    
    if ss_tot == 0:
        return 1.0 if ss_res == 0 else 0.0
    
    return float(1 - ss_res / ss_tot)

def calculate_max_error(errors: List[float]) -> float:
    """Calcule l'erreur maximale en valeur absolue"""
    if not errors:
        return 0.0
    return float(np.max(np.abs(np.array(errors))))

def calculate_quantile_errors(errors: List[float], quantiles: List[float] = [0.25, 0.5, 0.75]) -> Dict[float, float]:
    """Calcule les erreurs aux quantiles spécifiés"""
    if not errors:
        return {q: 0.0 for q in quantiles}
    
    abs_errors = np.abs(np.array(errors))
    return {q: float(np.quantile(abs_errors, q)) for q in quantiles}