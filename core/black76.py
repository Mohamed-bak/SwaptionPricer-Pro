import math
import numpy as np
import pandas as pd
from typing import List, Tuple, Optional
from scipy.special import erf, erfc  

def normal_cdf(x: np.ndarray) -> np.ndarray:
    """Fonction de répartition normale standard utilisant scipy"""
    x = np.asarray(x, dtype=float)
    return 0.5 * (1 + erf(x / np.sqrt(2)))

def normal_pdf(x: np.ndarray) -> np.ndarray:
    """Densité normale standard"""
    return np.exp(-0.5 * x * x) / np.sqrt(2 * np.pi)

def black_swaption_price(A: float, F: float, K: float, T: float, 
                        vol: float, payer: bool = True) -> float:
    """
    Prix d'une swaption selon le modèle Black-76
    
    Args:
        A: Facteur d'annuité
        F: Taux forward du swap
        K: Strike
        T: Maturité de l'option
        vol: Volatilité Black
        payer: True pour payer swaption, False pour receiver
    
    Returns:
        Prix de la swaption
    """
    if A <= 0 or T <= 0 or vol <= 0 or F <= 0 or K <= 0:
        # Prix intrinsèque
        intrinsic = max(0.0, (F - K) if payer else (K - F))
        return A * intrinsic
    
    std_dev = vol * math.sqrt(T)
    
    if std_dev < 1e-12:
        # Cas déterministe
        intrinsic = max(0.0, (F - K) if payer else (K - F))
        return A * intrinsic
    
    d1 = (math.log(F / K) + 0.5 * std_dev * std_dev) / std_dev
    d2 = d1 - std_dev
    
    if payer:
        price = A * (F * float(normal_cdf(d1)) - K * float(normal_cdf(d2)))
    else:
        price = A * (K * float(normal_cdf(-d2)) - F * float(normal_cdf(-d1)))
    
    return float(price)

def black_swaption_vega(A: float, F: float, K: float, T: float, vol: float) -> float:
    """Vega de la swaption Black-76"""
    if A <= 0 or T <= 0 or vol <= 0 or F <= 0 or K <= 0:
        return 0.0
    
    std_dev = vol * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * std_dev * std_dev) / std_dev
    
    return float(A * F * math.sqrt(T) * normal_pdf(d1))

def black_implied_vol_from_price(price: float, A: float, F: float, K: float, 
                                T: float, payer: bool = True, 
                                tol: float = 1e-8, max_iter: int = 100) -> float:
    """
    Calcule la volatilité implicite Black à partir du prix
    """
    if price <= 0 or A <= 0 or T <= 0 or F <= 0 or K <= 0:
        return 0.0
    
    # Fonction objectif
    def objective(vol):
        return black_swaption_price(A, F, K, T, vol, payer) - price
    
    # Recherche de bornes
    vol_low, vol_high = 1e-8, 5.0
    
    f_low = objective(vol_low)
    f_high = objective(vol_high)
    
    # Vérification que la solution est bracketed
    if f_low * f_high > 0:
        # Ajustement des bornes
        while f_low * f_high > 0 and vol_high < 10.0:
            vol_high *= 2
            f_high = objective(vol_high)
    
    # Méthode de bissection
    for _ in range(max_iter):
        vol_mid = 0.5 * (vol_low + vol_high)
        f_mid = objective(vol_mid)
        
        if abs(f_mid) < tol or (vol_high - vol_low) < tol:
            return vol_mid
        
        if f_low * f_mid <= 0:
            vol_high, f_high = vol_mid, f_mid
        else:
            vol_low, f_low = vol_mid, f_mid
    
    return 0.5 * (vol_low + vol_high)

def compute_market_prices(zero_curve_df: pd.DataFrame, vol_grid_df: pd.DataFrame,
                         freq: int = 2) -> pd.DataFrame:
    """
    Calcule les prix marché pour toutes les swaptions de la grille
    """
    from .curves import DiscountCurve, build_fixed_leg_times, forward_swap_rate
    
    # Construction de la courbe
    curve = DiscountCurve([
        (row['maturity_yr'], row['df']) 
        for _, row in zero_curve_df.iterrows()
    ])
    
    results = []
    
    for _, vol_row in vol_grid_df.iterrows():
        expiry = vol_row['expiry_yr']
        tenor = vol_row['tenor_yr']
        vol = vol_row['sigma_black']
        
        try:
            # Construction des flux
            times, accr = build_fixed_leg_times(expiry, tenor, freq)
            F, A = forward_swap_rate(curve.P, expiry, times, accr)
            
            # Prix ATM
            price = black_swaption_price(A, F, F, expiry, vol, payer=True)
            
            results.append({
                'expiry_yr': expiry,
                'tenor_yr': tenor,
                'sigma_black': vol,
                'forward_rate': F,
                'annuity': A,
                'price_mkt': price
            })
            
        except Exception as e:
            print(f"Erreur pour expiry={expiry}, tenor={tenor}: {e}")
            continue
    
    return pd.DataFrame(results)

def black_delta(A: float, F: float, K: float, T: float, vol: float, payer: bool = True) -> float:
    """Delta de la swaption Black-76"""
    if A <= 0 or T <= 0 or vol <= 0 or F <= 0 or K <= 0:
        return 0.0
    
    std_dev = vol * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * std_dev * std_dev) / std_dev
    
    if payer:
        return A * normal_cdf(d1)
    else:
        return -A * normal_cdf(-d1)

def black_gamma(A: float, F: float, K: float, T: float, vol: float) -> float:
    """Gamma de la swaption Black-76"""
    if A <= 0 or T <= 0 or vol <= 0 or F <= 0 or K <= 0:
        return 0.0
    
    std_dev = vol * math.sqrt(T)
    d1 = (math.log(F / K) + 0.5 * std_dev * std_dev) / std_dev
    
    return float(A * normal_pdf(d1) / (F * std_dev))