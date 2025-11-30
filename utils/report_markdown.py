from datetime import datetime
from typing import Dict, List
import pandas as pd

def generate_comprehensive_report(session_state: Dict) -> str:
    """Génère un rapport Markdown complet"""
    
    report = []
    report.append("# 📊 Rapport SwaptionPricer")
    report.append(f"*Généré le {datetime.now().strftime('%Y-%m-%d à %H:%M')}*")
    report.append("")
    
    # Section données
    report.append("## 📈 Données d'Entrée")
    report.extend(generate_data_section(session_state))
    report.append("")
    
    # Section calibration
    if session_state.get('calibration_results'):
        report.append("## 🔧 Résultats de Calibration")
        report.extend(generate_calibration_section(session_state))
        report.append("")
    
    # Section pricing
    if session_state.get('pricing_results'):
        report.append("## 💸 Résultats de Pricing")
        report.extend(generate_pricing_section(session_state))
        report.append("")
    
    # Section recommandations
    report.append("## 🎯 Recommandations et Insights")
    report.extend(generate_recommendations_section(session_state))
    report.append("")
    
    return "\n".join(report)

def generate_data_section(session_state: Dict) -> List[str]:
    """Génère la section données du rapport"""
    section = []
    
    # Courbe zéro-coupon
    curve_df = session_state.get('zero_curve_df')
    if curve_df is not None:
        section.append("### Courbe Zéro-Coupon")
        section.append(f"- **Nombre de points** : {len(curve_df)}")
        section.append(f"- **Maturité minimale** : {curve_df['maturity_yr'].min():.2f} ans")
        section.append(f"- **Maturité maximale** : {curve_df['maturity_yr'].max():.2f} ans")
        
        # Statistiques des taux
        curve_df_copy = curve_df.copy()
        curve_df_copy['zero_rate'] = -np.log(curve_df_copy['df']) / curve_df_copy['maturity_yr']
        section.append(f"- **Taux moyen** : {curve_df_copy['zero_rate'].mean()*100:.3f}%")
        section.append(f"- **Écart-type des taux** : {curve_df_copy['zero_rate'].std()*100:.3f}%")
    
    # Surface de volatilité
    vol_df = session_state.get('vol_grid_df')
    if vol_df is not None:
        section.append("### Surface de Volatilité")
        section.append(f"- **Nombre de points** : {len(vol_df)}")
        section.append(f"- **Expiries uniques** : {vol_df['expiry_yr'].nunique()}")
        section.append(f"- **Tenors uniques** : {vol_df['tenor_yr'].nunique()}")
        section.append(f"- **Volatilité moyenne** : {vol_df['sigma_black'].mean()*100:.2f}%")
        section.append(f"- **Plage de volatilités** : {vol_df['sigma_black'].min()*100:.2f}% - {vol_df['sigma_black'].max()*100:.2f}%")
    
    return section

def generate_calibration_section(session_state: Dict) -> List[str]:
    """Génère la section calibration du rapport"""
    section = []
    cal_results = session_state.get('calibration_results', {})
    
    section.append("### Paramètres Calibrés")
    section.append(f"- **a (mean reversion)** : {cal_results.get('a', 0):.6f}")
    section.append(f"- **σ (volatility)** : {cal_results.get('sigma', 0):.6f}")
    
    # Métriques de performance
    if 'per_point' in cal_results:
        df_results = pd.DataFrame(cal_results['per_point'])
        
        vol_errors = df_results['Delta_Vol'] * 100
        price_errors = df_results['Delta_Prix']
        
        section.append("### Performance de Calibration")
        section.append(f"- **RMSE Volatilité** : {cal_results.get('rmse_vol', 0)*100:.4f}%")
        section.append(f"- **MAE Volatilité** : {vol_errors.abs().mean():.4f}%")
        section.append(f"- **Biais Volatilité** : {vol_errors.mean():+.4f}%")
        section.append(f"- **RMSE Prix** : {np.sqrt((price_errors**2).mean()):.8f}")
        
        # Analyse par segment
        section.append("### Analyse par Segment")
        
        # Par expiry
        expiry_stats = df_results.groupby('expiry_yr')['Delta_Vol'].agg(['mean', 'std']).round(6)
        for expiry, stats in expiry_stats.iterrows():
            section.append(f"- **Expiry {expiry}y** : {stats['mean']*100:+.4f}% ± {stats['std']*100:.4f}%")
    
    return section

