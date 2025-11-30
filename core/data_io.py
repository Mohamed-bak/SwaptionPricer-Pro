import pandas as pd
import numpy as np
from typing import Optional, Tuple, Dict, Any


def load_curve(file) -> Optional[pd.DataFrame]:
    """Charge et valide un fichier de courbe zéro-coupon"""
    if file is None:
        return None
    
    try:
        # Lecture du fichier
        if file.name.endswith('.parquet'):
            df = pd.read_parquet(file)
        else:
            df = pd.read_csv(file)
        
        # Normalisation des noms de colonnes
        df.columns = df.columns.str.lower()
        
        # Conversion selon le format
        if 'zero_rate' in df.columns and 'maturity_yr' in df.columns:
            # Conversion taux zéro -> facteur d'actualisation
            df['df'] = np.exp(-df['zero_rate'] * df['maturity_yr'])
        elif 'df' not in df.columns:
            raise ValueError("Colonnes requises: 'maturity_yr' et 'df' ou 'zero_rate'")
        
        # Validation basique
        df = df[['maturity_yr', 'df']].dropna().sort_values('maturity_yr')
        
        # Vérification de la cohérence
        if (df['maturity_yr'] < 0).any():
            raise ValueError("Les maturités doivent être positives")
        if (df['df'] <= 0).any() or (df['df'] > 1).any():
            raise ValueError("Les facteurs d'actualisation doivent être dans ]0,1]")
        
        return df.reset_index(drop=True)
        
    except Exception as e:
        raise ValueError(f"Erreur chargement courbe: {e}")

def load_vols(file) -> Optional[pd.DataFrame]:
    """Charge et valide un fichier de surface de volatilité"""
    if file is None:
        return None
    
    try:
        # Lecture du fichier
        if file.name.endswith('.parquet'):
            df = pd.read_parquet(file)
        else:
            df = pd.read_csv(file)
        
        # Normalisation des noms de colonnes
        df.columns = df.columns.str.lower()
        
        # Conversion bps -> décimal si nécessaire
        if 'sigma_black_bps' in df.columns:
            df['sigma_black'] = df['sigma_black_bps'] / 10000.0
        elif 'sigma_black' not in df.columns:
            raise ValueError("Colonne 'sigma_black' ou 'sigma_black_bps' requise")
        
        # Colonnes requises
        required_cols = ['expiry_yr', 'tenor_yr', 'sigma_black']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Colonnes manquantes: {missing_cols}")
        
        # Validation
        df = df[required_cols].dropna()
        
        if (df['expiry_yr'] < 0).any() or (df['tenor_yr'] < 0).any():
            raise ValueError("Expiries et tenors doivent être positifs")
        if (df['sigma_black'] < 0).any():
            raise ValueError("Les volatilités doivent être positives")
        
        return df.reset_index(drop=True)
        
    except Exception as e:
        raise ValueError(f"Erreur chargement volatilités: {e}")

