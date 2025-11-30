# SwaptionPricer

Application Streamlit pour la valorisation des swaptions européennes utilisant les modèles Black-76 et Hull-White 1F.

## Fonctionnalités

- **Chargement de données** : Courbes de taux, surfaces de volatilité
- **Calibration** : Paramètres Hull-White sur volatilités marché
- **Pricing** : Swaptions via Black-76 et Hull-White
- **Visualisations** : Graphiques interactifs et tableaux de bord
- **Rapports** : Export des résultats et métriques

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Structure du projet

- `app.py` : Application principale
- `app_pages/` : Pages de l'interface
- `core/` : Logique métier et calculs
- `viz/` : Visualisations et graphiques
- `utils/` : Utilitaires divers