
"""
Styles CSS personnalisés pour SwaptionPricer
Centralisé dans un fichier Python pour une meilleure maintenabilité
"""

def get_custom_css():
    """Retourne le CSS personnalisé sous forme de string"""
    return """
    <style>
    /* ===== STYLES GÉNÉRAUX ===== */
    .main {
        background-color: #f8f9fa;
    }
    
    /* ===== EN-TÊTE & TITRES ===== */
    .main-header {
        color: #1f77b4;
        border-bottom: 3px solid #1f77b4;
        padding-bottom: 15px;
        margin-bottom: 25px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }
    
    h1, h2, h3 {
        color: #1f77b4 !important;
        font-weight: 600 !important;
    }
    
    /* ===== SIDEBAR ===== */
    .css-1d391kg {
        background: linear-gradient(180deg, #2c3e50 0%, #3498db 100%);
        color: white;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #2c3e50 0%, #3498db 100%);
    }
    
    .sidebar .sidebar-content .block-container {
        color: white;
    }
    
    /* ===== BOUTONS ===== */
    .stButton > button {
        border-radius: 12px;
        border: none;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px 0 rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px 0 rgba(102, 126, 234, 0.5);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Boutons primaires (calibration, pricing) */
    div[data-testid="stButton"] > button[kind="primary"] {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        box-shadow: 0 4px 15px 0 rgba(255, 107, 107, 0.3);
    }
    
    div[data-testid="stButton"] > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #ee5a24 0%, #ff6b6b 100%);
        box-shadow: 0 8px 25px 0 rgba(255, 107, 107, 0.5);
    }
    
    /* ===== CARTES DE MÉTRIQUES ===== */
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border: 1px solid #e9ecef;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }
    
    [data-testid="metric-container"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
    }
    
    /* ===== EXPANDERS ===== */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white !important;
        border-radius: 8px;
        font-weight: 600;
        font-size: 16px;
        padding: 12px 16px;
        margin-bottom: 8px;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, #0984e3 0%, #74b9ff 100%);
    }
    
    /* ===== ONGLETS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #f8f9fa;
        padding: 8px;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        white-space: pre-wrap;
        border-radius: 8px;
        gap: 8px;
        padding: 12px 20px;
        background: white;
        border: 1px solid #e9ecef;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: #e3f2fd;
        border-color: #2196f3;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #2196f3 0%, #1976d2 100%) !important;
        color: white !important;
        border-color: #1976d2 !important;
        box-shadow: 0 4px 15px rgba(33, 150, 243, 0.3);
    }
    
    /* ===== WIDGETS DE SAISIE ===== */
    .stNumberInput, .stTextInput, .stSelectbox, .stSlider {
        border-radius: 8px;
    }
    
    .stNumberInput > div > div, 
    .stTextInput > div > div, 
    .stSelectbox > div > div {
        border-radius: 8px;
        border: 1px solid #ced4da;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div:focus-within, 
    .stTextInput > div > div:focus-within, 
    .stSelectbox > div > div:focus-within {
        border-color: #2196f3;
        box-shadow: 0 0 0 2px rgba(33, 150, 243, 0.2);
    }
    
    /* ===== ALERTES & MESSAGES ===== */
    .stAlert {
        border-radius: 12px;
        border: none;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    
    /* Succès */
    [data-testid="stNotification"] [data-testid="stMarkdownContainer"]:has(+ div [data-testid="stVerticalBlock"]:contains("✅")) {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
        color: white;
    }
    
    /* Erreurs */
    [data-testid="stNotification"] [data-testid="stMarkdownContainer"]:has(+ div [data-testid="stVerticalBlock"]:contains("❌")) {
        background: linear-gradient(135deg, #ff7675 0%, #d63031 100%);
        color: white;
    }
    
    /* Avertissements */
    [data-testid="stNotification"] [data-testid="stMarkdownContainer"]:has(+ div [data-testid="stVerticalBlock"]:contains("⚠️")) {
        background: linear-gradient(135deg, #fdcb6e 0%, #e17055 100%);
        color: white;
    }
    
    /* Info */
    [data-testid="stNotification"] [data-testid="stMarkdownContainer"]:has(+ div [data-testid="stVerticalBlock"]:contains("ℹ️")) {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white;
    }
    
    /* ===== GRAPHIQUES PLOTLY ===== */
    .js-plotly-plot {
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        background: white;
    }
    
    /* ===== TABLEAUX ===== */
    .dataframe {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    
    .dataframe thead th {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
    }
    
    /* ===== PROGRESS BAR ===== */
    .stProgress > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* ===== SIDEBAR NAVIGATION ===== */
    .sidebar .nav-link {
        color: white !important;
        padding: 10px 15px;
        border-radius: 8px;
        margin: 5px 0;
        transition: all 0.3s ease;
    }
    
    .sidebar .nav-link:hover {
        background: rgba(255,255,255,0.1);
    }
    
    /* ===== RESPONSIVE DESIGN ===== */
    @media (max-width: 768px) {
        .main-header {
            font-size: 1.5rem;
        }
        
        .stButton > button {
            padding: 10px 20px;
            font-size: 14px;
        }
        
        .stTabs [data-baseweb="tab"] {
            height: 50px;
            padding: 8px 16px;
            font-size: 14px;
        }
    }
    
    /* ===== ANIMATIONS ===== */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .element-to-animate {
        animation: fadeIn 0.5s ease-in-out;
    }
    
    /* ===== SCROLLBAR PERSONNALISÉE ===== */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* ===== EFFETS SPÉCIAUX SWAPTIONPRICER ===== */
    .swaption-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 16px;
        padding: 20px;
        margin: 10px 0;
        border: 1px solid #e9ecef;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
    }
    
    .swaption-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }
    
    .calibration-badge {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    .pricing-highlight {
        background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
        border-left: 4px solid #e17055;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    
    /* ===== ICÔNES EMOJI STYLISÉES ===== */
    .emoji-badge {
        font-size: 1.2em;
        margin-right: 8px;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.1));
    }
    
    </style>
    """

