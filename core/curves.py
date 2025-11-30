import numpy as np
from typing import List, Tuple, Callable
import math

class DiscountCurve:
    """Courbe d'actualisation avec interpolation linéaire sur les log facteurs"""
    
    def __init__(self, nodes: List[Tuple[float, float]]):
        """
        Args:
            nodes: Liste de tuples (maturité en années, facteur d'actualisation)
        """
        nodes = sorted(nodes, key=lambda x: x[0])
        self.T = np.array([t for t, _ in nodes], dtype=float)
        self.df = np.array([df for _, df in nodes], dtype=float)
        
        # Vérifications
        if len(self.T) == 0:
            raise ValueError("Au moins un noeud requis")
        if not np.all(np.diff(self.T) > 0):
            raise ValueError("Les maturités doivent être strictement croissantes")
        if np.any(self.df <= 0) or np.any(self.df > 1):
            raise ValueError("Les facteurs d'actualisation doivent être dans ]0,1]")
    
    def P(self, t: float) -> float:
        """Facteur d'actualisation pour la maturité t"""
        t = float(t)
        
        # Extrapolation avant le premier point
        if t <= self.T[0]:
            if t < 0:
                raise ValueError("Maturité négative")
            if t == 0:
                return 1.0
            # Extrapolation exponentielle
            r0 = -math.log(self.df[0]) / self.T[0]
            return math.exp(-r0 * t)
        
        # Extrapolation après le dernier point
        if t >= self.T[-1]:
            # Utiliser le dernier taux forward
            if len(self.T) >= 2:
                T1, df1 = self.T[-2], self.df[-2]
                T2, df2 = self.T[-1], self.df[-1]
                r_forward = -math.log(df2/df1) / (T2 - T1)
            else:
                r_forward = -math.log(self.df[-1]) / self.T[-1]
            return self.df[-1] * math.exp(-r_forward * (t - self.T[-1]))
        
        # Interpolation linéaire sur les log facteurs
        idx = np.searchsorted(self.T, t) - 1
        T1, T2 = self.T[idx], self.T[idx + 1]
        df1, df2 = self.df[idx], self.df[idx + 1]
        
        # Interpolation log-linéaire
        r1 = -math.log(df1) / T1 if T1 > 0 else 0
        r2 = -math.log(df2) / T2
        
        # Taux forward constant entre T1 et T2
        if abs(T2 - T1) < 1e-12:
            return df1
        
        r_forward = -math.log(df2/df1) / (T2 - T1)
        return df1 * math.exp(-r_forward * (t - T1))
    
    def zero_rate(self, t: float, compounding: str = "continuous") -> float:
        """Taux zéro pour la maturité t"""
        df = self.P(t)
        
        if t <= 0:
            return 0.0
        
        if compounding == "continuous":
            return -math.log(df) / t
        elif compounding == "annual":
            return (df ** (-1/t) - 1)
        else:
            raise ValueError(f"Compounding {compounding} non supporté")
    
    def forward_rate(self, t1: float, t2: float) -> float:
        """Taux forward entre t1 et t2"""
        if t2 <= t1:
            raise ValueError("t2 doit être > t1")
        
        df1 = self.P(t1)
        df2 = self.P(t2)
        
        return (df1/df2 - 1) / (t2 - t1)

def build_fixed_leg_times(T_expiry: float, tenor_years: float, freq: int) -> Tuple[List[float], List[float]]:
    """Génère les dates de paiement et les accruals pour la jambe fixe"""
    n = int(round(tenor_years * freq))
    dt = 1.0 / freq
    times = [T_expiry + (i + 1) * dt for i in range(n)]
    accr = [dt] * n
    return times, accr

def annuity(P: Callable[[float], float], times: List[float], accr: List[float]) -> float:
    """Calcule le facteur d'annuité"""
    if len(times) != len(accr):
        raise ValueError("times et accr doivent avoir la même longueur")
    
    P0 = np.array([P(t) for t in times], dtype=float)
    return float(np.dot(P0, accr))

def forward_swap_rate(P: Callable[[float], float], T0: float, 
                     times: List[float], accr: List[float]) -> Tuple[float, float]:
    """Calcule le taux forward du swap et l'annuité"""
    P0_T0 = P(T0)
    P0_Tn = P(times[-1])
    A = annuity(P, times, accr)
    
    if A <= 0:
        raise ValueError("Annuité non positive")
    
    return (P0_T0 - P0_Tn) / A, A

class FlatCurve(DiscountCurve):
    """Courbe plate (taux constant)"""
    
    def __init__(self, r: float = 0.02):
        """Args: r: Taux constant (continu)"""
        self.r = float(r)
        super().__init__([(1.0, math.exp(-r))])  # Noeud artificiel
    
    def P(self, t: float) -> float:
        return math.exp(-self.r * t)
    
    def zero_rate(self, t: float, compounding: str = "continuous") -> float:
        return self.r