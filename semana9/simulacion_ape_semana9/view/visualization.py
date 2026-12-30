"""
Visualizaciones con Matplotlib para el método de aceptación-rechazo.

Incluye:
1. Gráfica de la curva objetivo vs propuesta (f(x) vs g(x) y M*g(x))
2. Dispersión de valores aceptados vs rechazados
3. Histograma de muestras aceptadas vs densidad teórica
4. Comparación de eficiencia experimental vs teórica
5. Figura completa combinada
"""

from typing import List, Optional
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.figure import Figure

from model.distributions import DistributionPair
from model.acceptance_rejection import AcceptanceRejectionResult


# Configuración de estilo global
plt.style.use("seaborn-v0_8-whitegrid")
COLORS = {
    "target": "#2E86AB",      # Azul para distribución objetivo
    "proposed": "#A23B72",    # Rosa/Magenta para propuesta
    "envelope": "#F18F01",    # Naranja para M*g(x)
    "accepted": "#27AE60",    # Verde para aceptados
    "rejected": "#E74C3C",    # Rojo para rechazados
    "theoretical": "#8E44AD", # Púrpura para línea teórica
    "bg": "#FDFEFE",
}


def plot_target_vs_proposed(
    distribution: DistributionPair,
    n_points: int = 500,
    figsize: tuple = (8, 5),
) -> Figure:
    """
    Gráfica 1: Distribución objetivo f(x), propuesta g(x) y sobre M*g(x).

    Muestra visualmente la relación f(x) ≤ M*g(x) que garantiza el algoritmo.
    """
    fig, ax = plt.subplots(figsize=figsize)

    x = np.linspace(distribution.x_min, distribution.x_max, n_points)
    f_x = np.array([distribution.target_pdf(xi) for xi in x])
    g_x = np.array([distribution.proposed_pdf(xi) for xi in x])
    mg_x = distribution.m_constant * g_x

    ax.plot(x, f_x, color=COLORS["target"], linewidth=2.5, label=r"$f(x)$ (Objetivo)")
    ax.plot(x, g_x, color=COLORS["proposed"], linewidth=2, linestyle="--", label=r"$g(x)$ (Propuesta)")
    ax.plot(x, mg_x, color=COLORS["envelope"], linewidth=2, linestyle=":", label=r"$M \cdot g(x)$ (Sobre)")

    ax.fill_between(x, 0, f_x, alpha=0.15, color=COLORS["target"])
    ax.fill_between(x, f_x, mg_x, alpha=0.1, color=COLORS["envelope"])

    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("Densidad", fontsize=12)
    ax.set_title(
        f"Distribuciones: {distribution.name}\n"
        f"M = {distribution.m_constant}, Eficiencia teórica = {distribution.theoretical_efficiency:.2f}%",
        fontsize=13,
        fontweight="bold",
    )
    ax.legend(fontsize=11, loc="upper right")
    ax.grid(True, alpha=0.3)
    ax.set_xlim(distribution.x_min, distribution.x_max)
    ax.set_ylim(0, max(mg_x) * 1.15)

    plt.tight_layout()
    return fig


def plot_accepted_rejected_scatter(
    result: AcceptanceRejectionResult,
    max_points: int = 2000,
    figsize: tuple = (8, 5),
) -> Figure:
    """
    Gráfica 2: Dispersión de candidatos aceptados vs rechazados en el plano (X, U).

    Muestra la región de aceptación U ≤ f(X)/(M*g(X)) visualmente.
    """
    fig, ax = plt.subplots(figsize=figsize)

    # Submuestreo si hay muchos puntos para rendimiento visual
    accepted = result.accepted_samples
    rejected = result.rejected_samples
    u_accepted = result.uniform_values[:result.accepted_count]
    u_rejected = result.uniform_values[result.accepted_count:]

    # Generar puntos para la curva de aceptación R = f(x)/(M*g(x))
    dist = DISTRIBUTION_MAP.get(result.distribution_name)
    if dist:
        x_curve = np.linspace(dist.x_min, dist.x_max, 500)
        r_curve = np.array([
            dist.target_pdf(xi) / (dist.m_constant * dist.proposed_pdf(xi))
            if dist.proposed_pdf(xi) > 0 else 0
            for xi in x_curve
        ])
        ax.plot(x_curve, r_curve, color=COLORS["target"], linewidth=2.5, label=r"$R(x) = f(x)/(M \cdot g(x))$")
        ax.fill_between(x_curve, 0, r_curve, alpha=0.15, color=COLORS["accepted"], label="Región de aceptación")

    # Limitar puntos para visualización
    if len(accepted) > max_points:
        idx = np.random.choice(len(accepted), max_points, replace=False)
        accepted = [accepted[i] for i in idx]
        u_accepted = [u_accepted[i] for i in idx]
    if len(rejected) > max_points:
        idx = np.random.choice(len(rejected), max_points, replace=False)
        rejected = [rejected[i] for i in idx]
        u_rejected = [u_rejected[i] for i in idx]

    ax.scatter(accepted, u_accepted, c=COLORS["accepted"], alpha=0.5, s=15, label="Aceptados (U ≤ R)", marker="o")
    ax.scatter(rejected, u_rejected, c=COLORS["rejected"], alpha=0.5, s=15, label="Rechazados (U > R)", marker="x")

    ax.set_xlabel("X (candidato)", fontsize=12)
    ax.set_ylabel("U (uniforme)", fontsize=12)
    ax.set_title(
        f"Criterio de Aceptación-Rechazo: {result.distribution_name}\n"
        f"N = {result.n_candidates}, Aceptados = {result.accepted_count}, Rechazados = {result.rejected_count}",
        fontsize=12,
        fontweight="bold",
    )
    ax.legend(fontsize=10, loc="upper right")
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.05)

    plt.tight_layout()
    return fig


