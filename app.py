#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SwaptionPricer - Application principale
Point d'entrée Streamlit pour la valorisation des swaptions
"""

import streamlit as st
from app_pages.sidebar import sidebar_controls
from app_pages import (
    tab_intro, 
    tab_data, 
    tab_calibration, 
    tab_pricing, 
    tab_report, 
    tab_about
)

# Import des styles personnalisés
from assets.styles import apply_custom_styles, en_tete_main

# Configuration de la page
st.set_page_config(
    page_title="SwaptionPricer",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Application des styles CSS personnalisés
en_tete_main()
apply_custom_styles()



# Initialisation de l'état de la session
if 'initialized' not in st.session_state:
    st.session_state.initialized = True
    st.session_state.zero_curve_df = None
    st.session_state.vol_grid_df = None
    st.session_state.swap_specs_df = None
    st.session_state.market_prices = None
    st.session_state.calibration_results = None
    st.session_state.pricing_results = None

# Barre latérale
sidebar_controls()

# Navigation par onglets
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🏦 Accuil",
    "📊 Données Marché", 
    "🔧 Calibration HW",
    "💸 Pricing Swaption",
    "📈 Rapport",
    "ℹ️ À propos"
])

with tab1:
    tab_intro.render()

with tab2:
    tab_data.render()

with tab3:
    tab_calibration.render()

with tab4:
    tab_pricing.render()

with tab5:
    tab_report.render()

with tab6:
    tab_about.tab_about()



# --- Pied de page ---
st.markdown("""
    <div style='text-align: center; margin-top: 20px; padding: 15px; background: #f8f9fa; border-radius: 10px;'>
        <p style='color: #666; font-size: 0.75em; margin: 0 0 5px 0;'>
            <strong>SwaptionPricer Pro</strong>
        </p>
        <p style='color: #888; font-size: 0.7em; margin: 0;'>
            © 2025 — Développé par Mohamed BAK
        </p>
    </div>
            
""", unsafe_allow_html=True)    


