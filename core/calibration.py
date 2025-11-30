import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional, Callable
from scipy.optimize import minimize, least_squares
import warnings

from .curves import DiscountCurve, build_fixed_leg_times, forward_swap_rate
from .black76 import black_swaption_price, black_implied_vol_from_price
from .hw import price_swaption_HW_physical
from .metrics import calculate_rmse, calculate_mae

def calibrate_hw_surface(zero_curve_df: pd.DataFrame,
                        vol_grid_df: pd.DataFrame,
                        a_init: float = 0.05,
                        sigma_init: float = 0.01,
                        a_bounds: Tuple[float, float] = (0.001, 0.3),
                        sigma_bounds: Tuple[float, float] = (0.001, 0.05),
                        calibrate: bool = True,
                        method: str = "grid_search",
                        objective: str = "volatility",
                        weight_mode: str = "equal",
                        max_iter: int = 100,
                        tol: float = 1e-6,
                        freq: int = 2) -> Dict:
    """
    Calibration complète du modèle Hull-White sur une surface de volatilité
    """
    # Vérifications initiales
    if zero_curve_df is None or vol_grid_df is None:
        raise ValueError("Données de courbe ou volatilité manquantes")
    
    if len(zero_curve_df) == 0 or len(vol_grid_df) == 0:
        raise ValueError("Données de courbe ou volatilité vides")
    
    # Construction de la courbe
    try:
        curve = DiscountCurve([
            (row['maturity_yr'], row['df']) 
            for _, row in zero_curve_df.iterrows()
        ])
    except Exception as e:
        raise ValueError(f"Erreur construction courbe: {e}")
    
    # Pré-calcul des prix marché
    market_prices = []
    for _, vol_row in vol_grid_df.iterrows():
        expiry = vol_row['expiry_yr']
        tenor = vol_row['tenor_yr']
        vol_mkt = vol_row['sigma_black']
        
        try:
            times, accr = build_fixed_leg_times(expiry, tenor, freq)
            F, A = forward_swap_rate(curve.P, expiry, times, accr)
            price_mkt = black_swaption_price(A, F, F, expiry, vol_mkt, payer=True)
            
            market_prices.append({
                'expiry_yr': expiry,
                'tenor_yr': tenor,
                'sigma_mkt': vol_mkt,
                'price_mkt': price_mkt,
                'forward': F,
                'annuity': A,
                'times': times,
                'accr': accr
            })
        except Exception as e:
            warnings.warn(f"Erreur pour expiry={expiry}, tenor={tenor}: {e}")
            continue
    
    if not market_prices:
        raise ValueError("Aucun prix marché n'a pu être calculé")
    
    if not calibrate:
        # Retourne les résultats avec les paramètres initiaux
        return _evaluate_parameters(a_init, sigma_init, market_prices, curve.P)
    
    # Calibration selon la méthode choisie
    if method == "grid_search":
        return _calibrate_grid_search(market_prices, curve.P, a_init, sigma_init, 
                                    a_bounds, sigma_bounds, objective, weight_mode)
    
    elif method == "least_squares":
        return _calibrate_least_squares(market_prices, curve.P, a_init, sigma_init,
                                      a_bounds, sigma_bounds, objective, weight_mode)
    
    elif method == "bfgs":
        return _calibrate_bfgs(market_prices, curve.P, a_init, sigma_init,
                             a_bounds, sigma_bounds, objective, weight_mode,
                             max_iter, tol)
    
    else:
        raise ValueError(f"Méthode de calibration non supportée: {method}")

