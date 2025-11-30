import streamlit as st
import pandas as pd
import numpy as np
from core.curves import DiscountCurve
from core.black76 import black_swaption_price, black_implied_vol_from_price
from core.hw import price_swaption_HW_physical
from viz.plots import (
    plot_jamshidian_decomposition,
    plot_price_sensitivity,
    plot_vol_smile_comparison
)

from assets.styles import  get_success_style

def render():
    # Appliquer un style spécifique
    st.markdown(get_success_style(), unsafe_allow_html=True)
    """Onglet de pricing individuel de swaptions"""
    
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
            💸 Pricing Swaption
        </h2>
        <p style="color: #495057; margin: 10px 0 0 0; opacity: 0.9; font-size: 1.1rem;">
            Calculez le prix des swaptions avec le modèle calibré
        </p>
    </div>
""", unsafe_allow_html=True)
    
    # Vérification des prérequis
    if st.session_state.zero_curve_df is None:
        st.warning("📊 Veuillez charger une courbe zéro-coupon dans l'onglet Données")
        return
    
    # Configuration du pricing
    with st.expander("🎛️ Configuration du swap", expanded=True):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("Caractéristiques")
            option_type = st.radio(
                "Type de swaption",
                ["Payer", "Receiver"],
                horizontal=True
            )
            payer = option_type == "Payer"
            
            expiry = st.number_input(
                "Maturité (T) en années",
                min_value=0.25,
                max_value=30.0,
                value=2.0,
                step=0.25
            )
            
            tenor = st.number_input(
                "Tenor du swap en années", 
                min_value=1.0,
                max_value=30.0,
                value=5.0,
                step=0.5
            )
        
        with col2:
            st.subheader("Strike et notionnel")
            strike_mode = st.radio(
                "Mode strike",
                ["ATM", "Fixe"],
                horizontal=True
            )
            
            if strike_mode == "Fixe":
                strike = st.number_input(
                    "Strike (taux annuel)",
                    min_value=0.0001,
                    max_value=0.50,
                    value=0.03,
                    step=0.0001,
                    format="%.4f"
                )
            else:
                strike = None  # Sera calculé comme ATM
            
            notional = st.number_input(
                "Notionnel",
                min_value=1_000_000,
                max_value=1_000_000_000,
                value=10_000_000,
                step=1_000_000
            )
        
        with col3:
            st.subheader("Paramètres modèle")
            use_calibrated = st.checkbox(
                "Utiliser paramètres calibrés",
                value=True,
                help="Utilise les paramètres a et σ de la calibration si disponible"
            )
            
            if use_calibrated and st.session_state.get('calibration_results'):
                a = st.session_state.calibration_results['a']
                sigma = st.session_state.calibration_results['sigma']
                st.info(f"a = {a:.4f}, σ = {sigma:.4f}")
            else:
                a = st.number_input(
                    "Paramètre a",
                    min_value=0.001,
                    max_value=0.5,
                    value=0.05,
                    step=0.001,
                    format="%.3f"
                )
                sigma = st.number_input(
                    "Paramètre σ", 
                    min_value=0.001,
                    max_value=0.1,
                    value=0.01,
                    step=0.001,
                    format="%.3f"
                )
    
    # Construction de la courbe
    try:
        curve = DiscountCurve([
            (row['maturity_yr'], row['df']) 
            for _, row in st.session_state.zero_curve_df.iterrows()
        ])
    except Exception as e:
        st.error(f"❌ Erreur construction courbe: {e}")
        return
    
    # Calcul des caractéristiques du swap
    try:
        from core.calibration import build_fixed_leg_times, forward_swap_rate
        
        times, accr = build_fixed_leg_times(expiry, tenor, st.session_state.fixed_freq)
        F, A = forward_swap_rate(curve.P, expiry, times, accr)
        
        if strike_mode == "ATM":
            strike = F
        
        # Affichage des caractéristiques
        st.subheader("📐 Caractéristiques du swap")
        
        char_cols = st.columns(4)
        with char_cols[0]:
            st.metric("Taux Forward", f"{F*100:.3f}%")
        with char_cols[1]:
            st.metric("Annuité", f"{A:.4f}")
        with char_cols[2]:
            st.metric("Strike", f"{strike*100:.3f}%")
        with char_cols[3]:
            moneyness = (F - strike) / strike * 100 if strike != 0 else 0
            st.metric("Moneyness", f"{moneyness:+.2f}%")
            
    except Exception as e:
        st.error(f"❌ Erreur calcul caractéristiques swap: {e}")
        return
    
    # Recherche de volatilité marché
    def find_market_vol(expiry, tenor):
        """Trouve la volatilité marché la plus proche"""
        if st.session_state.vol_grid_df is None:
            return None
        
        vol_df = st.session_state.vol_grid_df
        if len(vol_df) == 0:
            return None
            
        # Calcul des distances
        distances = np.sqrt(
            (vol_df['expiry_yr'] - expiry)**2 + (vol_df['tenor_yr'] - tenor)**2
        )
        
        closest_idx = distances.idxmin()
        if distances[closest_idx] <= 0.5:  # Tolerance de 0.5 an
            return vol_df.iloc[closest_idx]['sigma_black']
        
        return None
    
    vol_market = find_market_vol(expiry, tenor)
    
    # Bouton de pricing
    if st.button("🎯 Calculer le prix", type="primary", use_container_width=True):
        with st.spinner("Calcul en cours..."):
            try:
                # Prix Black-76 (si vol disponible)
                price_black = None
                if vol_market is not None:
                    price_black = black_swaption_price(A, F, strike, expiry, vol_market, payer)
                
                # Prix Hull-White
                price_hw, hw_details = price_swaption_HW_physical(
                    a, sigma, curve.P, expiry, times, accr, strike, payer
                )
                
                # Vérification que hw_details a le format attendu
                if not hw_details or 'component_values' not in hw_details:
                    st.error("Erreur dans le calcul des détails HW")
                    return
                
                # Conversion des données si nécessaire
                if isinstance(hw_details['component_values'], np.ndarray):
                    hw_details['component_values'] = hw_details['component_values'].tolist()
                if isinstance(hw_details.get('coeffs'), np.ndarray):
                    hw_details['coeffs'] = hw_details['coeffs'].tolist()
                if isinstance(hw_details.get('P0'), np.ndarray):
                    hw_details['P0'] = hw_details['P0'].tolist()
                if isinstance(hw_details.get('alphas'), np.ndarray):
                    hw_details['alphas'] = hw_details['alphas'].tolist()
                
                # Vol implicite HW
                vol_implied = black_implied_vol_from_price(price_hw, A, F, strike, expiry, payer)
                
                # Stockage des résultats
                pricing_results = {
                    'price_black': price_black,
                    'price_hw': price_hw,
                    'vol_market': vol_market,
                    'vol_implied': vol_implied,
                    'hw_details': hw_details,
                    'characteristics': {
                        'F': F, 'A': A, 'strike': strike, 'expiry': expiry,
                        'tenor': tenor, 'payer': payer
                    }
                }
                
                st.session_state.pricing_results = pricing_results
                st.success("✅ Pricing terminé!")
                
            except Exception as e:
                st.error(f"❌ Erreur lors du pricing: {str(e)}")
                import traceback
                st.code(traceback.format_exc())
    
    # Affichage des résultats
    if st.session_state.get('pricing_results'):
        results = st.session_state.pricing_results
        
        st.subheader("💰 Résultats du pricing")
        
        # Métriques principales
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            price_hw_notional = (results['price_hw'] * notional / 100) if results['price_hw'] is not None else 0
            st.metric(
                "Prix HW", 
                f"{price_hw_notional:,.0f} {st.session_state.currency}",
                help="Prix pour le notionnel spécifié"
            )
        with col2:
            if results['price_black'] is not None:
                price_black_notional = (results['price_black'] * notional / 100)
                st.metric(
                    "Prix Black", 
                    f"{price_black_notional:,.0f} {st.session_state.currency}"
                )
            else:
                st.metric("Prix Black", "N/A")
        with col3:
            if results['vol_implied'] is not None:
                st.metric("Vol implicite HW", f"{results['vol_implied']*100:.2f}%")
            else:
                st.metric("Vol implicite HW", "N/A")
        with col4:
            if results['vol_market'] is not None and results['vol_implied'] is not None:
                vol_diff = (results['vol_implied'] - results['vol_market']) * 100
                st.metric(
                    "Vol marché", 
                    f"{results['vol_market']*100:.2f}%",
                    delta=f"{vol_diff:+.2f}%"
                )
            else:
                st.metric("Vol marché", "N/A" if results['vol_market'] is None else f"{results['vol_market']*100:.2f}%")
        
        # Visualisations
        tab1, tab2, tab3 = st.tabs(["🧩 Décomposition", "📊 Sensibilité", "🌊 Smile Vol"])
        
        with tab1:
            if 'hw_details' in results:
                fig_jamshidian = plot_jamshidian_decomposition(results['hw_details'])
                st.plotly_chart(fig_jamshidian, use_container_width=True)
            else:
                st.info("Détails de calcul non disponibles")
        
        with tab2:
            fig_sensitivity = plot_price_sensitivity(results, curve.P, times, accr)
            st.plotly_chart(fig_sensitivity, use_container_width=True)
        
        with tab3:
            if results['vol_market'] is not None and 'characteristics' in results:
                fig_smile = plot_vol_smile_comparison(
                    results, 
                    results['characteristics']['strike'], 
                    results['characteristics']['F']
                )
                st.plotly_chart(fig_smile, use_container_width=True)
            else:
                st.info("Données marché nécessaires pour le smile de volatilité")
        
        # Détails techniques
        with st.expander("🔍 Détails techniques"):
            col_tech1, col_tech2 = st.columns(2)
            
            with col_tech1:
                st.write("**Paramètres utilisés**")
                tech_data = {
                    'Paramètre a': f"{a:.6f}",
                    'Paramètre σ': f"{sigma:.6f}",
                    'kappa (Jamshidian)': f"{results['hw_details'].get('kappa', 'N/A'):.4f}"
                }
                
                for param, value in tech_data.items():
                    st.text(f"{param}: {value}")
            
            with col_tech2:
                st.write("**Caractéristiques taux**")
                try:
                    rates_data = {
                        'Taux forward': f"{F*100:.4f}%",
                        'Taux spot 2Y': f"{curve.zero_rate(2.0)*100:.4f}%",
                        'Taux spot 5Y': f"{curve.zero_rate(5.0)*100:.4f}%",
                        'Taux spot 10Y': f"{curve.zero_rate(10.0)*100:.4f}%"
                    }
                    
                    for rate, value in rates_data.items():
                        st.text(f"{rate}: {value}")
                except:
                    st.text("Informations taux non disponibles")
    
    else:
        # État avant calcul
        st.info("""
        🎯 **Configuration actuelle:**
        
        - **Type**: {type_swaption}
        - **Maturité**: {expiry} ans
        - **Tenor**: {tenor} ans  
        - **Strike**: {strike_mode} ({strike_value})
        - **Modèle**: {model_type}
        
        Cliquez sur **"Calculer le prix"** pour lancer le pricing.
        """.format(
            type_swaption=option_type,
            expiry=expiry,
            tenor=tenor,
            strike_mode=strike_mode,
            strike_value=f"{strike*100:.3f}%" if strike_mode == "Fixe" else "ATM",
            model_type="HW calibré" if use_calibrated and st.session_state.get('calibration_results') else "HW manuel"
        ))
        
        if vol_market is not None:
            st.success(f"📈 Volatilité marché trouvée: {vol_market*100:.2f}%")
        else:
            st.warning("⚠️ Aucune volatilité marché trouvée pour cette maturité/tenor")

# Fonction utilitaire pour calculer le taux court
def calculate_short_rate(a, sigma):
    """Calcule le taux court implicite (simplifié)"""
    # Implémentation simplifiée - dans un cas réel, cela nécessiterait 
    # la calibration complète de la courbe des taux
    return a * sigma  # Approximation très simplifiée