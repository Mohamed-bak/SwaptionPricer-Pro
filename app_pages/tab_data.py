import streamlit as st
import numpy as np
from core.data_io import validate_curve_data, validate_vol_data
from core.black76 import compute_market_prices
from viz.plots import (
    plot_zero_curve, 
    plot_vol_surface, 
    create_empty_plot
)
from viz.tables import style_dataframe

def render():
    """Onglet de visualisation et validation des données"""



    # === EN-TÊTE AVEC MÉTRIQUES PRINCIPALES ===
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
            📊 Données de Marché
        </h2>
        <p style="color: #495057; margin: 10px 0 0 0; opacity: 0.9; font-size: 1.1rem;">
            Disponibilisez, validez et visualisez vos données de marché
        </p>
    </div>
""", unsafe_allow_html=True)
    
    # Vérification de la présence des données
    if st.session_state.zero_curve_df is None or st.session_state.vol_grid_df is None:
        st.warning("""
        ⚠️ **Données manquantes**
        
        Veuillez charger une courbe zéro-coupon et une surface de volatilité 
        dans la barre latérale, ou utiliser les données d'exemple.
        """)
        return
    
    # Validation des données
    with st.expander("✅ Validation des données", expanded=True):
        col1, col2 = st.columns(2)
        
        with col1:
            curve_validation = validate_curve_data(st.session_state.zero_curve_df)
            if curve_validation["is_valid"]:
                st.success("**Courbe zéro-coupon** - Format valide")
            else:
                st.error(f"**Courbe zéro-coupon** - {curve_validation['message']}")
            
            st.metric("Points courbe", len(st.session_state.zero_curve_df))
            st.metric("Maturité max", f"{st.session_state.zero_curve_df['maturity_yr'].max():.1f} ans")
        
        with col2:
            vol_validation = validate_vol_data(st.session_state.vol_grid_df)
            if vol_validation["is_valid"]:
                st.success("**Surface de vol** - Format valide")
            else:
                st.error(f"**Surface de vol** - {vol_validation['message']}")
            
            st.metric("Points vol", len(st.session_state.vol_grid_df))
            st.metric(
                "Expiries uniques", 
                st.session_state.vol_grid_df['expiry_yr'].nunique()
            )
    
    # Visualisations
    tab1, tab2, tab3 = st.tabs(["📈 Courbes", "🌊 Surface Vol", "📋 Données Brutes"])
    
    with tab1:
        st.subheader("Courbe des Taux")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig_curve = plot_zero_curve(st.session_state.zero_curve_df)
            st.plotly_chart(fig_curve, use_container_width=True)
        
        with col2:
            st.subheader("Statistiques courbe")
            curve_stats = calculate_curve_stats(st.session_state.zero_curve_df)
            for stat, value in curve_stats.items():
                st.metric(stat, value)
    
    with tab2:
        st.subheader("Surface de Volatilité")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            fig_surface = plot_vol_surface(st.session_state.vol_grid_df)
            st.plotly_chart(fig_surface, use_container_width=True)
        
        with col2:
            st.subheader("Slices temporelles")
            selected_expiry = st.selectbox(
                "Choisir une expiry",
                options=sorted(st.session_state.vol_grid_df['expiry_yr'].unique())
            )
            
            slice_data = st.session_state.vol_grid_df[
                st.session_state.vol_grid_df['expiry_yr'] == selected_expiry
            ]
            for _, row in slice_data.iterrows():
                st.metric(
                    f"Tenor {row['tenor_yr']}y", 
                    f"{row['sigma_black']*100:.2f}%"
                )
    
    with tab3:
        st.subheader("Données Brutes")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Courbe zéro-coupon**")
            styled_curve = style_dataframe(st.session_state.zero_curve_df, 'curve')
            st.dataframe(styled_curve, use_container_width=True)
        
        with col2:
            st.write("**Surface de volatilité**")
            styled_vols = style_dataframe(st.session_state.vol_grid_df, 'volatility')
            st.dataframe(styled_vols, use_container_width=True)
    
    # Calcul des prix marché
    st.subheader("🎯 Calcul des Prix Marché")
    
    if st.button("💰 Calculer prix Black-76", type="primary"):
        with st.spinner("Calcul des prix marché..."):
            try:
                market_prices = compute_market_prices(
                    st.session_state.zero_curve_df,
                    st.session_state.vol_grid_df,
                    freq=st.session_state.fixed_freq
                )
                st.session_state.market_prices = market_prices
                st.success(f"✅ {len(market_prices)} prix marché calculés")
                
                # Affichage des résultats
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Prix calculés**")
                    st.dataframe(market_prices.head(10), use_container_width=True)
                
                with col2:
                    st.write("**Distribution des prix**")
                    fig_prices = plot_price_distribution(market_prices)
                    st.plotly_chart(fig_prices, use_container_width=True)
                    
            except Exception as e:
                st.error(f"Erreur lors du calcul: {e}")

def calculate_curve_stats(curve_df):
    """Calcule les statistiques descriptives de la courbe"""
    stats = {}
    
    if curve_df is not None:
        stats["Points"] = len(curve_df)
        stats["Maturité min"] = f"{curve_df['maturity_yr'].min():.2f} ans"
        stats["Maturité max"] = f"{curve_df['maturity_yr'].max():.2f} ans"
        
        # Taux moyen approximatif
        avg_rate = -np.log(curve_df['df'].iloc[-1]) / curve_df['maturity_yr'].iloc[-1]
        stats["Taux moyen"] = f"{avg_rate*100:.2f}%"
    
    return stats

def plot_price_distribution(market_prices):
    """Graphique de distribution des prix"""
    import plotly.express as px
    
    # Vérifier que la colonne existe
    if market_prices is None or 'price_mkt' not in market_prices.columns:
        return create_empty_plot("Données de prix non disponibles")
    
    fig = px.histogram(
        market_prices, 
        x='price_mkt',
        title="Distribution des Prix Marché",
        labels={'price_mkt': 'Prix Black-76'}
    )
    
    fig.update_layout(
        showlegend=False,
        template="plotly_white"
    )
    
    return fig