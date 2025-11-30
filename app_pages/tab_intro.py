import streamlit as st
import plotly.graph_objects as go
from assets.styles import en_tete_titre_accuil

def render():
    """Page d'introduction et présentation - Organisation pédagogique"""
    
    #en_tete_titre()
    
    # 1. INTRODUCTION ET VISION - En premier pour capter l'attention
    en_tete_titre_accuil()

    # 2. WORKFLOW GLOBAL - Pour comprendre le processus
    st.markdown("""
    <div style="background: #ffffff; padding: 30px; border-radius: 16px; border: 1px solid #e0e0e0; margin-bottom: 35px; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
        <h3 style="color: #2c3e50; margin-bottom: 25px; border-bottom: 3px solid #3498db; padding-bottom: 12px;">📋 Workflow Global du Processus</h3>
    """, unsafe_allow_html=True)
    
    # Diagramme de workflow amélioré
    fig = go.Figure()
    
    nodes_x = [0.1, 0.25, 0.45, 0.65, 0.85]
    nodes_y = [0.5, 0.5, 0.5, 0.5, 0.5]
    
    colors = ['#3498db', '#2ecc71', '#e74c3c', '#9b59b6', '#f39c12']
    
    fig.add_trace(go.Scatter(
        x=nodes_x,
        y=nodes_y,
        mode='markers+text',
        marker=dict(size=120, color=colors, line=dict(width=4, color='white'), opacity=0.95),
        text=['📊<br>Données<br>Marché', '⚡<br>Pricing<br>Black-76', '🔧<br>Calibration<br>HW1F', '💸<br>Pricing<br>HW', '📈<br>Analyse<br>Comparative'],
        textposition="middle center",
        textfont=dict(size=11, color='white', family="Arial Black"),
        hoverinfo='none'
    ))
    
    for i in range(len(nodes_x)-1):
        fig.add_annotation(
            x=nodes_x[i] + 0.12,
            y=nodes_y[i],
            ax=nodes_x[i] + 0.02,
            ay=nodes_y[i],
            xref='x', yref='y',
            axref='x', ayref='y',
            text='',
            showarrow=True,
            arrowhead=4,
            arrowsize=1.3,
            arrowwidth=3.5,
            arrowcolor='#34495e'
        )
    
    fig.update_layout(
        height=260,
        showlegend=False,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1]),
        margin=dict(l=25, r=25, t=15, b=15),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Légende du workflow
    st.markdown("""
    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; margin-top: 15px;">
        <div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 15px; text-align: center;">
            <div>
                <div style="color: #3498db; font-weight: bold;">📊 Données</div>
                <div style="font-size: 0.85rem; color: #666;">Chargement et validation des données marché</div>
            </div>
            <div>
                <div style="color: #2ecc71; font-weight: bold;">⚡ Black-76</div>
                <div style="font-size: 0.85rem; color: #666;">Pricing référence sous modèle standard</div>
            </div>
            <div>
                <div style="color: #e74c3c; font-weight: bold;">🔧 Calibration</div>
                <div style="font-size: 0.85rem; color: #666;">Ajustement modèle HW aux données marché</div>
            </div>
            <div>
                <div style="color: #9b59b6; font-weight: bold;">💸 Pricing HW</div>
                <div style="font-size: 0.85rem; color: #666;">Évaluation sous modèle structurel</div>
            </div>
            <div>
                <div style="color: #f39c12; font-weight: bold;">📈 Analyse</div>
                <div style="font-size: 0.85rem; color: #666;">Comparaison et validation des résultats</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

    # 3. CADRE MATHÉMATIQUE - Fondements théoriques
    st.markdown("""
    <div style="background: #ffffff; padding: 30px; border-radius: 16px; border: 1px solid #e0e0e0; margin-bottom: 35px; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
        <h3 style="color: #2c3e50; margin-bottom: 25px; border-bottom: 3px solid #e74c3c; padding-bottom: 12px;">📚 Cadre Mathématique & Fondements Théoriques</h3>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; border-left: 5px solid #3498db; height: 100%;">
            <h4 style="color: #2c3e50; margin-top: 0; margin-bottom: 20px;">📊 Modèle Black-76</h4>
            <p style="color: #555; margin-bottom: 15px; font-weight: 500;">
            Modèle standard pour l'évaluation des options sur taux
            </p>
        """, unsafe_allow_html=True)
        
        st.latex(r"C = A \cdot [F \cdot N(d_1) - K \cdot N(d_2)]")
        st.latex(r"P = A \cdot [K \cdot N(-d_2) - F \cdot N(-d_1)]")
        
        st.markdown("""
**Où :**
- $A$ : Facteur d'annuité  
- $F$ : Taux forward du swap  
- $K$ : Strike de l'option  
- $\\sigma$ : Volatilité implicite  
- $N(x)$ : Fonction de répartition normale  
""")
    
    with col2:
        st.markdown("""
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; border-left: 5px solid #e74c3c; height: 100%;">
            <h4 style="color: #2c3e50; margin-top: 0; margin-bottom: 20px;">⚡ Modèle Hull-White 1F</h4>
            <p style="color: #555; margin-bottom: 15px; font-weight: 500;">
            Modèle structurel à taux court mean-reverting
            </p>
        """, unsafe_allow_html=True)
        
        st.latex(r"dr_t = (\theta(t) - a r_t)dt + \sigma dW_t")
        
        st.markdown("""
**Caractéristiques :**
- Prix zéro-coupon :  
  $P(t,T) = A(t,T)\, e^{-B(t,T)\, r_t}$
- Décomposition de Jamshidian pour les swaptions  
- Calibration sur surface de volatilité  
- Modèle à taux court mean-reverting  
- $a$ : Vitesse de retour à la moyenne  
- $\\sigma$ : Volatilité du taux court  
""")
    
    st.markdown("</div>", unsafe_allow_html=True)

    # 4. AVANTAGES - Pourquoi choisir notre solution
    st.markdown("""
    <div style="background: #ffffff; padding: 30px; border-radius: 16px; border: 1px solid #e0e0e0; margin-bottom: 35px; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
        <h3 style="color: #2c3e50; margin-bottom: 25px; border-bottom: 3px solid #2ecc71; padding-bottom: 12px;">💡 Pourquoi Choisir SwaptionPricer Pro ?</h3>
    """, unsafe_allow_html=True)
    
    features_col1, features_col2 = st.columns(2)
    
    with features_col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #dee2e6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #3498db; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 1.2rem;">
                    🎯
                </div>
                <h5 style="color: #2c3e50; margin: 0;">Précision Industrielle</h5>
            </div>
            <p style="color: #555; margin: 0; font-size: 0.95rem;">
            Algorithmes de calibration robustes avec validation numérique avancée et contrôle d'erreur rigoureux
            </p>
        </div>
        
        <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #dee2e6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #2ecc71; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 1.2rem;">
                    ⚡
                </div>
                <h5 style="color: #2c3e50; margin: 0;">Performance Temps Réel</h5>
            </div>
            <p style="color: #555; margin: 0; font-size: 0.95rem;">
            Calculs optimisés pour le pricing en temps réel avec résultats instantanés et haute fréquence
            </p>
        </div>
        
        <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #dee2e6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #9b59b6; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 1.2rem;">
                    🔒
                </div>
                <h5 style="color: #2c3e50; margin: 0;">Conformité Réglementaire</h5>
            </div>
            <p style="color: #555; margin: 0; font-size: 0.95rem;">
            Implémentation conforme aux standards de marché (ISDA, EMIR) et exigences réglementaires
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with features_col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #dee2e6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #e74c3c; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 1.2rem;">
                    📊
                </div>
                <h5 style="color: #2c3e50; margin: 0;">Visualisations Avancées</h5>
            </div>
            <p style="color: #555; margin: 0; font-size: 0.95rem;">
            Graphiques interactifs et dashboard professionnel pour l'analyse approfondie des résultats
            </p>
        </div>
        
        <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #dee2e6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #f39c12; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 1.2rem;">
                    🛠
                </div>
                <h5 style="color: #2c3e50; margin: 0;">Intégration Facile</h5>
            </div>
            <p style="color: #555; margin: 0; font-size: 0.95rem;">
            Interface standardisée et API pour l'intégration transparente avec vos systèmes existants
            </p>
        </div>
        
        <div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #dee2e6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #1abc9c; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 1.2rem;">
                    📈
                </div>
                <h5 style="color: #2c3e50; margin: 0;">Rapports Automatisés</h5>
            </div>
            <p style="color: #555; margin: 0; font-size: 0.95rem;">
            Génération automatique de rapports détaillés prêts pour la documentation et l'audit
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

    # 5. GUIDE PRATIQUE - Comment utiliser l'application
    st.markdown("""
    <div style="background: #ffffff; padding: 30px; border-radius: 16px; border: 1px solid #e0e0e0; margin-bottom: 35px; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
        <h3 style="color: #2c3e50; margin-bottom: 25px; border-bottom: 3px solid #f39c12; padding-bottom: 12px;">🚀 Guide de Démarrage Rapide</h3>
    """, unsafe_allow_html=True)
    
    steps_col1, steps_col2 = st.columns(2)
    
    with steps_col1:
        st.markdown("""
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #3498db;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #3498db; color: white; width: 35px; height: 35px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">
                    1
                </div>
                <h5 style="color: #2c3e50; margin: 0;">📂 Chargement des Données</h5>
            </div>
            <ul style="color: #555; margin: 0; padding-left: 20px; font-size: 0.95rem;">
                <li>Courbe zéro-coupon (maturités, facteurs d'actualisation)</li>
                <li>Surface de volatilité Black (expiry, tenor, volatilités)</li>
                <li>Spécifications des swaptions (optionnel)</li>
            </ul>
        </div>
        
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #2ecc71;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #2ecc71; color: white; width: 35px; height: 35px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">
                    2
                </div>
                <h5 style="color: #2c3e50; margin: 0;">🔧 Configuration</h5>
            </div>
            <ul style="color: #555; margin: 0; padding-left: 20px; font-size: 0.95rem;">
                <li>Conventions de marché (day count, fréquences)</li>
                <li>Paramètres de calibration et tolérances</li>
                <li>Options de visualisation et reporting</li>
            </ul>
        </div>
        
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #e74c3c;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #e74c3c; color: white; width: 35px; height: 35px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">
                    3
                </div>
                <h5 style="color: #2c3e50; margin: 0;">🎯 Calibration HW</h5>
            </div>
            <ul style="color: #555; margin: 0; padding-left: 20px; font-size: 0.95rem;">
                <li>Ajustement automatique des paramètres a et σ</li>
                <li>Validation de la qualité d'ajustement</li>
                <li>Analyse des résidus et métriques</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with steps_col2:
        st.markdown("""
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #9b59b6;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #9b59b6; color: white; width: 35px; height: 35px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">
                    4
                </div>
                <h5 style="color: #2c3e50; margin: 0;">💸 Pricing Swaptions</h5>
            </div>
            <ul style="color: #555; margin: 0; padding-left: 20px; font-size: 0.95rem;">
                <li>Comparaison Black-76 vs Hull-White</li>
                <li>Analyse de sensibilité et grecques</li>
                <li>Scénarios de stress testing</li>
            </ul>
        </div>
        
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #f39c12;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #f39c12; color: white; width: 35px; height: 35px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">
                    5
                </div>
                <h5 style="color: #2c3e50; margin: 0;">📈 Analyse Résultats</h5>
            </div>
            <ul style="color: #555; margin: 0; padding-left: 20px; font-size: 0.95rem;">
                <li>Visualisations interactives et dashboard</li>
                <li>Métriques de performance et qualité</li>
                <li>Tests de robustesse et validation</li>
            </ul>
        </div>
        
        <div style="background: #f8f9fa; padding: 25px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #1abc9c;">
            <div style="display: flex; align-items: center; margin-bottom: 15px;">
                <div style="background: #1abc9c; color: white; width: 35px; height: 35px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-weight: bold;">
                    6
                </div>
                <h5 style="color: #2c3e50; margin: 0;">📄 Génération Rapports</h5>
            </div>
            <ul style="color: #555; margin: 0; padding-left: 20px; font-size: 0.95rem;">
                <li>Export des résultats détaillés (PDF, Excel)</li>
                <li>Documentation complète de l'analyse</li>
                <li>Format prêt à partager et archiver</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

    # 6. ÉTAT DU SYSTÈME - En dernier pour l'état actuel
    st.markdown("""
    <div style="background: #ffffff; padding: 30px; border-radius: 16px; border: 1px solid #e0e0e0; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
        <h3 style="color: #2c3e50; margin-bottom: 25px; border-bottom: 3px solid #34495e; padding-bottom: 12px;">📊 État Actuel du Système</h3>
    """, unsafe_allow_html=True)
    
    status_cols = st.columns(4)
    
    with status_cols[0]:
        curve_status = "✅ Chargée" if st.session_state.zero_curve_df is not None else "❌ Manquante"
        status_color = "#27ae60" if st.session_state.zero_curve_df is not None else "#e74c3c"
        status_bg = "#d5f4e6" if st.session_state.zero_curve_df is not None else "#fadbd8"
        st.markdown(f"""
        <div style="text-align: center; padding: 25px; background: {status_bg}; border-radius: 12px; border: 2px solid {status_color};">
            <div style="font-size: 2.8rem; margin-bottom: 15px;">📈</div>
            <div style="font-size: 1.1rem; color: #2c3e50; margin-bottom: 10px; font-weight: 600;">Courbe Zéro-Coupon</div>
            <div style="font-size: 1.2rem; font-weight: bold; color: {status_color};">{curve_status}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with status_cols[1]:
        vol_status = "✅ Chargée" if st.session_state.vol_grid_df is not None else "❌ Manquante"
        status_color = "#27ae60" if st.session_state.vol_grid_df is not None else "#e74c3c"
        status_bg = "#d5f4e6" if st.session_state.vol_grid_df is not None else "#fadbd8"
        st.markdown(f"""
        <div style="text-align: center; padding: 25px; background: {status_bg}; border-radius: 12px; border: 2px solid {status_color};">
            <div style="font-size: 2.8rem; margin-bottom: 15px;">📊</div>
            <div style="font-size: 1.1rem; color: #2c3e50; margin-bottom: 10px; font-weight: 600;">Surface de Volatilité</div>
            <div style="font-size: 1.2rem; font-weight: bold; color: {status_color};">{vol_status}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with status_cols[2]:
        cal_status = "✅ Calibré" if st.session_state.get('calibration_results') else "⏳ En attente"
        status_color = "#27ae60" if st.session_state.get('calibration_results') else "#f39c12"
        status_bg = "#d5f4e6" if st.session_state.get('calibration_results') else "#fef9e7"
        st.markdown(f"""
        <div style="text-align: center; padding: 25px; background: {status_bg}; border-radius: 12px; border: 2px solid {status_color};">
            <div style="font-size: 2.8rem; margin-bottom: 15px;">🔧</div>
            <div style="font-size: 1.1rem; color: #2c3e50; margin-bottom: 10px; font-weight: 600;">Modèle HW</div>
            <div style="font-size: 1.2rem; font-weight: bold; color: {status_color};">{cal_status}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with status_cols[3]:
        data_points = len(st.session_state.vol_grid_df) if st.session_state.vol_grid_df is not None else 0
        st.markdown(f"""
        <div style="text-align: center; padding: 25px; background: #e8f4fc; border-radius: 12px; border: 2px solid #3498db;">
            <div style="font-size: 2.8rem; margin-bottom: 15px;">📋</div>
            <div style="font-size: 1.1rem; color: #2c3e50; margin-bottom: 10px; font-weight: 600;">Points Marché</div>
            <div style="font-size: 1.4rem; font-weight: bold; color: #3498db;">{data_points}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)