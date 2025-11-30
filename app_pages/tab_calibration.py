import streamlit as st
import pandas as pd
import numpy as np
from core.calibration import calibrate_hw_surface
from core.metrics import calculate_calibration_metrics
from viz.plots import (
    plot_calibration_convergence,
    plot_parameter_space,
    plot_calibration_results,
    plot_residuals_analysis
)

def render():
    """Onglet de calibration du modèle Hull-White"""
    
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #e9ecef 0%, #dee2e6 100%);
        padding: 25px;
        border-radius: 15px;
        color: #2c3e50;
        margin-bottom: 25px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        border: 1px solid #ced4da;
    ">
        <h2 style="color: #2c3e50; margin: 0; font-size: 2.2rem;">
            🔧 Calibration de Hull-White
        </h2>
        <p style="color: #495057; margin: 10px 0 0 0; opacity: 0.9; font-size: 1.1rem;">
            Calibrez le modèle de Hull-White sur les données de marché
        </p>
    </div>
""", unsafe_allow_html=True)
    
    # Vérification des prérequis
    if st.session_state.zero_curve_df is None:
        st.warning("📊 Veuillez charger une courbe zéro-coupon")
        return
    
    if st.session_state.vol_grid_df is None:
        st.warning("📈 Veuillez charger une surface de volatilité")
        return
    
    if st.session_state.market_prices is None:
        st.warning("💰 Veuillez d'abord calculer les prix marché (onglet Données)")
        return
    
    # Configuration de la calibration
    with st.expander("⚙️ Configuration calibration", expanded=True):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("Paramètres initiaux")
            a_init = st.number_input(
                "a initial", 
                min_value=0.001, 
                max_value=0.10, 
                value=0.01,
                step=0.001,
                format="%.3f"
            )
            sigma_init = st.number_input(
                "σ initial", 
                min_value=0.008, 
                max_value=0.020 , 
                value=0.008 ,
                step=0.001,
                format="%.3f"
            )
        
        with col2:
            st.subheader("Bornes calibration")
            a_min, a_max = st.slider(
                "Intervalle a",
                min_value=0.001,
                max_value=0.5,
                value=(0.01, 0.3),
                step=0.001
            )
            sigma_min, sigma_max = st.slider(
                "Intervalle σ",
                min_value=0.001,
                max_value=0.1,
                value=(0.005, 0.05),
                step=0.001
            )
        
        with col3:
            st.subheader("Options avancées")
            max_iter = st.number_input(
                "Itérations max",
                min_value=10,
                max_value=1000,
                value=100
            )
            tolerance = st.number_input(
                "Tolérance",
                min_value=1e-8,
                max_value=1e-2,
                value=1e-4,
                format="%.0e"
            )
    
    # Bouton de calibration
    if st.button("🎯 Lancer la calibration", type="primary", use_container_width=True):
        with st.spinner("Calibration en cours... Cette opération peut prendre quelques secondes"):
            try:
                calibration_results = calibrate_hw_surface(
                    zero_curve_df=st.session_state.zero_curve_df,
                    vol_grid_df=st.session_state.vol_grid_df,
                    a_init=a_init,
                    sigma_init=sigma_init,
                    a_bounds=(a_min, a_max),
                    sigma_bounds=(sigma_min, sigma_max),
                    calibrate=st.session_state.calibrate_hw,
                    method=st.session_state.calibration_method,
                    objective=st.session_state.objective_function,
                    weight_mode=st.session_state.weighting,
                    max_iter=max_iter,
                    tol=tolerance,
                    freq=st.session_state.fixed_freq
                )
                
                st.session_state.calibration_results = calibration_results
                st.success("✅ Calibration terminée avec succès!")
                
            except Exception as e:
                st.error(f"❌ Erreur lors de la calibration: {e}")
                return
    
    # Affichage des résultats
    if st.session_state.get('calibration_results'):
        results = st.session_state.calibration_results
        
        # Métriques principales
        st.subheader("📊 Résultats de calibration")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Paramètre a", f"{results['a']:.6f}")
        with col2:
            st.metric("Paramètre σ", f"{results['sigma']:.6f}")
        with col3:
            st.metric("RMSE Vol", f"{results['rmse_vol']*100:.3f}%")
        with col4:
            st.metric("Itérations", results.get('n_iter', 'N/A'))
        
        # Visualisations
        tab1, tab2, tab3, tab4 = st.tabs([
            "📈 Convergence", "🎯 Espace paramètres", "📊 Résultats", "🔍 Résidus"
        ])
        
        with tab1:
            if 'history' in results:
                fig_conv = plot_calibration_convergence(results['history'])
                st.plotly_chart(fig_conv, use_container_width=True)
            else:
                st.info("Historique de convergence non disponible")
        
        with tab2:
            fig_space = plot_parameter_space(results)
            st.plotly_chart(fig_space, use_container_width=True)
        
        with tab3:
            fig_results = plot_calibration_results(results['per_point'])
            st.plotly_chart(fig_results, use_container_width=True)
            
            # Tableau détaillé
            st.subheader("📋 Détail par point")
            results_df = pd.DataFrame(results['per_point'])
            st.dataframe(
                results_df.style.format({
                    'sigma_mkt': '{:.4f}',
                    'vol_hw': '{:.4f}',
                    'price_mkt': '{:.8f}',
                    'price_hw': '{:.8f}',
                    'Delta_Vol': '{:.6f}',
                    'Delta_Prix': '{:.8f}'
                }),
                use_container_width=True
            )
        
        with tab4:
            fig_residuals = plot_residuals_analysis(results['per_point'])
            st.plotly_chart(fig_residuals, use_container_width=True)
            
            # Métriques statistiques des résidus
            metrics = calculate_calibration_metrics(results['per_point'])
            st.subheader("📐 Métriques statistiques")
            
            metric_cols = st.columns(4)
            metrics_display = {
                "Biais vol": f"{metrics['vol_bias']*100:+.3f}%",
                "Écart-type vol": f"{metrics['vol_std']*100:.3f}%",
                "Biais prix": f"{metrics['price_bias']:+.8f}",
                "Écart-type prix": f"{metrics['price_std']:.8f}"
            }
            
            for col, (name, value) in zip(metric_cols, metrics_display.items()):
                with col:
                    st.metric(name, value)
        
        # Export des résultats
        st.subheader("📤 Export des résultats")
        col_export, col_report = st.columns(2)
        
        with col_export:
            if st.button("💾 Exporter résultats calibration"):
                # Implémenter l'export CSV
                csv_data = pd.DataFrame(results['per_point']).to_csv(index=False)
                st.download_button(
                    label="📥 Télécharger CSV",
                    data=csv_data,
                    file_name="calibration_results.csv",
                    mime="text/csv"
                )

    
    else:
        # État avant calibration
        st.info("""
        🎯 **En attente de calibration**
        
        Configurez les paramètres ci-dessus et cliquez sur **"Lancer la calibration"**
        pour ajuster le modèle Hull-White aux données marché.
        
        **Paramètres actuels:**
        - Méthode: `{method}`
        - Objectif: `{objective}`
        - Pondération: `{weighting}`
        """.format(
            method=st.session_state.calibration_method,
            objective=st.session_state.objective_function,
            weighting=st.session_state.weighting
        ))