#tab_report.py
import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict
import plotly.graph_objects as go
from datetime import datetime

# Import des modules personnalisés (avec gestion d'erreur)
try:
    from utils.report_markdown import generate_comprehensive_report
    from viz.plots import create_summary_dashboard
except ImportError as e:
    st.error(f"❌ Erreur d'importation des modules: {e}")
    st.stop()

def render():
    """Onglet de rapport et synthèse - Version corrigée"""
    
    # Header amélioré avec état du système
    render_header()
    
    # Vérification des données avec état détaillé
    data_status = check_data_availability()
    
    if not data_status["has_minimal_data"]:
        render_pre_generation_state(data_status)
        return
    
    # Section principale avec génération de rapport
    render_main_section(data_status)

def render_header():
    """Affiche l'en-tête avec statut du système"""



    st.markdown(f"""
<div style="
    background: linear-gradient(135deg, #d9e4ff 0%, #e8d9ff 100%);
    padding: 30px;
    border-radius: 15px;
    color: #2d2d2d;
    margin-bottom: 25px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.10);
    border: none;
">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h1 style="color: #2d2d2d; margin: 0; font-size: 2.4rem; font-weight: 700;">
                📊 Rapport & Synthèse
            </h1>
            <p style="color: #4a4a4a; margin: 10px 0 0 0; font-size: 1.1rem;">
                Analyse quantitative complète et génération de rapports
            </p>
        </div>
        <div style="text-align: right; background: rgba(255,255,255,0.6); padding: 15px; border-radius: 10px;">
            <div style="font-size: 0.9rem; opacity: 0.9;">Dernière mise à jour</div>
            <div style="font-weight: bold; font-size: 1.1rem;">
                {datetime.now().strftime('%d/%m/%Y %H:%M')}
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)






def check_data_availability() -> Dict[str, bool]:
    """Vérifie la disponibilité des données et retourne le statut"""
    
    status = {
        "has_zero_curve": st.session_state.zero_curve_df is not None and len(st.session_state.zero_curve_df) > 0,
        "has_vol_grid": st.session_state.vol_grid_df is not None and len(st.session_state.vol_grid_df) > 0,
        "has_calibration": st.session_state.get('calibration_results') is not None,
        "has_pricing": st.session_state.get('pricing_results') is not None
    }
    
    status["has_minimal_data"] = status["has_zero_curve"] and status["has_vol_grid"]
    status["has_full_analysis"] = status["has_minimal_data"] and status["has_calibration"] and status["has_pricing"]
    
    return status

def render_pre_generation_state(data_status: Dict[str, bool]):
    """Affiche l'état avant génération du rapport"""
    
    # Cartes de statut améliorées
    st.subheader("📋 État du Système")
    
    cols = st.columns(4)
    
    with cols[0]:
        status = data_status["has_zero_curve"]
        icon = "✅" if status else "❌"
        st.metric("Courbe des Taux", icon, 
                 f"{len(st.session_state.zero_curve_df) if status else 0} points")
    
    with cols[1]:
        status = data_status["has_vol_grid"]
        icon = "✅" if status else "❌"
        st.metric("Surface Volatilité", icon,
                 f"{len(st.session_state.vol_grid_df) if status else 0} points")
    
    with cols[2]:
        status = data_status["has_calibration"]
        icon = "✅" if status else "⚠️"
        st.metric("Calibration HW", icon)
    
    with cols[3]:
        status = data_status["has_pricing"]
        icon = "✅" if status else "ℹ️"
        st.metric("Analyse Pricing", icon)
    
    # Messages contextuels
    if not data_status["has_minimal_data"]:
        st.error("""
        ## 🚫 Action Requise
        
        **Données de marché insuffisantes** - Chargez les données suivantes dans l'onglet **Données de Marché** :
        
        - 📈 Courbe des taux zéro-coupon
        - 🌊 Surface de volatilité
        
        Sans ces données de base, l'analyse quantitative ne peut pas être effectuée.
        """)
    else:
        st.success("""
        ## 🚀 Prêt pour l'Analyse
        
        Les données de marché sont chargées. Cliquez sur **"Générer le Rapport Complet"** 
        pour lancer l'analyse quantitative.
        """)
    
    # Fonctionnalités disponibles
    st.markdown("### 🎯 Fonctionnalités Disponibles")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **📈 Analytics:**
        - ✅ Analyse statistique des données
        - 📊 Performance de calibration
        - 🎯 Métriques de qualité
        - 📉 Analyse des résidus
        """)
    
    with col2:
        st.markdown("""
        **📋 Reporting:**
        - ✅ Rapport Markdown complet
        - 📊 Visualisations interactives
        - 📤 Export multi-formats
        - 📝 Recommandations
        """)
    
    # Bouton de génération
    if data_status["has_minimal_data"]:
        st.markdown("---")
        if st.button("🔄 Générer le Rapport Complet", type="primary", use_container_width=True):
            generate_report()

def render_main_section(data_status: Dict[str, bool]):
    """Affiche la section principale avec génération de rapport"""
    
    # Bouton de génération principal
    if st.button("🚀 Générer le Rapport Complet", type="primary", use_container_width=True):
        generate_report()
    
    # Affichage du rapport existant
    if st.session_state.get('current_report'):
        display_report_interface()
    else:
        st.info("""
        ## 📋 Rapport Non Généré
        
        Cliquez sur le bouton **"Générer le Rapport Complet"** pour créer :
        
        - Analyse quantitative des données
        - Visualisations interactives
        - Métriques de performance
        - Rapport structuré
        """)

def generate_report():
    """Génère le rapport complet"""
    
    with st.spinner("🔄 Génération du rapport en cours..."):
        try:
            # Génération du rapport Markdown
            report_md = generate_comprehensive_report(st.session_state)
            st.session_state.current_report = report_md
            st.session_state.report_generation_time = datetime.now()
            
            # Dashboard visuel si calibration disponible
            if st.session_state.get('calibration_results'):
                comparison_data = st.session_state.calibration_results['per_point']
                fig_dashboard = create_summary_dashboard(comparison_data, st.session_state.calibration_results)
                st.session_state.current_dashboard = fig_dashboard
            
            st.success("✅ Rapport généré avec succès!")
            st.rerun()
            
        except Exception as e:
            st.error(f"❌ Erreur lors de la génération: {str(e)}")

def display_report_interface():
    """Affiche l'interface complète du rapport"""
    
    # En-tête du rapport
    st.markdown(f"""
    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 4px solid #667eea; margin-bottom: 20px;">
        <h3 style="margin: 0; color: #2c3e50;">📋 Rapport d'Analyse Quantitative</h3>
        <p style="margin: 5px 0 0 0; color: #6c757d;">
            Généré le {st.session_state.get('report_generation_time', datetime.now()).strftime('%d/%m/%Y à %H:%M')}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation par onglets
    tab1, tab2, tab3 = st.tabs(["📊 Tableau de Bord", "📄 Rapport Complet", "📐 Métriques Détaillées"])
    
    with tab1:
        display_dashboard_tab()
    
    with tab2:
        display_full_report_tab()
    
    with tab3:
        display_metrics_tab()

def display_dashboard_tab():
    """Affiche l'onglet tableau de bord"""
    
    st.subheader("📊 Tableau de Bord Interactif")
    
    if st.session_state.get('current_dashboard'):
        st.plotly_chart(st.session_state.current_dashboard, use_container_width=True)
    else:
        st.info("Tableau de bord non disponible - calibration requise")

def display_full_report_tab():
    """Affiche l'onglet rapport complet"""
    
    st.subheader("📄 Rapport d'Analyse Complet")
    
    if st.session_state.get('current_report'):
        st.markdown(st.session_state.current_report)
    else:
        st.warning("Aucun rapport disponible")

def display_metrics_tab():
    """Affiche l'onglet des métriques détaillées"""
    
    st.subheader("📐 Métriques de Performance")
    
    if not st.session_state.get('calibration_results'):
        st.warning("Calibration requise pour les métriques détaillées")
        return
    
    results = st.session_state.calibration_results
    comparison_data = results.get('per_point', [])
    
    if not comparison_data:
        st.error("Données de comparaison non disponibles")
        return
    
    df = pd.DataFrame(comparison_data)
    
    # Métriques principales
    st.markdown("### 🎯 Métriques Globales")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### Volatilité")
        vol_errors = df['Delta_Vol'].dropna()
        
        if len(vol_errors) > 0:
            st.metric("RMSE", f"{np.sqrt(np.mean(vol_errors**2))*100:.3f}%")
            st.metric("MAE", f"{np.mean(np.abs(vol_errors))*100:.3f}%")
    
    with col2:
        st.markdown("#### Prix")
        price_errors = df['Delta_Prix'].dropna()
        
        if len(price_errors) > 0:
            st.metric("RMSE", f"{np.sqrt(np.mean(price_errors**2)):.6f}")
            st.metric("MAE", f"{np.mean(np.abs(price_errors)):.6f}")
    
    with col3:
        st.markdown("#### Distribution")
        if len(vol_errors) > 0:
            st.metric("Biais", f"{vol_errors.mean()*100:+.3f}%")
            st.metric("Points", len(vol_errors))
    
    # Export simplifié
    st.markdown("### 💾 Export des Données")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📥 Exporter Rapport Markdown", use_container_width=True):
            if st.session_state.get('current_report'):
                st.download_button(
                    label="📥 Télécharger .md",
                    data=st.session_state.current_report,
                    file_name=f"rapport_swaptions_{datetime.now().strftime('%Y%m%d_%H%M')}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
    
    with col2:
        if st.button("📊 Exporter Données Calibration", use_container_width=True):
            if st.session_state.get('calibration_results'):
                df = pd.DataFrame(st.session_state.calibration_results['per_point'])
                csv_data = df.to_csv(index=False)
                st.download_button(
                    label="📥 Télécharger .csv",
                    data=csv_data,
                    file_name=f"calibration_data_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )

# Point d'entrée principal
if __name__ == "__main__":
    render()