"""
Vista: Capa de presentación y visualización para el método de aceptación-rechazo.
"""

from .visualization import (
    plot_target_vs_proposed,
    plot_accepted_rejected_scatter,
    plot_histogram_vs_theoretical,
    plot_efficiency_comparison,
    create_comprehensive_figure,
    save_all_plots,
)

# GUI (Streamlit) es opcional - import lazy para evitar error si no está instalado
def _get_gui():
    from .gui import run_streamlit_app
    return run_streamlit_app

__all__ = [
    "plot_target_vs_proposed",
    "plot_accepted_rejected_scatter",
    "plot_histogram_vs_theoretical",
    "plot_efficiency_comparison",
    "create_comprehensive_figure",
    "save_all_plots",
    "run_streamlit_app",
]

# run_streamlit_app disponible via _get_gui() para lazy loading