def generate_pricing_section(session_state: Dict) -> List[str]:
    """Génère la section pricing du rapport"""
    section = []
    pricing_results = session_state.get('pricing_results', {})
    
    if not pricing_results:
        return section
    
    characteristics = pricing_results.get('characteristics', {})
    
    section.append("### Caractéristiques du Swap")
    section.append(f"- **Type** : {'Payer' if characteristics.get('payer', True) else 'Receiver'}")
    section.append(f"- **Maturité** : {characteristics.get('expiry', 0):.2f} ans")
    section.append(f"- **Tenor** : {characteristics.get('tenor', 0):.2f} ans")
    section.append(f"- **Taux Forward** : {characteristics.get('F', 0)*100:.4f}%")
    section.append(f"- **Strike** : {characteristics.get('strike', 0)*100:.4f}%")
    
    section.append("### Résultats de Pricing")
    section.append(f"- **Prix Hull-White** : {pricing_results.get('price_hw', 0):.8f}")
    
    if pricing_results.get('price_black') is not None:
        section.append(f"- **Prix Black-76** : {pricing_results.get('price_black', 0):.8f}")
        price_diff = pricing_results.get('price_hw', 0) - pricing_results.get('price_black', 0)
        section.append(f"- **Différence de prix** : {price_diff:+.8f}")
    
    section.append(f"- **Volatilité implicite HW** : {pricing_results.get('vol_implied', 0)*100:.4f}%")
    
    if pricing_results.get('vol_market') is not None:
        vol_diff = (pricing_results.get('vol_implied', 0) - pricing_results.get('vol_market', 0)) * 100
        section.append(f"- **Différence de volatilité** : {vol_diff:+.4f}%")
    
    return section

def generate_recommendations_section(session_state: Dict) -> List[str]:
    """Génère la section recommandations du rapport"""
    section = []
    
    cal_results = session_state.get('calibration_results', {})
    
    # Évaluation de la qualité de calibration
    rmse_vol = cal_results.get('rmse_vol', 1)
    
    if rmse_vol < 0.005:  # 0.5%
        section.append("✅ **Qualité excellente** - Le modèle s'ajuste parfaitement aux données marché")
    elif rmse_vol < 0.01:  # 1%
        section.append("⚠️ **Qualité bonne** - Quelques écarts mineurs observés")
    elif rmse_vol < 0.02:  # 2%
        section.append("⚠️ **Qualité acceptable** - Écarts modérés nécessitant une surveillance")
    else:
        section.append("❌ **Qualité insuffisante** - Recalibration recommandée")
    
    # Recommandations spécifiques
    section.append("### Recommandations")
    
    if session_state.get('calibration_results'):
        a_value = cal_results.get('a', 0)
        sigma_value = cal_results.get('sigma', 0)
        
        if a_value < 0.01:
            section.append("- 📈 **Paramètre a très faible** - Considérer une borne inférieure plus élevée")
        elif a_value > 0.2:
            section.append("- 📉 **Paramètre a élevé** - Vérifier la stabilité du modèle")
        
        if sigma_value < 0.005:
            section.append("- 📈 **Volatilité très faible** - Possible sous-estimation du risque")
        elif sigma_value > 0.03:
            section.append("- 📉 **Volatilité élevée** - Vérifier la cohérence avec le marché")
    
    # Recommandations générales
    section.append("### Bonnes Pratiques")
    section.append("- 🔄 **Recalibration régulière** - Au moins mensuelle en marché normal")
    section.append("- 📊 **Surveillance des résidus** - Détection précoce des dérives")
    section.append("- 🎯 **Tests de robustesse** - Validation sur différentes périodes")
    section.append("- 📈 **Backtesting** - Comparaison avec réalisations historiques")
    
    return section

# Import nécessaire pour les calculs
import numpy as np