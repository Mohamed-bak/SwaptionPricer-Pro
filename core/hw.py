import math
import numpy as np
from typing import List, Tuple, Dict, Callable, Optional

def B_func(a: float, t: float, T: float) -> float:
    """Fonction B(t,T) du modèle Hull-White"""
    if abs(a) < 1e-10:
        return T - t  # Limite quand a -> 0
    
    return (1.0 - math.exp(-a * (T - t))) / a

def alpha_i_closed_form(a: float, sigma: float, T: float, ti: float) -> float:
    """
    Calcule alpha_i pour la formule semi-fermée Hull-White
    alpha_i = σ * |B(T, ti)| * sqrt((1 - exp(-2aT))/(2a))
    """
    if abs(ti - T) < 1e-14:
        return 0.0
    
    B_T_ti = B_func(a, T, ti)
    
    if abs(a) < 1e-10:
        var_int = T  # Limite quand a -> 0
    else:
        var_int = (1.0 - math.exp(-2.0 * a * T)) / (2.0 * a)
    
    return sigma * abs(B_T_ti) * math.sqrt(var_int)

def _swap_coeffs_c(K: float, accr: List[float]) -> np.ndarray:
    """Coefficients pour la décomposition de Jamshidian"""
    n = len(accr)
    coeffs = [-1.0]  # c0 = -1 (flux à T0)
    
    # Coefficients pour les flux intermédiaires
    for j in range(n - 1):
        coeffs.append(K * accr[j])
    
    # Dernier coefficient (capital + dernier coupon)
    coeffs.append(K * accr[-1] + 1.0)
    
    return np.array(coeffs, dtype=float)

def _safe_root_bisection(fun: Callable[[float], float], 
                        x_low: float = -40.0, 
                        x_high: float = 40.0,
                        tol: float = 1e-12, 
                        max_iter: int = 200) -> float:
    """
    Recherche de racine robuste par méthode de bissection
    """
    f_low = fun(x_low)
    f_high = fun(x_high)
    
    # Vérification que la racine est bracketed
    if f_low * f_high > 0:
        # Élargissement des bornes si nécessaire
        for widen in [80.0, 160.0, 320.0]:
            x_low, x_high = -widen, widen
            f_low, f_high = fun(x_low), fun(x_high)
            if f_low * f_high <= 0:
                break
        else:
            raise RuntimeError("Impossible de bracketer la racine")
    
    # Bissection
    for _ in range(max_iter):
        x_mid = 0.5 * (x_low + x_high)
        f_mid = fun(x_mid)
        
        if abs(f_mid) < tol or (x_high - x_low) < tol:
            return x_mid
        
        if f_low * f_mid <= 0:
            x_high, f_high = x_mid, f_mid
        else:
            x_low, f_low = x_mid, f_mid
    
    return 0.5 * (x_low + x_high)

def price_swaption_HW_physical(a: float, sigma: float,
                              P: Callable[[float], float],
                              T: float,
                              pay_times: List[float],
                              accr: List[float],
                              K: float,
                              payer: bool = True) -> Tuple[float, Dict]:
    """
    Prix d'une swaption européenne sous Hull-White 1F via décomposition de Jamshidian
    
    Returns:
        Tuple (prix, détails de calcul)
    """
    # Construction des temps et coefficients
    times = [T] + list(pay_times)  # t0 = T, t1...tn = dates de paiement
    c = _swap_coeffs_c(K, accr)
    
    # Prix zéro-coupon en t=0
    P0 = np.array([P(t) for t in times], dtype=float)
    
    # Calcul des alpha_i
    alphas = np.array([alpha_i_closed_form(a, sigma, T, ti) for ti in times], dtype=float)
    alphas[0] = 0.0  # alpha pour T est 0
    
    # Préfacteurs exponentiels
    exp_pref = np.exp(-0.5 * alphas * alphas)
    
    # Fonction pour trouver kappa
    def F(kappa: float) -> float:
        return float(np.dot(c * P0, exp_pref * np.exp(-alphas * kappa)))
    
    # Recherche de kappa
    try:
        kappa = _safe_root_bisection(F, -40.0, 40.0)
    except RuntimeError as e:
        raise RuntimeError(f"Échec de la recherche de kappa: {e}")
    
    # Calcul du prix selon le type
    from .black76 import normal_cdf
    
    if payer:
        # Swaption payer = put sur le swap
        vals = -c * P0 * normal_cdf(-(kappa + alphas))
        price = float(np.sum(vals))
    else:
        # Swaption receiver = call sur le swap  
        vals = c * P0 * normal_cdf(kappa + alphas)
        price = float(np.sum(vals))
    
    # Conversion explicite en types Python natifs pour éviter les problèmes
    details = {
        'times': times,  # Déjà une liste Python
        'coeffs': c.tolist() if isinstance(c, np.ndarray) else c,
        'P0': P0.tolist() if isinstance(P0, np.ndarray) else P0,
        'alphas': alphas.tolist() if isinstance(alphas, np.ndarray) else alphas,
        'kappa': float(kappa),
        'component_values': vals.tolist() if isinstance(vals, np.ndarray) else vals,
        'exp_pref': exp_pref.tolist() if isinstance(exp_pref, np.ndarray) else exp_pref
    }
    
    return price, details

def hw_bond_price(a: float, sigma: float, r0: float, t: float, T: float) -> float:
    """
    Prix d'une obligation zéro-coupon sous Hull-White
    P(t,T) = A(t,T) * exp(-B(t,T) * r_t)
    """
    B_val = B_func(a, t, T)
    
    if abs(a) < 1e-10:
        # Cas Vasicek (a=0)
        A_val = math.exp(0.5 * sigma * sigma * t * B_val * B_val)
    else:
        A_val = math.exp(
            (B_func(a, 0, T) - B_func(a, 0, t)) * 
            (sigma * sigma / (2 * a * a) - r0) -
            (sigma * sigma / (4 * a)) * B_val * B_val * (1 - math.exp(-2 * a * t))
        )
    
    return A_val * math.exp(-B_val * r0)

def hw_theta(a: float, sigma: float, forward_curve: Callable[[float], float], t: float) -> float:
    """
    Calcule theta(t) pour fitter la courbe forward initiale
    theta(t) = df_curve(t)/dt + a * f_curve(t) + sigma^2/(2a) * (1 - exp(-2at))
    """
    # Approximation numérique de la dérivée
    dt = 1e-4
    f_t = forward_curve(t)
    f_t_plus = forward_curve(t + dt)
    df_dt = (f_t_plus - f_t) / dt
    
    if abs(a) < 1e-10:
        theta = df_dt + sigma * sigma * t
    else:
        theta = df_dt + a * f_t + (sigma * sigma / (2 * a)) * (1 - math.exp(-2 * a * t))
    
    return theta

# Fonctions utilitaires pour le modèle HW
def hw_instantaneous_vol(a: float, sigma: float, t: float) -> float:
    """Volatilité instantanée du taux court"""
    return sigma * math.exp(-a * t)

def hw_variance_r(a: float, sigma: float, t: float) -> float:
    """Variance du taux court r_t"""
    if abs(a) < 1e-10:
        return sigma * sigma * t
    else:
        return (sigma * sigma / (2 * a)) * (1 - math.exp(-2 * a * t))

def hw_bond_volatility(a: float, sigma: float, t: float, T: float) -> float:
    """Volatilité d'une obligation zéro-coupon"""
    B_val = B_func(a, t, T)
    return sigma * B_val * math.sqrt(hw_variance_r(a, sigma, t))