def _evaluate_parameters(a: float, sigma: float, market_prices: List[Dict], 
                        P: Callable[[float], float]) -> Dict:
    """Évalue les paramètres sur tous les points marché"""
    results = []
    price_errors = []
    vol_errors = []
    
    for mkt_data in market_prices:
        try:
            # Prix HW
            price_hw, _ = price_swaption_HW_physical(
                a, sigma, P, mkt_data['expiry_yr'], 
                mkt_data['times'], mkt_data['accr'], 
                mkt_data['forward'], payer=True
            )
            
            # Vol implicite HW
            vol_hw = black_implied_vol_from_price(
                price_hw, mkt_data['annuity'], mkt_data['forward'],
                mkt_data['forward'], mkt_data['expiry_yr'], payer=True
            )
            
            result_point = {
                'expiry_yr': mkt_data['expiry_yr'],
                'tenor_yr': mkt_data['tenor_yr'],
                'sigma_mkt': mkt_data['sigma_mkt'],
                'price_mkt': mkt_data['price_mkt'],
                'price_hw': price_hw,
                'vol_hw': vol_hw,
                'Delta_Prix': price_hw - mkt_data['price_mkt'],
                'Delta_Vol': vol_hw - mkt_data['sigma_mkt']
            }
            
            results.append(result_point)
            price_errors.append(result_point['Delta_Prix'])
            vol_errors.append(result_point['Delta_Vol'])
            
        except Exception as e:
            warnings.warn(f"Erreur d'évaluation: {e}")
            continue
    
    # S'assurer que nous avons des résultats
    if not results:
        raise ValueError("Aucun résultat d'évaluation n'a pu être calculé")
    
    return {
        'a': a,
        'sigma': sigma,
        'per_point': results,
        'rmse_price': calculate_rmse(price_errors) if price_errors else 0.0,
        'rmse_vol': calculate_rmse(vol_errors) if vol_errors else 0.0,
        'mae_price': calculate_mae(price_errors) if price_errors else 0.0,
        'mae_vol': calculate_mae(vol_errors) if vol_errors else 0.0
    }

def _calibrate_grid_search(market_prices: List[Dict], P: Callable[[float], float],
                          a_init: float, sigma_init: float,
                          a_bounds: Tuple[float, float], sigma_bounds: Tuple[float, float],
                          objective: str, weight_mode: str) -> Dict:
    """Calibration par recherche sur grille"""
    a_min, a_max = a_bounds
    sigma_min, sigma_max = sigma_bounds
    
    # Grille grossière
    a_grid = np.linspace(a_min, a_max, 15)
    sigma_grid = np.linspace(sigma_min, sigma_max, 15)
    
    best_error = float('inf')
    best_params = (a_init, sigma_init)
    best_results = None
    history = []
    
    for a in a_grid:
        for sigma in sigma_grid:
            try:
                results = _evaluate_parameters(a, sigma, market_prices, P)
                error = _calculate_objective(results, objective, weight_mode)
                
                history.append({
                    'a': a, 'sigma': sigma, 'error': error,
                    'rmse_vol': results['rmse_vol']
                })
                
                if error < best_error:
                    best_error = error
                    best_params = (a, sigma)
                    best_results = results
            except Exception as e:
                warnings.warn(f"Erreur pour a={a}, sigma={sigma}: {e}")
                continue
    
    if best_results is None:
        raise ValueError("Aucune combinaison de paramètres valide trouvée")
    
    # Raffinage local
    a_star, sigma_star = best_params
    for refinement_iter in range(3):  # 3 itérations de raffinement
        a_refined = np.linspace(max(a_min, a_star*0.7), min(a_max, a_star*1.3), 8)
        sigma_refined = np.linspace(max(sigma_min, sigma_star*0.7), min(sigma_max, sigma_star*1.3), 8)
        
        improved = False
        for a in a_refined:
            try:
                results = _evaluate_parameters(a, sigma_star, market_prices, P)
                error = _calculate_objective(results, objective, weight_mode)
                
                history.append({
                    'a': a, 'sigma': sigma_star, 'error': error,
                    'rmse_vol': results['rmse_vol']
                })
                
                if error < best_error:
                    best_error = error
                    a_star = a
                    best_results = results
                    improved = True
            except Exception:
                continue
        
        for sigma in sigma_refined:
            try:
                results = _evaluate_parameters(a_star, sigma, market_prices, P)
                error = _calculate_objective(results, objective, weight_mode)
                
                history.append({
                    'a': a_star, 'sigma': sigma, 'error': error,
                    'rmse_vol': results['rmse_vol']
                })
                
                if error < best_error:
                    best_error = error
                    sigma_star = sigma
                    best_results = results
                    improved = True
            except Exception:
                continue
        
        if not improved:
            break
    
    best_results['history'] = history
    best_results['n_iter'] = len(history)
    
    return best_results