def apply_custom_styles():
    """Applique les styles CSS personnalisés à l'application"""
    import streamlit as st
    st.markdown(get_custom_css(), unsafe_allow_html=True)

def get_success_style():
    """Retourne le style pour les messages de succès"""
    return """
    <style>
    .success-message {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
        color: white;
        padding: 15px;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(0, 184, 148, 0.3);
        margin: 10px 0;
    }
    </style>
    """

def get_warning_style():
    """Retourne le style pour les avertissements"""
    return """
    <style>
    .warning-message {
        background: linear-gradient(135deg, #fdcb6e 0%, #e17055 100%);
        color: white;
        padding: 15px;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(253, 203, 110, 0.3);
        margin: 10px 0;
    }
    </style>
    """

def get_info_style():
    """Retourne le style pour les informations"""
    return """
    <style>
    .info-message {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white;
        padding: 15px;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(116, 185, 255, 0.3);
        margin: 10px 0;
    }
    </style>
    """

def get_error_style():
    """Retourne le style pour les erreurs"""
    return """
    <style>
    .error-message {
        background: linear-gradient(135deg, #ff7675 0%, #d63031 100%);
        color: white;
        padding: 15px;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(255, 118, 117, 0.3);
        margin: 10px 0;
    }
    </style>
    """

import streamlit as st

