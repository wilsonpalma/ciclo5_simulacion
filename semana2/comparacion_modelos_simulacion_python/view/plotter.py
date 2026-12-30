"""
Módulo de visualización para los resultados de simulación.
Genera gráficas comparativas de los diferentes modelos.
"""
import matplotlib.pyplot as plt
import numpy as np
from typing import List
from model.base_model import SimulationResult


class SimulationPlotter:
    """
    Clase responsable de graficar y comparar resultados de simulación.
    
    Sigue el principio de responsabilidad única: solo se encarga de la visualización.
    """
    
    def __init__(self, figsize: tuple = (10, 6), style: str = 'seaborn-v0_8'):
        """
        Inicializa el graficador.
        
        Args:
            figsize: Tamaño de la figura (ancho, alto) en pulgadas
            style: Estilo de matplotlib a usar
        """
        self.figsize = figsize
        try:
            plt.style.use(style)
        except OSError:
            # Fallback si el estilo no está disponible
            plt.style.use('default')
    
    def plot_comparison(self, results: List[SimulationResult], 
                       title: str = "Comparación de Modelos de Crecimiento Poblacional",
                       xlabel: str = "Tiempo",
                       ylabel: str = "Población",
                       show_grid: bool = True,
                       show_legend: bool = True) -> plt.Figure:
        """
        Genera una gráfica comparativa de múltiples resultados de simulación.
        
        Args:
            results: Lista de SimulationResult a graficar
            title: Título de la gráfica
            xlabel: Etiqueta del eje X
            ylabel: Etiqueta del eje Y
            show_grid: Mostrar cuadrícula
            show_legend: Mostrar leyenda
            
        Returns:
            matplotlib.figure.Figure: La figura generada
        """
        fig, ax = plt.subplots(figsize=self.figsize)
        
        # Colores y estilos para cada modelo
        styles = [
            {'color': 'blue', 'linestyle': '-', 'linewidth': 2, 'marker': 'o', 'markersize': 4},
            {'color': 'green', 'linestyle': '--', 'linewidth': 2, 'marker': 's', 'markersize': 4},
            {'color': 'red', 'linestyle': '-.', 'linewidth': 2, 'marker': '^', 'markersize': 4},
            {'color': 'orange', 'linestyle': ':', 'linewidth': 2, 'marker': 'd', 'markersize': 4},
            {'color': 'purple', 'linestyle': '-', 'linewidth': 2, 'marker': 'v', 'markersize': 4},
        ]
        
        for i, result in enumerate(results):
            style = styles[i % len(styles)]
            ax.plot(result.time, result.population, 
                   label=result.model_name,
                   color=style['color'],
                   linestyle=style['linestyle'],
                   linewidth=style['linewidth'],
                   marker=style['marker'],
                   markersize=style['markersize'],
                   markevery=max(1, len(result.time) // 10))
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        
        if show_grid:
            ax.grid(True, linestyle='--', alpha=0.7)
        
        if show_legend:
            ax.legend(fontsize=10, loc='best')
        
        plt.tight_layout()
        return fig
    
    def plot_individual(self, result: SimulationResult,
                       title: str = None,
                       xlabel: str = "Tiempo",
                       ylabel: str = "Población") -> plt.Figure:
        """
        Genera una gráfica individual para un solo resultado.
        
        Args:
            result: SimulationResult a graficar
            title: Título (usa el nombre del modelo si es None)
            xlabel: Etiqueta del eje X
            ylabel: Etiqueta del eje Y
            
        Returns:
            matplotlib.figure.Figure: La figura generada
        """
        if title is None:
            title = f"Modelo {result.model_name}"
        
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.plot(result.time, result.population, 'b-', linewidth=2, marker='o', markersize=4)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        ax.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        return fig
    
    def save_figure(self, fig: plt.Figure, filepath: str, dpi: int = 300) -> None:
        """
        Guarda la figura en un archivo.
        
        Args:
            fig: Figura de matplotlib a guardar
            filepath: Ruta del archivo de salida
            dpi: Resolución en puntos por pulgada
        """
        fig.savefig(filepath, dpi=dpi, bbox_inches='tight')
        print(f"Gráfica guardada en: {filepath}")
    
    def show(self) -> None:
        """Muestra todas las figuras abiertas."""
        plt.show()
    
    def close_all(self) -> None:
        """Cierra todas las figuras para liberar memoria."""
        plt.close('all')


def create_sample_data_plot(data: list, title: str = "Datos de Entrada") -> plt.Figure:
    """
    Crea una gráfica simple de los datos de entrada.
    
    Args:
        data: Lista de valores de población
        title: Título de la gráfica
        
    Returns:
        matplotlib.figure.Figure: La figura generada
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    time = np.arange(len(data))
    ax.plot(time, data, 'ko-', linewidth=2, markersize=6, label='Datos observados')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel("Período", fontsize=12)
    ax.set_ylabel("Población", fontsize=12)
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()
    plt.tight_layout()
    return fig