def _calibrate_least_squares(market_prices: List[Dict], P: Callable[[float], float],
                            a_init: float, sigma_init: float,
                            a_bounds: Tuple[float, float], sigma_bounds: Tuple[float, float],
                            objective: str, weight_mode: str) -> Dict:
    """Calibration par moindres carrés"""
    
    def residuals(params):
        a, sigma = params
        try:
            results = _evaluate_parameters(a, sigma, market_prices, P)
            if objective == "price":
                errors = [p['Delta_Prix'] for p in results['per_point']]
            else:  # volatility
                errors = [p['Delta_Vol'] for p in results['per_point']]
            
            # Application des poids
            weights = _calculate_weights(market_prices, weight_mode)
            return np.array(errors) * np.array(weights)
            
        except Exception as e:
            return np.ones(len(market_prices)) * 1e6
    
    # Contraintes
    bounds = ([a_bounds[0], sigma_bounds[0]], [a_bounds[1], sigma_bounds[1]])
    
    try:
        result = least_squares(
            residuals,
            [a_init, sigma_init],
            bounds=bounds,
            max_nfev=50
        )
        
        if result.success:
            a_opt, sigma_opt = result.x
            return _evaluate_parameters(a_opt, sigma_opt, market_prices, P)
        else:
            warnings.warn(f"Least squares n'a pas convergé: {result.message}")
            return _evaluate_parameters(a_init, sigma_init, market_prices, P)
        
    except Exception as e:
        warnings.warn(f"Échec calibration least_squares: {e}")
        return _calibrate_grid_search(market_prices, P, a_init, sigma_init,
                                    a_bounds, sigma_bounds, objective, weight_mode)

def _calibrate_bfgs(market_prices: List[Dict], P: Callable[[float], float],
                   a_init: float, sigma_init: float,
                   a_bounds: Tuple[float, float], sigma_bounds: Tuple[float, float],
                   objective: str, weight_mode: str,
                   max_iter: int, tol: float) -> Dict:
    """Calibration par BFGS"""
    
    def objective_function(params):
        a, sigma = params
        try:
            results = _evaluate_parameters(a, sigma, market_prices, P)
            return _calculate_objective(results, objective, weight_mode)
        except Exception:
            return 1e6
    
    # L-BFGS-B avec bornes
    try:
        result = minimize(
            objective_function,
            [a_init, sigma_init],
            method='L-BFGS-B',
            bounds=[a_bounds, sigma_bounds],
            options={'maxiter': max_iter, 'ftol': tol}
        )
        
        if result.success:
            a_opt, sigma_opt = result.x
            return _evaluate_parameters(a_opt, sigma_opt, market_prices, P)
        else:
            warnings.warn(f"L-BFGS-B n'a pas convergé: {result.message}")
            return _evaluate_parameters(a_init, sigma_init, market_prices, P)
            
    except Exception as e:
        warnings.warn(f"Échec calibration L-BFGS-B: {e}")
        return _calibrate_grid_search(market_prices, P, a_init, sigma_init,
                                    a_bounds, sigma_bounds, objective, weight_mode)

def _calculate_objective(results: Dict, objective: str, weight_mode: str) -> float:
    """Calcule la fonction objectif"""
    if not results or 'per_point' not in results:
        return 1e6
    
    if objective == "price":
        errors = [p['Delta_Prix'] for p in results['per_point']]
    else:  # volatility
        errors = [p['Delta_Vol'] for p in results['per_point']]
    
    if objective == "relative":
        # Erreur relative
        if objective == "price":
            references = [p['price_mkt'] for p in results['per_point']]
        else:
            references = [p['sigma_mkt'] for p in results['per_point']]
        
        errors = [e / ref if abs(ref) > 1e-10 else e for e, ref in zip(errors, references)]
    
    # Application des poids
    weights = _calculate_weights(results['per_point'], weight_mode)
    weighted_errors = np.array(errors) * np.array(weights)
    
    return np.sqrt(np.mean(weighted_errors**2))

def _calculate_weights(data: List[Dict], weight_mode: str) -> np.ndarray:
    """Calcule les poids pour la fonction objectif"""
    n = len(data)
    
    if weight_mode == "equal":
        return np.ones(n)
    
    elif weight_mode == "vega":
        # Poids proportionnels au vega Black
        vegas = []
        for point in data:
            try:
                from .black76 import black_swaption_vega
                vega = black_swaption_vega(
                    point.get('annuity', 1.0),
                    point.get('forward', 0.03),
                    point.get('forward', 0.03),
                    point['expiry_yr'],
                    point['sigma_mkt']
                )
                vegas.append(abs(vega))
            except:
                vegas.append(1.0)
        
        vegas = np.array(vegas)
        return vegas / np.mean(vegas) if np.mean(vegas) > 0 else np.ones(n)
    
    else:
        return np.ones(n)