def plot_histogram_vs_theoretical(
    result: AcceptanceRejectionResult,
    bins: int = 30,
    figsize: tuple = (8, 5),
) -> Figure:
    """
    Gráfica 3: Histograma de muestras aceptadas vs densidad teórica f(x).

    Valida que las muestras generadas siguen la distribución objetivo.
    """
    fig, ax = plt.subplots(figsize=figsize)

    if not result.accepted_samples:
        ax.text(0.5, 0.5, "No hay muestras aceptadas", ha="center", va="center", transform=ax.transAxes, fontsize=14)
        return fig

    dist = DISTRIBUTION_MAP.get(result.distribution_name)

    # Histograma de muestras aceptadas (densidad)
    ax.hist(
        result.accepted_samples,
        bins=bins,
        density=True,
        alpha=0.6,
        color=COLORS["accepted"],
        edgecolor="white",
        linewidth=0.5,
        label="Muestras aceptadas (histograma)",
    )

    # Curva teórica f(x)
    if dist:
        x = np.linspace(dist.x_min, dist.x_max, 500)
        f_x = np.array([dist.target_pdf(xi) for xi in x])
        ax.plot(x, f_x, color=COLORS["target"], linewidth=2.5, label=r"$f(x)$ teórica")

    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("Densidad", fontsize=12)
    ax.set_title(
        f"Validación: Histograma vs Densidad Teórica\n"
        f"{result.distribution_name} | N = {result.n_candidates} | Eficiencia = {result.experimental_efficiency:.2f}%",
        fontsize=12,
        fontweight="bold",
    )
    ax.legend(fontsize=10, loc="upper right")
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    return fig


def plot_efficiency_comparison(
    results: List[AcceptanceRejectionResult],
    figsize: tuple = (8, 5),
) -> Figure:
    """
    Gráfica 4: Comparación de eficiencia experimental vs teórica para diferentes N.

    Muestra convergencia de la eficiencia experimental a la teórica.
    """
    fig, ax = plt.subplots(figsize=figsize)

    n_values = [r.n_candidates for r in results]
    exp_efficiencies = [r.experimental_efficiency for r in results]
    theo_efficiency = results[0].theoretical_efficiency if results else 0

    ax.plot(n_values, exp_efficiencies, "o-", color=COLORS["accepted"], linewidth=2, markersize=8, label="Eficiencia experimental")
    ax.axhline(y=theo_efficiency, color=COLORS["theoretical"], linestyle="--", linewidth=2, label=f"Eficiencia teórica ({theo_efficiency:.2f}%)")

    # Añadir valores en los puntos
    for n, eff in zip(n_values, exp_efficiencies):
        ax.annotate(f"{eff:.2f}%", (n, eff), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=10)

    ax.set_xlabel("Número de candidatos (N)", fontsize=12)
    ax.set_ylabel("Eficiencia (%)", fontsize=12)
    ax.set_title(
        f"Convergencia de Eficiencia: {results[0].distribution_name if results else ''}\n"
        f"M = {results[0].m_constant if results else 0}",
        fontsize=12,
        fontweight="bold",
    )
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_xscale("log")
    ax.set_ylim(0, max(exp_efficiencies + [theo_efficiency]) * 1.2)

    plt.tight_layout()
    return fig


