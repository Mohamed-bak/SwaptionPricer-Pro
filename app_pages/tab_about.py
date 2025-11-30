import streamlit as st



# Onglet 8: À propos
def tab_about():
    st.markdown("<h2 style='text-align: center; color: #1f77b4; margin-bottom: 20px;'>👤 Portfolio — Mohamed BAK</h2>", unsafe_allow_html=True)
    st.markdown("---")

    # --- En-tête avec photo et infos personnelles ---
    col1, col2 = st.columns([1, 3])
    with col1:
        st.image("assets/image_Mohamed_BAK.png", width=180, caption="Mohamed BAK", use_container_width=True)
    
    with col2:
        # Logo de la distribution
        try:
            st.image("assets/logo.png", width=150, caption="FinBAK applications")
        except:
            st.markdown("### **MertonRisk Analytics**")
        
        st.markdown("""
        ### **Mohamed BAK**
        📍 **Agadir, Maroc**  
        📞 **+212 660 049 310**  
        ✉️ **[ahmedamb2001@gmail.com](mailto:ahmedamb2001@gmail.com)**
        """)

        # Badges LinkedIn et GitHub
        st.markdown("""
<div style='margin-top: 15px; display: flex; gap: 10px;'>
    <a href='https://www.linkedin.com/in/mohamed-bak-006893245/' target='_blank'>
        <img src='https://img.shields.io/badge/LinkedIn-Profile-blue?logo=linkedin&style=for-the-badge' alt='LinkedIn' style='height: 28px;'>
    </a>
    <a href='https://github.com/Mohamed-bak' target='_blank'>
        <img src='https://img.shields.io/badge/GitHub-Profile-black?logo=github&style=for-the-badge' alt='GitHub' style='height: 28px;'>
    </a>
    <a href='https://share.streamlit.io/user/mohamed-bak' target='_blank'>
        <img src='https://img.shields.io/badge/Streamlit-Apps-FF4B4B?logo=streamlit&style=for-the-badge'alt='Streamlit' style='height: 28px;'>
    </a>                    
</div>
""", unsafe_allow_html=True)


    st.markdown("---")

    st.markdown("### 🌟 À propos de moi")

    st.markdown("""
Je suis **élève-ingénieur à l’ENSA d’Agadir**, spécialité *Finance et Ingénierie Décisionnelle*, 
avec un fort intérêt pour la **finance quantitative**, la **modélisation mathématique** 
et l’**analyse de données financières**.

Créateur de **FinBAK Applications**, une suite complète d’outils quantitatifs et mathématiques, 
je conçois des solutions professionnelles alliant **rigueur analytique** et 
**innovation technologique** au service de la **finance** et des **mathématiques appliquées**.
""")

    st.markdown("---")

    # --- Formation & centres d'intérêt ---
    st.markdown("### 🎓 Formation et Centres d'Intérêt")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 📚 Formation Actuelle
        **Élève-ingénieur** à l'**ENSA d'Agadir**  
        *2023 – En cours*  
        Spécialité : **Finance et Ingénierie Décisionnelle**
        
        #### 🎯 Domaines de Passion
        - **Finance quantitative**  
        - **Modélisation mathématique**  
        - **Analyse de données financières**
        """)
    
    with col2:
        st.markdown("""
        #### 🚀 Distribution d'Applications
        **MertonRisk Analytics** - Suite d'applications quantitatives
        - Applications Finance Quantitative
        - Applications Mathématiques Avancées  
        - Outils d'analyse et de modélisation
        - Solutions sur mesure pour professionnels
        """)

    st.markdown("---")

    # --- Timeline académique stylisée ---
    st.markdown("### 📅 Parcours Académique")
    
    timeline_data = [
        {
            "période": "2023 – En cours",
            "formation": "Cycle Ingénieur",
            "établissement": "ENSA Agadir",
            "spécialité": "Finance et Ingénierie Décisionnelle",
            "icône": "🎓"
        },
        {
            "période": "2022 – 2023", 
            "formation": "Licence en Éducation – Mathématiques",
            "établissement": "ESEF Béni Mellal",
            "spécialité": "Mathématiques et Pédagogie",
            "icône": "📚"
        },
        {
            "période": "2020 – 2021",
            "formation": "Bac Libre – Sciences Physiques", 
            "établissement": "AREF Souss-Massa",
            "spécialité": "Sciences Physiques et Chimie",
            "icône": "🔬"
        },
        {
            "période": "2019 – 2020",
            "formation": "Bac Pro – Sciences Mathématiques B",
            "établissement": "Lycée Technique",
            "spécialité": "Mathématiques et Sciences",
            "icône": "🧮"
        }
    ]

    for i, item in enumerate(timeline_data):
        with st.container():
            col1, col2, col3 = st.columns([1, 8, 2])
            with col1:
                st.markdown(f"<h3 style='text-align: center; color: #ff6b6b;'>{item['icône']}</h3>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                **{item['formation']}**  
                *{item['établissement']}*  
                {item['spécialité']}
                """)
            with col3:
                st.markdown(f"<div style='text-align: right; color: #666;'>{item['période']}</div>", unsafe_allow_html=True)
            
            if i < len(timeline_data) - 1:
                st.markdown("<div style='border-left: 2px solid #e0e0e0; height: 20px; margin-left: 45px;'></div>", unsafe_allow_html=True)

    st.markdown("---")

    # --- Compétences techniques ---
    st.markdown("### 🛠️ Compétences Techniques")
    
    tech_col1, tech_col2, tech_col3 = st.columns(3)
    
    with tech_col1:
        st.markdown("""
        #### 💹 Finance Quantitative
        - Modèle de Merton
        - Value-at-Risk (VaR)
        - Stress testing
        - Pricing d'options
        - Scoring de crédit
        """)
    
    with tech_col2:
        st.markdown("""
        #### 🐍 Data Science
        - Python (Avancé)
        - Pandas, NumPy
        - Scikit-learn
        - Streamlit
        - Analyse statistique
        """)
    
    with tech_col3:
        st.markdown("""
        #### 📊 Assurance & Gestion
        - Tarification assurance non-vie
        - Provisionnement
        - Gestion de portefeuille
        - Optimisation financière
        """)

    # --- Compétences mathématiques ---
    st.markdown("#### 🧮 Compétences Mathématiques Avancées")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Calcul Matriciel & Algèbre Linéaire**
        - Décomposition matricielle
        - Calcul de déterminants
        - Systèmes d'équations
        - Valeurs propres
        """)
    
    with col2:
        st.markdown("""
        **Analyse Numérique**
        - Résolution d'équations linéaires
        - Équations non-linéaires
        - Méthodes itératives
        - Optimisation numérique
        """)

    st.markdown("---")

    # --- PROJETS & RÉALISATIONS AMÉLIORÉE ---
    st.markdown("### 🚀 Distribution d'Applications - FinBAK applications")
    
    # Header de la distribution
    col1, col2 = st.columns([1, 4])
    with col1:
        try:
            st.image("assets/logo.png", width=100, use_container_width=True)
        except:
            st.markdown("#### 🎯")
    with col2:
        st.markdown("""
        **Suite complète d'applications quantitatives et mathématiques**  
        *Développement professionnel d'outils spécialisés pour la finance et les mathématiques appliquées*
        """)
    
    st.markdown("---")

    # --- APPLICATIONS FINANCE QUANTITATIVE ---
    st.markdown("#### 💰 Applications Finance Quantitative")
    
    finance_col1, finance_col2 = st.columns(2)
    
    with finance_col1:
        with st.expander("🏆 **SwaptionPricer Pro - Modélisation des Taux d'Intérêt**", expanded=False):
         st.markdown("""
    **🌟 Application Phare de la Suite**
    
    **Description :** **SwaptionPricer Pro** est une application dédiée au **pricing** et à la **calibration** des swaptions européennes sous le modèle **Hull-White 1-facteur**.  
    Elle combine **robustesse numérique**, **visualisations interactives** et **exports** prêts à partager.
    
    **🚀 Fonctionnalités Avancées :**
    - Calibration robuste du modèle Hull-White sur courbe des taux
    - Pricing précis des swaptions européennes
    - Visualisations interactives des courbes et surfaces
    - Analyse de sensibilité et calcul des grecques
    - Génération automatique de rapports détaillés
    
    **🛠 Stack Technique :** Python, Streamlit, NumPy, SciPy, QuantLib, Plotly
    
    **🎯 Applications :** Salles de marchés, gestionnaires de portefeuille, institutions financières
    """)

        # MertonRisk - Application Principale
        with st.expander("🎲 **MertonRisk - Modélisation du Risque de Crédit**", expanded=False):
            st.markdown("""
            
            **Description :** Application complète de modélisation du risque de crédit basée sur le modèle de Merton
            
            **🚀 Fonctionnalités Avancées :**
            - Estimation robuste V & σₐ via Newton-Raphson
            - Calcul Distance to Default et probabilité de défaut
            - Visualisations interactives des indicateurs de risque
            - Génération automatique de rapports PDF/Markdown
            - Fallback pseudo-inverse pour convergence garantie
            
            **🛠 Stack Technique :** Python, Streamlit, NumPy, SciPy, Matplotlib, ReportLab
            
            **🎯 Applications :** Banques, Sociétés de gestion, Institutions financières
            """)            
        
        # Pricing d'Options
        with st.expander("📈 **OptionPricer Pro - Pricing d'Options Financières**"):
            st.markdown("""
            **Modèles de Pricing Avancés :**
            - ⚫ **Black-Scholes-Merton** : Options européennes
            - 🟢 **Arbres Binomiaux** : Flexibilité
            - 🔵 **Arbres Trinomiaux** : Meilleure précision
            - 🎲 **Simulation de Monte Carlo** : Scénarios stochastiques
            - 📊 **Grecques** : Delta, Gamma, Vega, Theta, Rho
            
            **Fonctionnalités :**
            - Volatilité implicite
            - Courbes de payoff interactives
            - Sensibilité aux paramètres
            - Backtesting stratégies
            """)
    
    with finance_col2:
        # Scoring de Crédit
        with st.expander("🎯 **CreditScorer - Modèles de Scoring**"):
            st.markdown("""
            **Approches Statistiques Avancées :**
            - 📉 **Régression Logistique** : Score probability default
            - 🎯 **Analyse Discriminante** : Classification risque
            - 🤖 **Machine Learning** : Random Forest, XGBoost
            - 📊 **Validation Modèle** : ROC, AUC, KS test
            
            **Applications :**
            - Scoring entreprise/particulier
            - Détection early warning
            - Calibration PD/LGD/EAD
            - Conformité Bâle III/IV
            """)
        
        # Gestion de Portefeuille
        with st.expander("📊 **PortfolioOptimizer - Gestion Quantitative**"):
            st.markdown("""
            **Optimisation Moderne :**
            - 🎯 **Markowitz** : Frontière efficiente
            - 🔧 **Black-Litterman** : Vues subjectives
            - ⚡ **Risk Parity** : Allocation risque
            - 🛡️ **CVaR Optimization** : Risk management
            
            **Fonctionnalités :**
            - Simulation Monte Carlo
            - Backtesting stratégies
            - Analyse performance risk-adjusted
            - Rapports réglementaires
            """)
        
        # Assurance Non-Vie
        with st.expander("🏥 **ActuarialSuite - Tarification & Provisionnement**"):
            st.markdown("""
            **Méthodes Actuarielles :**
            - 📊 **Chain Ladder** : Provisionnement IBNR
            - 🎯 **Bornhuetter-Ferguson** : Approche bayésienne
            - 📈 **GLM** : Tarification segmentation
            - 🔍 **Stress Testing** : Scenarios défavorables
            
            **Applications :**
            - Tarification assurance auto/habitation
            - Provisionnement sinistres
            - Calcul prime pure/commmerciale
            - Solvabilité II
            """)

    st.markdown("---")

    # --- APPLICATIONS MATHÉMATIQUES AVANCÉES ---
    st.markdown("#### 🧮 Applications Mathématiques Avancées")
    
    math_col1, math_col2 = st.columns(2)
    
    with math_col1:
        # Solveur d'Équations
        with st.expander("🔢 **EquationSolver - Résolution Numérique**", expanded=False):
            st.markdown("""
            **Systèmes Linéaires :**
            - ⚡ **Gauss & Gauss-Jordan** : Elimination
            - 🏗️ **Décomposition LU** : Factorisation
            - 🔺 **Cholesky** : Matrices définies positives
            - 📏 **Conditionnement** : Analyse stabilité
            
            **Équations Non-Linéaires :**
            - 🎯 **Newton-Raphson** : Convergence quadratique
            - 🔄 **Point Fixe** : Méthodes itératives
            - 📐 **Sécante & Regula Falsi** : Sans dérivée
            - 🎲 **Méthodes Hybrides** : Robustesse
            
            **Applications :**
            - Ingénierie financière
            - Simulation scientifique
            - Optimisation contrainte
            """)
        
        # Algèbre Linéaire
        with st.expander("📐 **LinearAlgebra Pro - Calcul Matriciel**"):
            st.markdown("""
            **Décompositions Avancées :**
            - 🎯 **SVD** : Valeurs singulières
            - 🔷 **Valeurs Propres** : Diagonalisation
            - 📊 **Déterminants** : Calcul complexe
            - 🏗️ **Rang & Noyau** : Analyse structurelle
            
            **Applications :**
            - PCA & Analyse factorielle
            - Moindres carrés
            - Compression données
            - Réduction dimension
            """)
    
    with math_col2:
        # Optimisation
        with st.expander("📈 **OptimizationLab - Optimisation Numérique**"):
            st.markdown("""
            **Algorithmes d'Optimisation :**
            - 🎯 **Gradient Descent** : Descente gradient
            - 🔍 **Newton Method** : Hessienne
            - 🐝 **Evolutionary Algorithms** : Méta-heuristiques
            - 🎲 **Simulated Annealing** : Recuit simulé
            
            **Problèmes Spécialisés :**
            - Programmation linéaire
            - Optimisation quadratique
            - Problèmes contraints
            - Multi-objectif
            """)
        
        # Calcul Scientifique
        with st.expander("🔬 **ScientificCompute - Calcul Haute Performance**"):
            st.markdown("""
            **Méthodes Numériques :**
            - 📊 **Intégration Numérique** : Simpson, Romberg
            - 📈 **Dérivation Numérique** : Différences finies
            - 🎯 **EDO/EDP** : Runge-Kutta, éléments finis
            - 🎲 **Monte Carlo** : Intégration stochastique
            
            **Applications :**
            - Physique computationnelle
            - Finance quantitative
            - Ingénierie numérique
            - Recherche scientifique
            """)

    st.markdown("---")

    # --- AUTRES PROJETS & OUTILS ---
    st.markdown("#### 🛠️ Outils & Projets Académiques")
    
    with st.expander("📚 **Projets de Recherche & Développement**"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **🎓 Projets Académiques :**
            - **Séries Temporelles** : ARIMA, GARCH, modèles volatilité
            - **Machine Learning** : Réseaux neurones, SVM, clustering
            - **Statistiques Bayesiennes** : MCMC, modèles hiérarchiques
            - **Processus Stochastiques** : Mouvement brownien, sauts
            """)
        
        with col2:
            st.markdown("""
            **🔧 Outils Développés :**
            - **DataViz Pro** : Visualisation données financières
            - **RiskDashboard** : Tableau de bord risque
            - **ReportGenerator** : Génération rapports automatiques
            - **APIFinance** : Interface données marché
            """)
    
    # --- FEATURES DE LA DISTRIBUTION ---
    st.markdown("---")
    st.markdown("#### 🌟 Features de la Distribution MertonRisk Analytics")
    
    features_col1, features_col2, features_col3 = st.columns(3)
    
    with features_col1:
        st.markdown("""
        **🎯 Professionnalisme**
        - Code production-ready
        - Documentation complète
        - Tests unitaires
        - Gestion erreurs robuste
        """)
    
    with features_col2:
        st.markdown("""
        **� Performance**
        - Algorithmes optimisés
        - Calcul parallèle
        - Grosse volumétrie
        - Temps réel
        """)
    
    with features_col3:
        st.markdown("""
        **💡 Innovation**
        - Méthodes avancées
        - Fallback intelligents
        - UI/UX soignée
        - Rapports professionnels
        """)

    # --- Centres d'intérêt professionnels ---
    st.markdown("---")
    st.markdown("### ❤️ Centres d'Intérêt Professionnels")
    
    interest_col1, interest_col2 = st.columns(2)
    
    with interest_col1:
        st.markdown("""
        #### 🎯 Finance Quantitative
        - Modélisation des produits dérivés
        - Gestion quantitative du risque
        - Algorithmes de trading
        - Analyse factorielle
        """)
    
    with interest_col2:
        st.markdown("""
        #### 🧩 Mathématiques Appliquées  
        - Analyse numérique et optimisation
        - Processus stochastiques
        - Statistiques bayésiennes
        - Machine Learning mathématique
        """)

    # --- Contact & Disponibilité ---
    st.markdown("---")
    st.markdown("### 📞 Contact & Collaboration")
    
    contact_col1, contact_col2, contact_col3, contact_col4 = st.columns(4)
    
    with contact_col1:
        st.markdown("""
        **📧 Email**  
        [ahmedamb2001@gmail.com](mailto:ahmedamb2001@gmail.com)
        """)
    
    with contact_col2:
        st.markdown("""
        **💼 LinkedIn**  
        [Mohamed BAK](https://www.linkedin.com/in/mohamed-bak-006893245/)
        """)
    
    with contact_col3:
        st.markdown("""
        **🐙 GitHub**  
        [Mohamed-bak](https://github.com/Mohamed-bak)
        """)

    with contact_col4:
        st.markdown("""
        **🌐 Streamlit**  
        [FinBAK applications](https://share.streamlit.io/user/mohamed-bak)
        """)    
    
    st.markdown("""
    <div style='background-color: #f0f2f6; padding: 20px; border-radius: 10px; margin-top: 20px;'>
        <h4 style='color: #1f77b4; margin-bottom: 10px;'>💡 Disponible pour</h4>
        <p><strong>Stages en finance quantitative • Développement applications financières • Projets recherche • Collaboration mathématiques appliquées • Consulting quantitatif</strong></p>
        <p><em>Distribution professionnelle d'applications quantitatives sur mesure pour institutions financières, fonds d'investissement, et sociétés de gestion.</em></p>
    </div>
    """, unsafe_allow_html=True)

    