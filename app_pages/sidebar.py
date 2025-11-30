import streamlit as st
from core.data_io import load_curve, load_vols, load_swaps, example_data

def sidebar_controls():
    """Contrôles de la barre latérale"""
    
    st.sidebar.title("📈 SwaptionPricer Pro")
    st.sidebar.markdown("---")
    
    # Section données
    st.sidebar.header("📂 Données d'entrée")
    
    with st.sidebar.expander("Chargement des fichiers", expanded=True):
        # Upload de fichiers
        curve_file = st.file_uploader(
            "Courbe zéro-coupon", 
            type=["csv", "parquet"],
            help="Colonnes attendues: maturity_yr, df ou zero_rate"
        )
        
        vol_file = st.file_uploader(
            "Surface de volatilité", 
            type=["csv", "parquet"],
            help="Colonnes attendues: expiry_yr, tenor_yr, sigma_black"
        )
        
        swaps_file = st.file_uploader(
            "Spécifications swaptions", 
            type=["csv", "parquet"],
            help="Colonnes: exercise_T0_yr, tenor_yr, freq_per_year, strike_mode"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Importer fichiers", use_container_width=True):
                try:
                    st.session_state.zero_curve_df = load_curve(curve_file)
                    st.session_state.vol_grid_df = load_vols(vol_file)
                    st.session_state.swap_specs_df = load_swaps(swaps_file)
                    st.success("Fichiers chargés avec succès!")
                except Exception as e:
                    st.error(f"Erreur lors du chargement: {e}")
        
        with col2:
            if st.button("🔄 Données exemple", use_container_width=True):
                st.session_state.zero_curve_df, st.session_state.vol_grid_df, st.session_state.swap_specs_df = example_data()
                st.info("Données d'exemple chargées")
    
    # Conventions
    st.sidebar.header("📏 Conventions")
    with st.sidebar.expander("Paramètres de marché"):
        st.session_state.day_count = st.selectbox(
            "Day Count",
            ["ACT/365", "30/360", "ACT/360", "ACT/ACT"],
            index=0
        )
        
        st.session_state.fixed_freq = st.selectbox(
            "Fréquence fixe",
            [1, 2, 4],
            index=1,
            format_func=lambda x: f"{x} par an"
        )
        
        st.session_state.currency = st.selectbox(
            "Devise",
            ["EUR", "USD", "GBP", "JPY"],
            index=0
        )
    
    # Paramètres Hull-White
    st.sidebar.header("🧪 Paramètres HW")
    with st.sidebar.expander("Configuration calibration"):
        st.session_state.calibrate_hw = st.checkbox(
            "Calibrer a et sigma", 
            value=True,
            help="Si désactivé, utilise les valeurs manuelles ci-dessous"
        )
        
        col_a, col_sigma = st.columns(2)
        with col_a:
            st.session_state.hw_a = st.slider(
                "a (mean reversion)",
                min_value=0.001,
                max_value=0.30,
                value=0.05,
                step=0.001,
                format="%.3f"
            )
        
        with col_sigma:
            st.session_state.hw_sigma = st.slider(
                "σ (volatility)",
                min_value=0.001,
                max_value=0.05,
                value=0.01,
                step=0.001,
                format="%.3f"
            )
    
    # Options algorithmiques
    st.sidebar.header("⚙️ Options calcul")
    with st.sidebar.expander("Configuration avancée"):
        st.session_state.calibration_method = st.selectbox(
            "Méthode calibration",
            ["grid_search", "bfgs", "least_squares"],
            index=0,
            format_func=lambda x: {
                "grid_search": "Recherche grille",
                "bfgs": "BFGS",
                "least_squares": "Moindres carrés"
            }[x]
        )
        
        st.session_state.objective_function = st.selectbox(
            "Fonction objectif",
            ["price", "volatility", "relative"],
            index=1,
            format_func=lambda x: {
                "price": "Erreur prix",
                "volatility": "Erreur volatilité", 
                "relative": "Erreur relative"
            }[x]
        )
        
        st.session_state.weighting = st.selectbox(
            "Pondération",
            ["equal", "vega", "notional"],
            index=0,
            format_func=lambda x: {
                "equal": "Égale",
                "vega": "Par vega",
                "notional": "Par notionnel"
            }[x]
        )
    
    # Actions globales
    st.sidebar.markdown("---")
    st.sidebar.header("🚀 Actions")
    
    col_reset, col_export = st.sidebar.columns(2)
    with col_reset:
        if st.button("🔄 Tout réinitialiser", use_container_width=True):
            for key in list(st.session_state.keys()):
                if key != 'initialized':
                    del st.session_state[key]
            st.rerun()
    
    with col_export:
        if st.button("📤 Exporter résultats", use_container_width=True):
            st.info("Fonctionnalité d'export à implémenter")
    
    # Statut de l'application
    st.sidebar.markdown("---")
    st.sidebar.header("📊 Statut")
    
    status_cols = st.sidebar.columns(2)
    with status_cols[0]:
        curve_status = "✅" if st.session_state.zero_curve_df is not None else "❌"
        st.metric("Courbe", curve_status)
    
    with status_cols[1]:
        vol_status = "✅" if st.session_state.vol_grid_df is not None else "❌"
        st.metric("Volatilités", vol_status)
    
    if st.session_state.get('calibration_results'):
        cal_status = "✅"
        st.sidebar.success("Modèle calibré!")
    else:
        cal_status = "⏳"
        st.sidebar.info("En attente de calibration")