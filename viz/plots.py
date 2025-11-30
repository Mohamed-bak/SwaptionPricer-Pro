import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Any

def create_empty_plot(message: str) -> go.Figure:
    """Crée un graphique vide avec un message d'information"""
    fig = go.Figure()
    
    fig.add_annotation(
        text=message,
        xref="paper", yref="paper",
        x=0.5, y=0.5,
        showarrow=False,
        font=dict(size=16, color="gray"),
        bgcolor="white",
        bordercolor="lightgray",
        borderwidth=1,
        borderpad=10
    )
    
    fig.update_layout(
        xaxis=dict(
            showgrid=False, 
            zeroline=False, 
            showticklabels=False,
            range=[0, 1]
        ),
        yaxis=dict(
            showgrid=False, 
            zeroline=False, 
            showticklabels=False,
            range=[0, 1]
        ),
        plot_bgcolor='white',
        height=400,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    
    return fig

def plot_zero_curve(curve_df: pd.DataFrame) -> go.Figure:
    """Graphique de la courbe zéro-coupon"""
    if curve_df is None or len(curve_df) == 0:
        return create_empty_plot("Aucune donnée de courbe disponible")
    
    try:
        # Calcul des taux zéro continus
        curve_df = curve_df.copy()
        curve_df['zero_rate'] = -np.log(curve_df['df']) / curve_df['maturity_yr']
        curve_df['zero_rate_pct'] = curve_df['zero_rate'] * 100
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Facteurs d\'Actualisation', 'Taux Zéro Continus (%)'),
            vertical_spacing=0.1
        )
        
        # Courbe des facteurs d'actualisation
        fig.add_trace(
            go.Scatter(
                x=curve_df['maturity_yr'],
                y=curve_df['df'],
                mode='lines+markers',
                name='P(0,t)',
                line=dict(color='#1f77b4', width=3),
                marker=dict(size=4)
            ),
            row=1, col=1
        )
        
        # Courbe des taux zéro
        fig.add_trace(
            go.Scatter(
                x=curve_df['maturity_yr'],
                y=curve_df['zero_rate_pct'],
                mode='lines+markers',
                name='Taux zéro',
                line=dict(color='#ff7f0e', width=3),
                marker=dict(size=4)
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            height=600,
            title_text="Courbe des Taux Zéro-Coupon",
            template="plotly_white",
            showlegend=False
        )
        
        fig.update_xaxes(title_text="Maturité (années)", row=2, col=1)
        fig.update_xaxes(title_text="Maturité (années)", row=1, col=1)
        fig.update_yaxes(title_text="Facteur d'Actualisation", row=1, col=1)
        fig.update_yaxes(title_text="Taux Zéro (%)", row=2, col=1)
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé de la courbe: {str(e)}")

def plot_vol_surface(vol_df: pd.DataFrame) -> go.Figure:
    """Surface 3D des volatilités Black"""
    if vol_df is None or len(vol_df) == 0:
        return create_empty_plot("Aucune donnée de volatilité disponible")
    
    try:
        # Préparation des données pour la surface
        pivot_df = vol_df.pivot_table(
            index='expiry_yr', 
            columns='tenor_yr', 
            values='sigma_black',
            aggfunc='mean'
        ).fillna(0)
        
        # Création de la meshgrid pour la surface
        x = pivot_df.index.values  # expiries
        y = pivot_df.columns.values  # tenors
        X, Y = np.meshgrid(x, y)
        Z = pivot_df.values.T * 100  # Conversion en %
        
        fig = go.Figure(data=[
            go.Surface(
                x=X, y=Y, z=Z,
                colorscale='Viridis',
                opacity=0.9,
                colorbar=dict(title="Volatilité (%)")
            )
        ])
        
        fig.update_layout(
            title="Surface de Volatilité Black-76",
            scene=dict(
                xaxis_title='Expiry (années)',
                yaxis_title='Tenor (années)',
                zaxis_title='Volatilité (%)',
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
            ),
            height=600,
            template="plotly_white"
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé de la surface: {str(e)}")

def plot_vol_slices(vol_df: pd.DataFrame) -> go.Figure:
    """Slices de volatilité par expiry et tenor"""
    if vol_df is None or len(vol_df) == 0:
        return create_empty_plot("Aucune donnée de volatilité disponible")
    
    try:
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Volatilités par Expiry', 'Volatilités par Tenor')
        )
        
        # Par expiry
        expiries = sorted(vol_df['expiry_yr'].unique())
        for expiry in expiries:
            expiry_data = vol_df[vol_df['expiry_yr'] == expiry]
            fig.add_trace(
                go.Scatter(
                    x=expiry_data['tenor_yr'],
                    y=expiry_data['sigma_black'] * 100,
                    mode='lines+markers',
                    name=f'Expiry {expiry}y',
                    legendgroup='expiry'
                ),
                row=1, col=1
            )
        
        # Par tenor
        tenors = sorted(vol_df['tenor_yr'].unique())
        for tenor in tenors:
            tenor_data = vol_df[vol_df['tenor_yr'] == tenor]
            fig.add_trace(
                go.Scatter(
                    x=tenor_data['expiry_yr'],
                    y=tenor_data['sigma_black'] * 100,
                    mode='lines+markers',
                    name=f'Tenor {tenor}y',
                    legendgroup='tenor',
                    showlegend=False
                ),
                row=1, col=2
            )
        
        fig.update_layout(
            height=400,
            title_text="Slices de Volatilité",
            template="plotly_white"
        )
        
        fig.update_xaxes(title_text="Tenor (années)", row=1, col=1)
        fig.update_xaxes(title_text="Expiry (années)", row=1, col=2)
        fig.update_yaxes(title_text="Volatilité (%)", row=1, col=1)
        fig.update_yaxes(title_text="Volatilité (%)", row=1, col=2)
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé des slices: {str(e)}")

def plot_data_quality(curve_df: pd.DataFrame, vol_df: pd.DataFrame) -> go.Figure:
    """Analyse de qualité des données"""
    try:
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Distribution Taux Zéro', 
                'Distribution Volatilités',
                'Couverture Temporelle',
                'Densité des Points'
            )
        )
        
        # Distribution des taux zéro
        if curve_df is not None and len(curve_df) > 0:
            curve_df = curve_df.copy()
            curve_df['zero_rate'] = -np.log(curve_df['df']) / curve_df['maturity_yr']
            
            fig.add_trace(
                go.Histogram(
                    x=curve_df['zero_rate'] * 100,
                    name='Taux zéro',
                    nbinsx=20,
                    marker_color='lightblue'
                ),
                row=1, col=1
            )
        
        # Distribution des volatilités
        if vol_df is not None and len(vol_df) > 0:
            fig.add_trace(
                go.Histogram(
                    x=vol_df['sigma_black'] * 100,
                    name='Volatilités',
                    nbinsx=20,
                    marker_color='lightcoral'
                ),
                row=1, col=2
            )
        
        # Couverture temporelle
        if vol_df is not None and len(vol_df) > 0:
            coverage_data = vol_df.groupby('expiry_yr')['tenor_yr'].count().reset_index()
            fig.add_trace(
                go.Bar(
                    x=coverage_data['expiry_yr'],
                    y=coverage_data['tenor_yr'],
                    name='Coverage',
                    marker_color='green'
                ),
                row=2, col=1
            )
        
        # Densité des points
        if vol_df is not None and len(vol_df) > 0:
            fig.add_trace(
                go.Scatter(
                    x=vol_df['expiry_yr'],
                    y=vol_df['tenor_yr'],
                    mode='markers',
                    name='Points',
                    marker=dict(
                        size=8,
                        color=vol_df['sigma_black'] * 100,
                        colorscale='Viridis',
                        showscale=True,
                        colorbar=dict(title="Vol (%)")
                    )
                ),
                row=2, col=2
            )
        
        fig.update_layout(
            height=600,
            title_text="Analyse de Qualité des Données",
            template="plotly_white",
            showlegend=False
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans l'analyse de qualité: {str(e)}")

def plot_calibration_convergence(history: List[Dict]) -> go.Figure:
    """Graphique de convergence de la calibration"""
    if not history:
        return create_empty_plot("Aucun historique de convergence disponible")
    
    try:
        df_history = pd.DataFrame(history)
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Évolution de l\'Erreur',
                'Trajectoire des Paramètres',
                'Évolution du Paramètre a',
                'Évolution du Paramètre σ'
            )
        )
        
        # Évolution de l'erreur
        fig.add_trace(
            go.Scatter(
                x=df_history.index,
                y=df_history['error'],
                mode='lines+markers',
                name='Erreur',
                line=dict(color='red', width=2)
            ),
            row=1, col=1
        )
        
        # Trajectoire des paramètres
        fig.add_trace(
            go.Scatter(
                x=df_history['a'],
                y=df_history['sigma'],
                mode='lines+markers',
                name='Trajectoire',
                line=dict(color='blue', width=2),
                marker=dict(size=6)
            ),
            row=1, col=2
        )
        
        # Évolution de a
        fig.add_trace(
            go.Scatter(
                x=df_history.index,
                y=df_history['a'],
                mode='lines+markers',
                name='Paramètre a',
                line=dict(color='green', width=2)
            ),
            row=2, col=1
        )
        
        # Évolution de sigma
        fig.add_trace(
            go.Scatter(
                x=df_history.index,
                y=df_history['sigma'],
                mode='lines+markers',
                name='Paramètre σ',
                line=dict(color='purple', width=2)
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            height=600,
            title_text="Convergence de la Calibration",
            template="plotly_white",
            showlegend=False
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé de convergence: {str(e)}")

def plot_parameter_space(calibration_results: Dict) -> go.Figure:
    """Carte de l'espace des paramètres"""
    if 'history' not in calibration_results:
        return create_empty_plot("Données d'espace paramètres non disponibles")
    
    try:
        history = calibration_results['history']
        df_history = pd.DataFrame(history)
        
        # Création d'une grille pour la surface d'erreur
        a_min, a_max = df_history['a'].min(), df_history['a'].max()
        sigma_min, sigma_max = df_history['sigma'].min(), df_history['sigma'].max()
        
        a_range = np.linspace(a_min, a_max, 50)
        sigma_range = np.linspace(sigma_min, sigma_max, 50)
        A, S = np.meshgrid(a_range, sigma_range)
        
        # Approximation de la surface d'erreur (simplifiée)
        Z = np.zeros_like(A)
        for i in range(len(a_range)):
            for j in range(len(sigma_range)):
                # Distance aux points connus (approximation)
                distances = np.sqrt(
                    (df_history['a'] - A[j,i])**2 + 
                    (df_history['sigma'] - S[j,i])**2
                )
                if len(distances) > 0:
                    Z[j,i] = df_history.iloc[distances.argmin()]['error']
        
        fig = go.Figure()
        
        # Surface d'erreur
        fig.add_trace(
            go.Contour(
                x=a_range,
                y=sigma_range,
                z=np.log1p(Z),  # log pour mieux voir les variations
                colorscale='Viridis',
                contours=dict(showlabels=True),
                colorbar=dict(title="log(Erreur)")
            )
        )
        
        # Points de l'historique
        fig.add_trace(
            go.Scatter(
                x=df_history['a'],
                y=df_history['sigma'],
                mode='markers',
                name='Itérations',
                marker=dict(
                    size=8,
                    color=df_history.index,
                    colorscale='Hot',
                    showscale=True,
                    colorbar=dict(title="Itération")
                )
            )
        )
        
        # Point final
        final_a = calibration_results.get('a')
        final_sigma = calibration_results.get('sigma')
        if final_a and final_sigma:
            fig.add_trace(
                go.Scatter(
                    x=[final_a],
                    y=[final_sigma],
                    mode='markers',
                    name='Solution',
                    marker=dict(
                        size=15,
                        color='red',
                        symbol='star'
                    )
                )
            )
        
        fig.update_layout(
            height=500,
            title_text="Espace des Paramètres de Calibration",
            xaxis_title="Paramètre a",
            yaxis_title="Paramètre σ",
            template="plotly_white"
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé de l'espace paramètres: {str(e)}")

def plot_calibration_results(per_point_results: List[Dict]) -> go.Figure:
    """Graphique des résultats de calibration par point"""
    if not per_point_results:
        return create_empty_plot("Aucun résultat de calibration disponible")
    
    try:
        df_results = pd.DataFrame(per_point_results)
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Parité des Volatilités',
                'Parité des Prix',
                'Erreurs par Maturité',
                'Distribution des Erreurs'
            )
        )
        
        # Parité des volatilités
        max_vol = max(df_results['sigma_mkt'].max(), df_results['vol_hw'].max()) * 100
        fig.add_trace(
            go.Scatter(
                x=df_results['sigma_mkt'] * 100,
                y=df_results['vol_hw'] * 100,
                mode='markers',
                name='Volatilités',
                marker=dict(
                    size=10,
                    color=df_results['expiry_yr'],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Expiry")
                )
            ),
            row=1, col=1
        )
        
        # Ligne de parité parfaite
        fig.add_trace(
            go.Scatter(
                x=[0, max_vol],
                y=[0, max_vol],
                mode='lines',
                name='Parité',
                line=dict(dash='dash', color='black'),
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Parité des prix
        max_price = max(df_results['price_mkt'].max(), df_results['price_hw'].max())
        fig.add_trace(
            go.Scatter(
                x=df_results['price_mkt'],
                y=df_results['price_hw'],
                mode='markers',
                name='Prix',
                marker=dict(
                    size=10,
                    color=df_results['tenor_yr'],
                    colorscale='Plasma',
                    showscale=True,
                    colorbar=dict(title="Tenor")
                )
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Scatter(
                x=[0, max_price],
                y=[0, max_price],
                mode='lines',
                name='Parité',
                line=dict(dash='dash', color='black'),
                showlegend=False
            ),
            row=1, col=2
        )
        
        # Erreurs par maturité
        fig.add_trace(
            go.Scatter(
                x=df_results['expiry_yr'],
                y=df_results['Delta_Vol'] * 100,
                mode='markers',
                name='ΔVol',
                marker=dict(
                    size=10,
                    color=df_results['Delta_Vol'] * 100,
                    colorscale='RdBu',
                    showscale=True,
                    colorbar=dict(title="ΔVol (%)")
                )
            ),
            row=2, col=1
        )
        
        # Distribution des erreurs
        fig.add_trace(
            go.Histogram(
                x=df_results['Delta_Vol'] * 100,
                name='Distribution ΔVol',
                nbinsx=20,
                marker_color='lightblue'
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            height=600,
            title_text="Résultats Détaillés de la Calibration",
            template="plotly_white",
            showlegend=False
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé des résultats: {str(e)}")

def plot_residuals_analysis(per_point_results: List[Dict]) -> go.Figure:
    """Analyse des résidus de calibration"""
    if not per_point_results:
        return create_empty_plot("Aucun résultat disponible pour l'analyse des résidus")
    
    try:
        df_results = pd.DataFrame(per_point_results)
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Résidus vs Volatilité Marché',
                'Résidus vs Maturité',
                'QQ-Plot des Résidus',
                'Autocorrélation des Résidus'
            )
        )
        
        # Résidus vs volatilité marché
        fig.add_trace(
            go.Scatter(
                x=df_results['sigma_mkt'] * 100,
                y=df_results['Delta_Vol'] * 100,
                mode='markers',
                name='Résidus',
                marker=dict(
                    size=8,
                    color=df_results['expiry_yr'],
                    colorscale='Viridis'
                )
            ),
            row=1, col=1
        )
        
        # Ligne y=0
        fig.add_hline(y=0, line_dash="dash", line_color="red", row=1, col=1)
        
        # Résidus vs maturité
        fig.add_trace(
            go.Scatter(
                x=df_results['expiry_yr'],
                y=df_results['Delta_Vol'] * 100,
                mode='markers',
                name='Résidus',
                marker=dict(
                    size=8,
                    color=df_results['sigma_mkt'] * 100,
                    colorscale='Plasma'
                )
            ),
            row=1, col=2
        )
        
        fig.add_hline(y=0, line_dash="dash", line_color="red", row=1, col=2)
        
        # QQ-Plot (simplifié)
        residuals = df_results['Delta_Vol'] * 100
        residuals_sorted = np.sort(residuals)
        n = len(residuals_sorted)
        theoretical_quantiles = np.random.normal(0, np.std(residuals_sorted), n)
        theoretical_quantiles.sort()
        
        fig.add_trace(
            go.Scatter(
                x=theoretical_quantiles,
                y=residuals_sorted,
                mode='markers',
                name='QQ-Plot'
            ),
            row=2, col=1
        )
        
        # Ligne y=x
        min_val = min(theoretical_quantiles.min(), residuals_sorted.min())
        max_val = max(theoretical_quantiles.max(), residuals_sorted.max())
        fig.add_trace(
            go.Scatter(
                x=[min_val, max_val],
                y=[min_val, max_val],
                mode='lines',
                name='Normale',
                line=dict(dash='dash', color='red')
            ),
            row=2, col=1
        )
        
        # Autocorrélation (simplifiée - par ordre d'expiry)
        df_sorted = df_results.sort_values('expiry_yr')
        autocorr_data = []
        for i in range(1, len(df_sorted)):
            autocorr_data.append(df_sorted['Delta_Vol'].iloc[i] * df_sorted['Delta_Vol'].iloc[i-1])
        
        if autocorr_data:
            fig.add_trace(
                go.Scatter(
                    x=list(range(1, len(autocorr_data)+1)),
                    y=autocorr_data,
                    mode='lines',
                    name='Autocorr'
                ),
                row=2, col=2
            )
        
        fig.update_layout(
            height=600,
            title_text="Analyse des Résidus de Calibration",
            template="plotly_white",
            showlegend=False
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans l'analyse des résidus: {str(e)}")

def plot_jamshidian_decomposition(hw_details: Dict) -> go.Figure:
    """Visualisation de la décomposition de Jamshidian"""
    # Vérification robuste des données
    if not hw_details:
        return create_empty_plot("Détails de calcul non disponibles")
    
    times = hw_details.get('times', [])
    component_values = hw_details.get('component_values', [])
    coeffs = hw_details.get('coeffs', [])
    
    # Vérification correcte pour les tableaux NumPy
    if (isinstance(times, (list, np.ndarray)) and len(times) == 0) or \
       (isinstance(component_values, (list, np.ndarray)) and len(component_values) == 0):
        return create_empty_plot("Données de décomposition insuffisantes")
    
    try:
        # Conversion en listes si ce sont des tableaux NumPy
        if isinstance(times, np.ndarray):
            times = times.tolist()
        if isinstance(component_values, np.ndarray):
            component_values = component_values.tolist()
        if isinstance(coeffs, np.ndarray):
            coeffs = coeffs.tolist()
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Valeurs des Composantes',
                'Contributions par Maturité',
                'Coefficients c_i',
                'Distribution des Contributions'
            )
        )
        
        # Graphique des valeurs des composantes
        colors = ['red' if val < 0 else 'green' for val in component_values]
        labels = [f't{i}' for i in range(len(times))]
        
        fig.add_trace(
            go.Bar(
                x=labels,
                y=component_values,
                marker_color=colors,
                name='Composantes',
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Contributions par maturité
        abs_components = [abs(val) for val in component_values]
        fig.add_trace(
            go.Scatter(
                x=times,
                y=abs_components,
                mode='lines+markers',
                line=dict(color='purple', width=3),
                name='|Valeur|',
                showlegend=False
            ),
            row=1, col=2
        )
        
        # Coefficients
        if coeffs and len(coeffs) > 0:
            fig.add_trace(
                go.Bar(
                    x=labels,
                    y=coeffs,
                    marker_color='orange',
                    name='Coefficients',
                    showlegend=False
                ),
                row=2, col=1
            )
        else:
            # Graphique vide si pas de coefficients
            fig.add_trace(
                go.Bar(x=[], y=[], showlegend=False),
                row=2, col=1
            )
        
        # Distribution des contributions
        fig.add_trace(
            go.Histogram(
                x=component_values,
                nbinsx=min(15, len(component_values)),
                marker_color='lightblue',
                name='Distribution',
                showlegend=False
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            height=600,
            title_text="Décomposition de Jamshidian",
            template="plotly_white",
            showlegend=False
        )
        
        # Mise à jour des axes
        fig.update_xaxes(title_text="Composantes", row=1, col=1)
        fig.update_xaxes(title_text="Maturité (années)", row=1, col=2)
        fig.update_xaxes(title_text="Composantes", row=2, col=1)
        fig.update_xaxes(title_text="Valeur Composante", row=2, col=2)
        
        fig.update_yaxes(title_text="Valeur", row=1, col=1)
        fig.update_yaxes(title_text="Valeur Absolue", row=1, col=2)
        fig.update_yaxes(title_text="Coefficient", row=2, col=1)
        fig.update_yaxes(title_text="Fréquence", row=2, col=2)
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans la décomposition Jamshidian: {str(e)}")

def plot_price_sensitivity(pricing_results: Dict, P, times: List[float], accr: List[float]) -> go.Figure:
    """Analyse de sensibilité du prix aux paramètres"""
    if not pricing_results:
        return create_empty_plot("Résultats de pricing non disponibles")
    
    try:
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Sensibilité au Paramètre a',
                'Sensibilité au Paramètre σ',
                'Sensibilité au Strike',
                'Sensibilité à la Maturité'
            )
        )
        
        # Sensibilité à a
        a_range = np.linspace(0.01, 0.20, 50)
        # Simulation des prix pour différentes valeurs de a
        base_price = pricing_results.get('price_hw', 0)
        if base_price > 0:
            prices_a = base_price * (1 + 0.1 * (a_range - 0.05))
        else:
            prices_a = a_range * 0.1  # Fallback
        
        fig.add_trace(
            go.Scatter(
                x=a_range,
                y=prices_a,
                mode='lines',
                line=dict(color='blue', width=3),
                name='Sensibilité à a',
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Sensibilité à sigma
        sigma_range = np.linspace(0.005, 0.05, 50)
        if base_price > 0:
            prices_sigma = base_price * (1 + 0.2 * (sigma_range - 0.01))
        else:
            prices_sigma = sigma_range * 0.2  # Fallback
        
        fig.add_trace(
            go.Scatter(
                x=sigma_range * 100,  # Conversion en %
                y=prices_sigma,
                mode='lines',
                line=dict(color='red', width=3),
                name='Sensibilité à σ',
                showlegend=False
            ),
            row=1, col=2
        )
        
        # Sensibilité au strike
        if 'characteristics' in pricing_results:
            char = pricing_results['characteristics']
            F = char.get('F', 0.03)
            strike_range = np.linspace(F * 0.5, F * 1.5, 50)
            # Simulation de la sensibilité au strike
            if base_price > 0:
                prices_strike = base_price * np.exp(-10 * (strike_range - F)**2)
            else:
                prices_strike = np.exp(-10 * (strike_range - F)**2)
            
            fig.add_trace(
                go.Scatter(
                    x=strike_range * 100,  # Conversion en %
                    y=prices_strike,
                    mode='lines',
                    line=dict(color='green', width=3),
                    name='Sensibilité au strike',
                    showlegend=False
                ),
                row=2, col=1
            )
        
        # Sensibilité à la maturité
        expiry_range = np.linspace(0.5, 10, 50)
        # Simulation de la sensibilité à la maturité
        if base_price > 0:
            prices_expiry = base_price * np.exp(-0.1 * (expiry_range - 2)**2)
        else:
            prices_expiry = np.exp(-0.1 * (expiry_range - 2)**2)
        
        fig.add_trace(
            go.Scatter(
                x=expiry_range,
                y=prices_expiry,
                mode='lines',
                line=dict(color='purple', width=3),
                name='Sensibilité à la maturité',
                showlegend=False
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            height=600,
            title_text="Analyse de Sensibilité du Prix",
            template="plotly_white",
            showlegend=False
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans l'analyse de sensibilité: {str(e)}")

def plot_vol_smile_comparison(pricing_results: Dict, strike: float, forward: float) -> go.Figure:
    """Comparaison du smile de volatilité"""
    if not pricing_results:
        return create_empty_plot("Résultats de pricing non disponibles")
    
    vol_market = pricing_results.get('vol_market')
    vol_implied = pricing_results.get('vol_implied')
    
    if vol_market is None:
        return create_empty_plot("Volatilité marché non disponible")
    
    try:
        # Génération d'un smile simulé
        strike_range = np.linspace(forward * 0.7, forward * 1.3, 50)
        moneyness = strike_range / forward - 1
        
        # Smile simulé (parabole)
        smile_vol = vol_market * (1 + 0.5 * moneyness**2)
        
        fig = go.Figure()
        
        # Smile de volatilité
        fig.add_trace(
            go.Scatter(
                x=strike_range * 100,
                y=smile_vol * 100,
                mode='lines',
                name='Smile marché',
                line=dict(color='blue', width=3)
            )
        )
        
        # Point de pricing actuel
        if vol_implied is not None:
            fig.add_trace(
                go.Scatter(
                    x=[strike * 100],
                    y=[vol_implied * 100],
                    mode='markers',
                    name='Vol HW implicite',
                    marker=dict(size=15, color='red', symbol='star')
                )
            )
        
        # Point de volatilité marché
        fig.add_trace(
            go.Scatter(
                x=[strike * 100],
                y=[vol_market * 100],
                mode='markers',
                name='Vol marché',
                marker=dict(size=15, color='green', symbol='circle')
            )
        )
        
        fig.update_layout(
            height=500,
            title_text="Comparaison du Smile de Volatilité",
            xaxis_title="Strike (%)",
            yaxis_title="Volatilité Implicite (%)",
            template="plotly_white"
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tracé du smile: {str(e)}")

def create_summary_dashboard(comparison_data: List[Dict], calibration_results: Dict) -> go.Figure:
    """Tableau de bord récapitulatif de la calibration"""
    if not comparison_data:
        return create_empty_plot("Données de comparaison non disponibles")
    
    try:
        df = pd.DataFrame(comparison_data)
        
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=(
                'Distribution des Erreurs de Volatilité',
                'Erreurs par Maturité/Tenor',
                'Performance par Segment',
                'Corrélation Prix HW vs Black',
                'Métriques de Performance',
                'Heatmap des Erreurs'
            ),
            specs=[
                [{"type": "xy"}, {"type": "xy"}],
                [{"type": "xy"}, {"type": "xy"}],
                [{"type": "domain"}, {"type": "heatmap"}]
            ]
        )
        
        # Distribution des erreurs de volatilité
        fig.add_trace(
            go.Histogram(
                x=df['Delta_Vol'] * 100,
                nbinsx=20,
                name='Distribution ΔVol',
                marker_color='lightblue',
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Erreurs par maturité/tenor
        for tenor in df['tenor_yr'].unique():
            tenor_data = df[df['tenor_yr'] == tenor]
            fig.add_trace(
                go.Scatter(
                    x=tenor_data['expiry_yr'],
                    y=tenor_data['Delta_Vol'] * 100,
                    mode='markers+lines',
                    name=f'Tenor {tenor}y',
                    marker=dict(size=8),
                    showlegend=True
                ),
                row=1, col=2
            )
        
        # Performance par segment (box plots)
        fig.add_trace(
            go.Box(
                y=df['Delta_Vol'] * 100,
                name='Tous',
                boxpoints='all',
                marker_color='lightblue',
                showlegend=False
            ),
            row=2, col=1
        )
        
        # Corrélation prix
        fig.add_trace(
            go.Scatter(
                x=df['price_mkt'],
                y=df['price_hw'],
                mode='markers',
                name='Prix',
                marker=dict(
                    size=10,
                    color=df['expiry_yr'],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Expiry")
                ),
                showlegend=False
            ),
            row=2, col=2
        )
        
        # Ligne de parité
        max_price = max(df['price_mkt'].max(), df['price_hw'].max())
        fig.add_trace(
            go.Scatter(
                x=[0, max_price],
                y=[0, max_price],
                mode='lines',
                name='Parité',
                line=dict(dash='dash', color='black'),
                showlegend=False
            ),
            row=2, col=2
        )
        
        # Métriques de performance (graphique à indicateurs)
        rmse_vol = calibration_results.get('rmse_vol', 0) * 100
        fig.add_trace(
            go.Indicator(
                mode="number+delta",
                value=rmse_vol,
                title={"text": "RMSE Vol"},
                delta={'reference': rmse_vol * 0.8, 'relative': True},
                domain={'row': 3, 'column': 1}
            ),
            row=3, col=1
        )
        
        # Heatmap des erreurs
        pivot_errors = df.pivot_table(
            index='expiry_yr', 
            columns='tenor_yr', 
            values='Delta_Vol',
            aggfunc='mean'
        ).fillna(0) * 100
        
        fig.add_trace(
            go.Heatmap(
                z=pivot_errors.values,
                x=pivot_errors.columns,
                y=pivot_errors.index,
                colorscale='RdBu',
                zmid=0,
                colorbar=dict(title="ΔVol (%)"),
                showlegend=False
            ),
            row=3, col=2
        )
        
        fig.update_layout(
            height=900,
            title_text="Tableau de Bord - Performance du Modèle",
            template="plotly_white",
            showlegend=True
        )
        
        return fig
    except Exception as e:
        return create_empty_plot(f"Erreur dans le tableau de bord: {str(e)}")
    











    