def load_swaps(file) -> Optional[pd.DataFrame]:
    """Charge les spécifications de swaptions"""
    if file is None:
        return None
    
    try:
        if file.name.endswith('.parquet'):
            df = pd.read_parquet(file)
        else:
            df = pd.read_csv(file)
        
        # Colonnes attendues
        expected_cols = ['exercise_T0_yr', 'tenor_yr', 'freq_per_year', 'strike_mode']
        
        # Vérification des colonnes minimales
        missing_cols = [col for col in expected_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Colonnes manquantes: {missing_cols}")
        
        return df
        
    except Exception as e:
        raise ValueError(f"Erreur chargement swaps: {e}")

def validate_curve_data(curve_df: pd.DataFrame) -> Dict[str, Any]:
    """Valide la structure des données de courbe"""
    validation = {
        "is_valid": False,
        "message": "",
        "warnings": []
    }
    
    try:
        if curve_df is None:
            validation["message"] = "Aucune donnée fournie"
            return validation
        
        # Vérification des colonnes
        required_cols = ['maturity_yr', 'df']
        missing_cols = [col for col in required_cols if col not in curve_df.columns]
        if missing_cols:
            validation["message"] = f"Colonnes manquantes: {missing_cols}"
            return validation
        
        # Vérification des valeurs
        if curve_df['maturity_yr'].min() < 0:
            validation["message"] = "Maturités négatives détectées"
            return validation
        
        if (curve_df['df'] <= 0).any() or (curve_df['df'] > 1).any():
            validation["message"] = "Facteurs d'actualisation hors de ]0,1]"
            return validation
        
        # Vérification de la monotonie
        if not curve_df['maturity_yr'].is_monotonic_increasing:
            validation["warnings"].append("Les maturités ne sont pas triées")
        
        # Vérification des doublons
        if curve_df['maturity_yr'].duplicated().any():
            validation["warnings"].append("Maturités dupliquées détectées")
        
        validation["is_valid"] = True
        validation["message"] = "Données valides"
        
    except Exception as e:
        validation["message"] = f"Erreur de validation: {e}"
    
    return validation

def validate_vol_data(vol_df: pd.DataFrame) -> Dict[str, Any]:
    """Valide la structure des données de volatilité"""
    validation = {
        "is_valid": False,
        "message": "",
        "warnings": []
    }
    
    try:
        if vol_df is None:
            validation["message"] = "Aucune donnée fournie"
            return validation
        
        required_cols = ['expiry_yr', 'tenor_yr', 'sigma_black']
        missing_cols = [col for col in required_cols if col not in vol_df.columns]
        if missing_cols:
            validation["message"] = f"Colonnes manquantes: {missing_cols}"
            return validation
        
        # Vérifications de base
        if (vol_df['expiry_yr'] < 0).any() or (vol_df['tenor_yr'] < 0).any():
            validation["message"] = "Expiries ou tenors négatifs"
            return validation
        
        if (vol_df['sigma_black'] < 0).any():
            validation["message"] = "Volatilités négatives détectées"
            return validation
        
        # Vérifications avancées
        if vol_df['sigma_black'].max() > 2.0:  # 200%
            validation["warnings"].append("Volatilités très élevées détectées")
        
        # Vérification de la couverture
        unique_expiries = vol_df['expiry_yr'].nunique()
        unique_tenors = vol_df['tenor_yr'].nunique()
        
        if unique_expiries < 2 or unique_tenors < 2:
            validation["warnings"].append("Surface de vol peu diversifiée")
        
        validation["is_valid"] = True
        validation["message"] = "Données valides"
        
    except Exception as e:
        validation["message"] = f"Erreur de validation: {e}"
    
    return validation

def example_data() -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Génère des données d'exemple synthétiques"""
    
    # Courbe zéro-coupon forme Nelson-Siegel bach ykon une vraie courbe
    def nelson_siegel(t, beta0, beta1, beta2, tau):
        factor = (1 - np.exp(-t/tau)) / (t/tau)
        return beta0 + beta1 * factor + beta2 * (factor - np.exp(-t/tau))
    
    maturities = np.linspace(0.25, 30, 120)
    rates = nelson_siegel(maturities, 0.02, -0.01, 0.005, 2.0)
    dfs = np.exp(-rates * maturities)
    
    curve_df = pd.DataFrame({
        'maturity_yr': maturities,
        'df': dfs
    })
    
    # Surface de volatilité
    expiries = [1, 2, 3, 5, 7, 10]
    tenors = [1, 2, 5, 10, 20]
    
    vol_data = []
    for expiry in expiries:
        for tenor in tenors:
            # Volatilité décroissante avec l'expiry et le tenor
            base_vol = 0.20 * np.exp(-0.1 * expiry) * np.exp(-0.05 * tenor)
            # Ajout de bruit
            vol = max(0.01, base_vol + np.random.normal(0, 0.01))
            
            vol_data.append({
                'expiry_yr': expiry,
                'tenor_yr': tenor,
                'sigma_black': vol
            })
    
    vol_df = pd.DataFrame(vol_data)
    
    # Spécifications de swaptions (exemple simple)
    swaps_df = pd.DataFrame({
        'exercise_T0_yr': [1.0, 2.0, 5.0],
        'tenor_yr': [5.0, 10.0, 10.0],
        'freq_per_year': [2, 2, 2],
        'strike_mode': ['ATM', 'ATM', 'FIXE'],
        'strike_value': [None, None, 0.03]
    })
    
    return curve_df, vol_df, swaps_df