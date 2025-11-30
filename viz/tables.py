import pandas as pd
from typing import Dict, Any, List

def style_dataframe(df: pd.DataFrame, data_type: str = 'generic') -> pd.DataFrame:
    """Applique un style conditionnel aux DataFrames"""
    
    if data_type == 'curve':
        # Style pour les données de courbe
        styled_df = df.style.format({
            'maturity_yr': '{:.2f}',
            'df': '{:.6f}'
        }).background_gradient(subset=['df'], cmap='Blues')
        
    elif data_type == 'volatility':
        # Style pour les données de volatilité
        styled_df = df.style.format({
            'expiry_yr': '{:.1f}',
            'tenor_yr': '{:.1f}', 
            'sigma_black': '{:.4f}'
        }).background_gradient(subset=['sigma_black'], cmap='YlOrRd')
        
    elif data_type == 'pricing':
        # Style pour les résultats de pricing
        styled_df = df.style.format({
            'price_mkt': '{:.8f}',
            'price_hw': '{:.8f}',
            'vol_hw': '{:.6f}',
            'Delta_Prix': '{:.8f}',
            'Delta_Vol': '{:.6f}'
        }).apply(highlight_errors, subset=['Delta_Prix', 'Delta_Vol'])
        
    else:
        # Style générique
        styled_df = df.style.format(precision=4)
    
    return styled_df

def highlight_errors(s: pd.Series) -> List[str]:
    """Met en évidence les erreurs importantes"""
    styles = []
    for value in s:
        if abs(value) > s.abs().quantile(0.9):  # Top 10% des erreurs
            styles.append('background-color: #ffcccc')  # Rouge clair
        else:
            styles.append('')
    return styles

def create_calibration_summary(calibration_results: Dict) -> pd.DataFrame:
    """Crée un tableau récapitulatif de calibration"""
    if not calibration_results:
        return pd.DataFrame()
    
    summary_data = {
        'Paramètre': ['a (mean reversion)', 'σ (volatility)', 'RMSE Vol', 'RMSE Prix'],
        'Valeur': [
            f"{calibration_results.get('a', 0):.6f}",
            f"{calibration_results.get('sigma', 0):.6f}", 
            f"{calibration_results.get('rmse_vol', 0)*100:.4f}%",
            f"{calibration_results.get('rmse_price', 0):.8f}"
        ],
        'Statut': [
            '✅ Calibré' if calibration_results.get('a') else '❌ Non calibré',
            '✅ Calibré' if calibration_results.get('sigma') else '❌ Non calibré',
            '✅ Acceptable' if calibration_results.get('rmse_vol', 1) < 0.01 else '⚠️ Élevé',
            '✅ Acceptable' if calibration_results.get('rmse_price', 1) < 0.0001 else '⚠️ Élevé'
        ]
    }
    
    return pd.DataFrame(summary_data)

def create_pricing_comparison_table(pricing_results: Dict) -> pd.DataFrame:
    """Crée un tableau de comparaison des prix"""
    if not pricing_results:
        return pd.DataFrame()
    
    comparison_data = {
        'Modèle': ['Black-76 (Marché)', 'Hull-White', 'Différence'],
        'Prix': [
            pricing_results.get('price_black', 'N/A'),
            pricing_results.get('price_hw', 'N/A'),
            pricing_results.get('price_hw', 0) - pricing_results.get('price_black', 0)
        ],
        'Volatilité': [
            f"{pricing_results.get('vol_market', 0)*100:.4f}%" if pricing_results.get('vol_market') else 'N/A',
            f"{pricing_results.get('vol_implied', 0)*100:.4f}%",
            f"{(pricing_results.get('vol_implied', 0) - pricing_results.get('vol_market', 0))*100:+.4f}%" if pricing_results.get('vol_market') else 'N/A'
        ]
    }
    
    df = pd.DataFrame(comparison_data)
    
    # Formatage conditionnel
    def format_price(x):
        if isinstance(x, (int, float)):
            return f"{x:.8f}"
        return str(x)
    
    df['Prix'] = df['Prix'].apply(format_price)
    
    return df