def en_tete_main():
    """En-tête principal professionnel pour SwaptionPricer"""
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        .professional-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3.5rem 2rem;
            margin: -1rem -1rem 3rem -1rem;
            border-radius: 0 0 20px 20px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
            position: relative;
            overflow: hidden;
        }

        .professional-header::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" fill="%23ffffff" opacity="0.1"><polygon points="0,0 1000,50 1000,100 0,100"/></svg>');
            background-size: cover;
        }

        .header-content {
            position: relative;
            z-index: 2;
            text-align: center;
            max-width: 900px;
            margin: 0 auto;
        }

        .professional-title {
            font-family: 'Inter', sans-serif;
            font-size: 3.2rem;
            font-weight: 700;
            color: white;
            margin: 0 0 0.5rem 0;
            letter-spacing: -0.02em;
            text-shadow: 0 2px 12px rgba(0, 0, 0, 0.4);
        }

        .title-white {
            color: #FFFFFF;
            font-weight: 700;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
        }

        .title-gold {
            background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-weight: 800;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
            animation: goldShine 3s ease-in-out infinite alternate;
        }

        @keyframes goldShine {
            0% {
                background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
            100% {
                background: linear-gradient(90deg, #FFA500, #FFD700, #FFA500);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
        }

        .professional-subtitle {
            font-family: 'Inter', sans-serif;
            font-size: 1.25rem;
            color: rgba(255, 255, 255, 0.95);
            font-weight: 400;
            margin: 0.5rem 0 1.5rem 0;
            letter-spacing: -0.01em;
            line-height: 1.5;
            text-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
        }

        .feature-badges {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin-top: 1.5rem;
            flex-wrap: wrap;
        }

        .badge {
            background: rgba(255, 255, 255, 0.2);
            backdrop-filter: blur(10px);
            padding: 0.6rem 1.3rem;
            border-radius: 50px;
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            font-weight: 600;
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
            text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
        }

        .badge:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .professional-header {
            animation: fadeInUp 0.8s ease-out;
        }

        .professional-title {
            animation: fadeInUp 0.8s ease-out 0.2s both;
        }

        .professional-subtitle {
            animation: fadeInUp 0.8s ease-out 0.4s both;
        }

        .feature-badges {
            animation: fadeInUp 0.8s ease-out 0.6s both;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .professional-header {
                padding: 2.5rem 1.5rem;
                margin: -1rem -1rem 2rem -1rem;
            }
            
            .professional-title {
                font-size: 2.5rem;
            }
            
            .professional-subtitle {
                font-size: 1.1rem;
            }
            
            .feature-badges {
                gap: 0.7rem;
            }
            
            .badge {
                padding: 0.5rem 1rem;
                font-size: 0.8rem;
            }
        }
        </style>

        <div class="professional-header">
            <div class="header-content">
                <h1 class="professional-title">
                    <span class="title-white">Swaption<span class="title-gold">Pricer</span>
                    <span class="title-white"> Pro</span>
                </h1>
                <p class="professional-subtitle">
                    Plateforme avancée de pricing et calibration des swaptions européennes<br>
                    Modèles Black-76 & Hull-White 1F avec calibration automatique
                </p>
                <div class="feature-badges">
                    <span class="badge">🎯 Calibration HW Automatique</span>
                    <span class="badge">📊 Surface de Volatilité</span>
                    <span class="badge">⚡ Pricing Temps Réel</span>
                    <span class="badge">📈 Analytics Avancés</span>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)


def en_tete_titre():
    """En-tête principal professionnel pour SwaptionPricer"""
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        .professional-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3.5rem 2rem;
            margin: -1rem -1rem 3rem -1rem;
            border-radius: 0 0 20px 20px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
            position: relative;
            overflow: hidden;
        }

        .professional-header::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" fill="%23ffffff" opacity="0.1"><polygon points="0,0 1000,50 1000,100 0,100"/></svg>');
            background-size: cover;
        }

        .header-content {
            position: relative;
            z-index: 2;
            text-align: center;
            max-width: 900px;
            margin: 0 auto;
        }

        .professional-title {
            font-family: 'Inter', sans-serif;
            font-size: 3.2rem;
            font-weight: 700;
            color: white;
            margin: 0 0 0.5rem 0;
            letter-spacing: -0.02em;
            text-shadow: 0 2px 12px rgba(0, 0, 0, 0.4);
        }

        .title-white {
            color: #FFFFFF;
            font-weight: 700;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
        }

        .title-gold {
            background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-weight: 800;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
            animation: goldShine 3s ease-in-out infinite alternate;
        }

        @keyframes goldShine {
            0% {
                background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
            100% {
                background: linear-gradient(90deg, #FFA500, #FFD700, #FFA500);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
        }

        .professional-subtitle {
            font-family: 'Inter', sans-serif;
            font-size: 1.25rem;
            color: rgba(255, 255, 255, 0.95);
            font-weight: 400;
            margin: 0.5rem 0 1.5rem 0;
            letter-spacing: -0.01em;
            line-height: 1.5;
            text-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
        }

        .feature-badges {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin-top: 1.5rem;
            flex-wrap: wrap;
        }

        .badge {
            background: rgba(255, 255, 255, 0.2);
            backdrop-filter: blur(10px);
            padding: 0.6rem 1.3rem;
            border-radius: 50px;
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            font-weight: 600;
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
            text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
        }

        .badge:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .professional-header {
            animation: fadeInUp 0.8s ease-out;
        }

        .professional-title {
            animation: fadeInUp 0.8s ease-out 0.2s both;
        }

        .professional-subtitle {
            animation: fadeInUp 0.8s ease-out 0.4s both;
        }

        .feature-badges {
            animation: fadeInUp 0.8s ease-out 0.6s both;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .professional-header {
                padding: 2.5rem 1.5rem;
                margin: -1rem -1rem 2rem -1rem;
            }
            
            .professional-title {
                font-size: 2.5rem;
            }
            
            .professional-subtitle {
                font-size: 1.1rem;
            }
            
            .feature-badges {
                gap: 0.7rem;
            }
            
            .badge {
                padding: 0.5rem 1rem;
                font-size: 0.8rem;
            }
        }
        </style>

        <div class="professional-header">
            <div class="header-content">
                <h1 class="professional-title">
                    <span class="title-white">Swaption<span class="title-gold">Pricer</span>
                    <span class="title-white"> Pro</span>
                </h1>
            </div>
        </div>
    """, unsafe_allow_html=True)


    #Plateforme Professionnelle de Pricing de Swaptions



def en_tete_titre_accuil():
    """En-tête principal professionnel pour SwaptionPricer"""
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        .professional-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3.5rem 2rem;
            margin: -1rem -1rem 3rem -1rem;
            border-radius: 0 0 20px 20px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
            position: relative;
            overflow: hidden;
        }

        .professional-header::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" fill="%23ffffff" opacity="0.1"><polygon points="0,0 1000,50 1000,100 0,100"/></svg>');
            background-size: cover;
        }

        .header-content {
            position: relative;
            z-index: 2;
            text-align: center;
            max-width: 900px;
            margin: 0 auto;
        }

        .professional-title {
            font-family: 'Inter', sans-serif;
            font-size: 3.2rem;
            font-weight: 700;
            color: white;
            margin: 0 0 0.5rem 0;
            letter-spacing: -0.02em;
            text-shadow: 0 2px 12px rgba(0, 0, 0, 0.4);
        }

        .title-white {
            color: #FFFFFF;
            font-weight: 700;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
        }

        .title-gold {
            background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-weight: 800;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
            animation: goldShine 3s ease-in-out infinite alternate;
        }

        @keyframes goldShine {
            0% {
                background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
            100% {
                background: linear-gradient(90deg, #FFA500, #FFD700, #FFA500);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
        }

        .professional-subtitle {
            font-family: 'Inter', sans-serif;
            font-size: 1.25rem;
            color: rgba(255, 255, 255, 0.95);
            font-weight: 400;
            margin: 0.5rem 0 1.5rem 0;
            letter-spacing: -0.01em;
            line-height: 1.5;
            text-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
        }

        .feature-badges {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin-top: 1.5rem;
            flex-wrap: wrap;
        }

        .badge {
            background: rgba(255, 255, 255, 0.2);
            backdrop-filter: blur(10px);
            padding: 0.6rem 1.3rem;
            border-radius: 50px;
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            font-weight: 600;
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
            text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
        }

        .badge:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .professional-header {
            animation: fadeInUp 0.8s ease-out;
        }

        .professional-title {
            animation: fadeInUp 0.8s ease-out 0.2s both;
        }

        .professional-subtitle {
            animation: fadeInUp 0.8s ease-out 0.4s both;
        }

        .feature-badges {
            animation: fadeInUp 0.8s ease-out 0.6s both;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .professional-header {
                padding: 2.5rem 1.5rem;
                margin: -1rem -1rem 2rem -1rem;
            }
            
            .professional-title {
                font-size: 2.5rem;
            }
            
            .professional-subtitle {
                font-size: 1.1rem;
            }
            
            .feature-badges {
                gap: 0.7rem;
            }
            
            .badge {
                padding: 0.5rem 1rem;
                font-size: 0.8rem;
            }
        }
        </style>

        <div class="professional-header">
            <div class="header-content">
                <h1 class="professional-title">
                    <span class="title-white">🏦 Plateforme Professionnelle de Pricing de Swaptions</span>
                </h1>
            </div>
        </div>
    """, unsafe_allow_html=True)    