def create_comprehensive_figure(
    results: List[AcceptanceRejectionResult],
    distribution: DistributionPair,
    figsize: tuple = (16, 12),
) -> Figure:
    """
    Crea una figura completa 2x2 con todas las visualizaciones para un conjunto de resultados.

    Layout:
    [0,0] Target vs Proposed    [0,1] Scatter Accepted/Rejected (último resultado)
    [1,0] Histogram vs Theory   [1,1] Efficiency Comparison
    """
    fig = plt.figure(figsize=figsize)
    gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.35, wspace=0.25)

    # Último resultado (mayor N) para scatter e histograma
    last_result = results[-1] if results else None

    # 1. Target vs Proposed
    ax1 = fig.add_subplot(gs[0, 0])
    x = np.linspace(distribution.x_min, distribution.x_max, 500)
    f_x = np.array([distribution.target_pdf(xi) for xi in x])
    g_x = np.array([distribution.proposed_pdf(xi) for xi in x])
    mg_x = distribution.m_constant * g_x

    ax1.plot(x, f_x, color=COLORS["target"], linewidth=2.5, label=r"$f(x)$")
    ax1.plot(x, g_x, color=COLORS["proposed"], linewidth=2, linestyle="--", label=r"$g(x)$")
    ax1.plot(x, mg_x, color=COLORS["envelope"], linewidth=2, linestyle=":", label=r"$M \cdot g(x)$")
    ax1.fill_between(x, 0, f_x, alpha=0.15, color=COLORS["target"])
    ax1.set_title("Distribuciones Objetivo y Propuesta", fontweight="bold")
    ax1.set_xlabel("x")
    ax1.set_ylabel("Densidad")
    ax1.legend(fontsize=9)
    ax1.grid(True, alpha=0.3)

    # 2. Scatter (usar último resultado)
    ax2 = fig.add_subplot(gs[0, 1])
    if last_result:
        accepted = last_result.accepted_samples
        rejected = last_result.rejected_samples
        u_acc = last_result.uniform_values[:last_result.accepted_count]
        u_rej = last_result.uniform_values[last_result.accepted_count:]

        # Curva de aceptación
        x_curve = np.linspace(distribution.x_min, distribution.x_max, 500)
        r_curve = np.array([
            distribution.target_pdf(xi) / (distribution.m_constant * distribution.proposed_pdf(xi))
            if distribution.proposed_pdf(xi) > 0 else 0
            for xi in x_curve
        ])
        ax2.plot(x_curve, r_curve, color=COLORS["target"], linewidth=2)
        ax2.fill_between(x_curve, 0, r_curve, alpha=0.15, color=COLORS["accepted"])

        # Submuestreo
        max_pts = 1500
        if len(accepted) > max_pts:
            idx = np.random.choice(len(accepted), max_pts, replace=False)
            accepted = [accepted[i] for i in idx]
            u_acc = [u_acc[i] for i in idx]
        if len(rejected) > max_pts:
            idx = np.random.choice(len(rejected), max_pts, replace=False)
            rejected = [rejected[i] for i in idx]
            u_rej = [u_rej[i] for i in idx]

        ax2.scatter(accepted, u_acc, c=COLORS["accepted"], alpha=0.5, s=10, label="Aceptados", marker="o")
        ax2.scatter(rejected, u_rej, c=COLORS["rejected"], alpha=0.5, s=10, label="Rechazados", marker="x")
        ax2.set_title(f"Criterio Aceptación (N={last_result.n_candidates})", fontweight="bold")
        ax2.set_xlabel("X")
        ax2.set_ylabel("U")
        ax2.legend(fontsize=8)
        ax2.grid(True, alpha=0.3)
        ax2.set_xlim(0, 1)
        ax2.set_ylim(0, 1.05)

    # 3. Histogram vs Theory
    ax3 = fig.add_subplot(gs[1, 0])
    if last_result and last_result.accepted_samples:
        ax3.hist(last_result.accepted_samples, bins=30, density=True, alpha=0.6,
                 color=COLORS["accepted"], edgecolor="white", linewidth=0.5, label="Muestras")
        x = np.linspace(distribution.x_min, distribution.x_max, 500)
        f_x = np.array([distribution.target_pdf(xi) for xi in x])
        ax3.plot(x, f_x, color=COLORS["target"], linewidth=2.5, label=r"$f(x)$ teórica")
        ax3.set_title(f"Validación Histograma (N={last_result.n_candidates})", fontweight="bold")
        ax3.set_xlabel("x")
        ax3.set_ylabel("Densidad")
        ax3.legend(fontsize=9)
        ax3.grid(True, alpha=0.3)

    # 4. Efficiency Comparison
    ax4 = fig.add_subplot(gs[1, 1])
    if results:
        n_vals = [r.n_candidates for r in results]
        exp_eff = [r.experimental_efficiency for r in results]
        theo = results[0].theoretical_efficiency
        ax4.plot(n_vals, exp_eff, "o-", color=COLORS["accepted"], linewidth=2, markersize=8, label="Experimental")
        ax4.axhline(y=theo, color=COLORS["theoretical"], linestyle="--", linewidth=2, label=f"Teórica ({theo:.2f}%)")
        for n, e in zip(n_vals, exp_eff):
            ax4.annotate(f"{e:.2f}%", (n, e), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
        ax4.set_title("Convergencia de Eficiencia", fontweight="bold")
        ax4.set_xlabel("N (escala log)")
        ax4.set_ylabel("Eficiencia (%)")
        ax4.set_xscale("log")
        ax4.legend(fontsize=9)
        ax4.grid(True, alpha=0.3)

    fig.suptitle(
        f"Método de Aceptación-Rechazo de Von Neumann: {distribution.name}\n"
        f"M = {distribution.m_constant} | Eficiencia Teórica = {distribution.theoretical_efficiency:.2f}%",
        fontsize=15,
        fontweight="bold",
        y=0.98,
    )

    return fig


def save_all_plots(
    results: List[AcceptanceRejectionResult],
    distribution: DistributionPair,
    output_dir: str = "output/plots",
) -> List[str]:
    """
    Guarda todas las gráficas individuales y la figura completa en disco.

    Args:
        results: Lista de resultados de simulación.
        distribution: Distribución utilizada.
        output_dir: Directorio de salida.

    Returns:
        Lista de rutas de archivos guardados.
    """
    import os
    os.makedirs(output_dir, exist_ok=True)

    saved_files = []
    base_name = distribution.name.replace(" ", "_").replace("=", "").replace("²", "2").replace("*", "")

    # 1. Target vs Proposed
    fig1 = plot_target_vs_proposed(distribution)
    path1 = os.path.join(output_dir, f"{base_name}_distributions.png")
    fig1.savefig(path1, dpi=300, bbox_inches="tight")
    plt.close(fig1)
    saved_files.append(path1)

    # 2. Scatter (último resultado)
    if results:
        fig2 = plot_accepted_rejected_scatter(results[-1])
        path2 = os.path.join(output_dir, f"{base_name}_scatter_N{results[-1].n_candidates}.png")
        fig2.savefig(path2, dpi=300, bbox_inches="tight")
        plt.close(fig2)
        saved_files.append(path2)

        # 3. Histogram
        fig3 = plot_histogram_vs_theoretical(results[-1])
        path3 = os.path.join(output_dir, f"{base_name}_histogram_N{results[-1].n_candidates}.png")
        fig3.savefig(path3, dpi=300, bbox_inches="tight")
        plt.close(fig3)
        saved_files.append(path3)

        # 4. Efficiency comparison
        fig4 = plot_efficiency_comparison(results)
        path4 = os.path.join(output_dir, f"{base_name}_efficiency.png")
        fig4.savefig(path4, dpi=300, bbox_inches="tight")
        plt.close(fig4)
        saved_files.append(path4)

        # 5. Comprehensive figure
        fig5 = create_comprehensive_figure(results, distribution)
        path5 = os.path.join(output_dir, f"{base_name}_comprehensive.png")
        fig5.savefig(path5, dpi=300, bbox_inches="tight")
        plt.close(fig5)
        saved_files.append(path5)

    return saved_files


# Mapa para lookup de distribuciones por nombre
DISTRIBUTION_MAP = {
    "f(x)=2x, g(x)=1": None,  # Se llenará al importar
    "f(x)=3x², g(x)=1": None,
}

def _init_distribution_map():
    """Inicializa el mapa de distribuciones (evita importación circular)."""
    from model.distributions import DISTRIBUTION_1, DISTRIBUTION_2
    DISTRIBUTION_MAP["f(x)=2x, g(x)=1"] = DISTRIBUTION_1
    DISTRIBUTION_MAP["f(x)=3x², g(x)=1"] = DISTRIBUTION_2

_init_distribution_map()