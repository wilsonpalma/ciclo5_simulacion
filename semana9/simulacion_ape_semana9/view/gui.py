"""
Interfaz gráfica simple con Streamlit para el método de aceptación-rechazo.

Streamlit es ideal para presentaciones académicas: web-based, interactivo, y fácil de entender.
Ejecutar con: streamlit run view/gui.py  (desde la raíz del proyecto)
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sys
from pathlib import Path

# Añadir la raíz del proyecto al path para imports
ROOT_DIR = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from model.distributions import DISTRIBUTION_1, DISTRIBUTION_2, DistributionPair
from model.acceptance_rejection import (
    run_acceptance_rejection,
    run_multiple_simulations,
    calculate_summary_statistics,
    AcceptanceRejectionResult,
)
from view.visualization import (
    plot_target_vs_proposed,
    plot_accepted_rejected_scatter,
    plot_histogram_vs_theoretical,
    plot_efficiency_comparison,
    create_comprehensive_figure,
)


# Configuración de página
st.set_page_config(
    page_title="Aceptación-Rechazo Von Neumann - Simulación Semana 9",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Estilos CSS personalizados
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2E86AB;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #5D6D7E;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #2E86AB 0%, #A23B72 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .info-box {
        background-color: #EBF5FB;
        border-left: 5px solid #2E86AB;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


def render_header():
    """Renderiza el encabezado principal."""
    st.markdown('<div class="main-header">🎲 Método de Aceptación-Rechazo de Von Neumann</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Simulación - Semana 9 | Generación de Variables Aleatorias</div>', unsafe_allow_html=True)

    with st.expander("📖 Fundamento Teórico (clic para expandir)", expanded=False):
        st.markdown("""
        **Método de Aceptación-Rechazo de Von Neumann**

        Permite generar variables aleatorias con una distribución objetivo $f(x)$ difícil de muestrear directamente,
        usando una distribución propuesta $g(x)$ fácil de muestrear (usualmente uniforme).

        **Algoritmo:**
        1. Generar $X \\sim g(x)$ y $U \\sim \\text{Uniform}(0,1)$
        2. Calcular $R = \\frac{f(X)}{M \\cdot g(X)}$ donde $M = \\max\\frac{f(x)}{g(x)}$
        3. Si $U \\leq R$: **aceptar** $X$ | Si $U > R$: **rechazar** $X$

        **Eficiencia teórica:** $E_T = \\frac{1}{M} \\times 100\\%$

        **Distribuciones de la práctica:**
        - **Distribución 1:** $f(x) = 2x$, $g(x) = 1$, $M = 2$, $E_T = 50\\%$
        - **Distribución 2 (complementaria):** $f(x) = 3x^2$, $g(x) = 1$, $M = 3$, $E_T = 33.33\\%$
        """)


def render_sidebar() -> tuple[DistributionPair, list[int], int | None]:
    """Renderiza la barra lateral de configuración y retorna parámetros."""
    st.sidebar.header("⚙️ Configuración")

    # Selección de distribución
    dist_option = st.sidebar.selectbox(
        "Distribución objetivo",
        options=["f(x) = 2x, g(x) = 1 (Principal)", "f(x) = 3x², g(x) = 1 (Complementaria)"],
        index=0,
        help="Selecciona la distribución a simular"
    )

    distribution = DISTRIBUTION_1 if "2x" in dist_option else DISTRIBUTION_2

    st.sidebar.markdown("---")
    st.sidebar.subheader("Parámetros de la Distribución")
    st.sidebar.latex(f"f(x) = {distribution.name.split(',')[0].strip()}")
    st.sidebar.latex(f"g(x) = {distribution.name.split(',')[1].strip()}")
    st.sidebar.latex(f"M = {distribution.m_constant}")
    st.sidebar.latex(f"E_T = {distribution.theoretical_efficiency:.2f}\\%")

    st.sidebar.markdown("---")
    st.sidebar.subheader("Tamaños de Muestra (N)")

    # Configuración de N values
    use_custom_n = st.sidebar.checkbox("Usar valores personalizados de N", value=False)

    if use_custom_n:
        n1 = st.sidebar.number_input("N₁", min_value=100, max_value=100000, value=1000, step=100)
        n2 = st.sidebar.number_input("N₂", min_value=100, max_value=100000, value=5000, step=100)
        n3 = st.sidebar.number_input("N₃", min_value=100, max_value=100000, value=10000, step=100)
        n_values = sorted([n1, n2, n3])
    else:
        n_values = [1000, 5000, 10000]
        st.sidebar.info("Valores por defecto: N = 1000, 5000, 10000")

    st.sidebar.markdown("---")
    seed = st.sidebar.number_input("Semilla (opcional)", min_value=0, max_value=2**32-1, value=42, help="Para reproducibilidad")
    use_seed = st.sidebar.checkbox("Usar semilla fija", value=True)

    return distribution, n_values, seed if use_seed else None


def render_metrics_row(results: list[AcceptanceRejectionResult]):
    """Renderiza una fila de métricas clave."""
    cols = st.columns(len(results) + 1)

    with cols[0]:
        st.markdown(f"""
        <div class="metric-card">
            <h4>Teórica</h4>
            <h2>{results[0].theoretical_efficiency:.2f}%</h2>
            <small>Eficiencia esperada</small>
        </div>
        """, unsafe_allow_html=True)

    for i, result in enumerate(results):
        with cols[i + 1]:
            diff = result.experimental_efficiency - result.theoretical_efficiency
            color = "#27AE60" if abs(diff) < 2 else "#F39C12" if abs(diff) < 5 else "#E74C3C"
            st.markdown(f"""
            <div class="metric-card" style="background: linear-gradient(135deg, {color} 0%, {color}CC 100%);">
                <h4>N = {result.n_candidates:,}</h4>
                <h2>{result.experimental_efficiency:.2f}%</h2>
                <small>Diff: {diff:+.2f}%</small>
            </div>
            """, unsafe_allow_html=True)


def render_results_table(results: list[AcceptanceRejectionResult]):
    """Renderiza tabla de resultados."""
    st.subheader("📊 Tabla de Resultados")

    df_data = []
    for r in results:
        df_data.append({
            "Distribución": r.distribution_name,
            "N": f"{r.n_candidates:,}",
            "M": r.m_constant,
            "Aceptados": f"{r.accepted_count:,}",
            "Rechazados": f"{r.rejected_count:,}",
            "Ef. Teórica (%)": f"{r.theoretical_efficiency:.2f}",
            "Ef. Experimental (%)": f"{r.experimental_efficiency:.2f}",
            "Diferencia (%)": f"{r.experimental_efficiency - r.theoretical_efficiency:+.2f}",
        })

    df = pd.DataFrame(df_data)
    st.dataframe(df, use_container_width=True, hide_index=True)


def render_plots(results: list[AcceptanceRejectionResult], distribution: DistributionPair):
    """Renderiza todas las gráficas en pestañas."""
    st.subheader("📈 Visualizaciones")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📐 Distribuciones",
        "🎯 Criterio (Scatter)",
        "📊 Histograma vs Teórica",
        "📈 Eficiencia vs N",
        "🔍 Vista Completa"
    ])

    last_result = results[-1]

    with tab1:
        st.markdown("**Distribución objetivo $f(x)$, propuesta $g(x)$ y sobre $M\\cdot g(x)$**")
        fig = plot_target_vs_proposed(distribution)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with tab2:
        st.markdown(f"**Plano (X, U) - Región de aceptación $U \\leq R(x)$ | N = {last_result.n_candidates:,}**")
        fig = plot_accepted_rejected_scatter(last_result)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with tab3:
        st.markdown(f"**Validación: Muestras aceptadas siguen $f(x)$ | N = {last_result.n_candidates:,}**")
        fig = plot_histogram_vs_theoretical(last_result)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with tab4:
        st.markdown("**Convergencia de la eficiencia experimental a la teórica**")
        fig = plot_efficiency_comparison(results)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with tab5:
        st.markdown("**Figura completa 2×2 con todos los análisis**")
        fig = create_comprehensive_figure(results, distribution)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)


def render_educational_section(distribution: DistributionPair):
    """Sección educativa con preguntas de control de la guía."""
    with st.expander("❓ Preguntas de Control (Guía Semana 9)", expanded=False):
        questions = [
            ("¿Cuál es el fundamento matemático del método de aceptación-rechazo de Von Neumann?",
             "Se basa en el teorema de que si se genera un punto (X, U) uniformemente bajo la curva M·g(x), "
             "los puntos que caen bajo f(x) se distribuyen según f(x). La proporción de área es 1/M."),
            ("¿Por qué es necesario utilizar una constante M para aplicar este método?",
             "M garantiza que M·g(x) ≥ f(x) para todo x en el dominio. Sin M, la curva propuesta no envolvería "
             "a la objetivo y el criterio U ≤ f(X)/(M·g(X)) no sería válido (R podría ser > 1)."),
            ("¿Qué representa la variable aleatoria uniforme U en el algoritmo?",
             "U ~ Uniform(0,1) representa la coordenada vertical del punto aleatorio. Decide si el punto (X, U) "
             "cae bajo f(x) (aceptar) o entre f(x) y M·g(x) (rechazar)."),
            ("¿Por qué algunos candidatos generados son rechazados?",
             "Los candidatos X generados desde g(x) que caen en la región entre f(x) y M·g(x) no siguen la "
             "distribución objetivo. Se rechazan para corregir el sesgo de la propuesta g(x)."),
            ("¿Qué relación existe entre la constante M y la eficiencia del algoritmo?",
             "Eficiencia teórica = 1/M × 100%. A mayor M, menor eficiencia (más rechazos). Mide qué tan bien "
             "g(x) aproxima a f(x)."),
            ("¿Qué consecuencias tiene seleccionar una distribución propuesta muy diferente de la objetivo?",
             "Aumenta M drásticamente, reduciendo la eficiencia. Muchos candidatos se rechazan, "
             "haciendo el algoritmo computacionalmente costoso."),
            ("¿Qué sucede con la precisión de los resultados cuando se incrementa el número de muestras?",
             "Por la Ley de los Grandes Números, la eficiencia experimental converge a la teórica y el "
             "histograma se aproxima a f(x). La varianza de los estimadores disminuye como 1/√N."),
            ("¿En qué situaciones resulta conveniente utilizar aceptación-rechazo en lugar del método de la transformada inversa?",
             "Cuando la CDF de f(x) no tiene forma cerrada o su inversa es difícil/imposible de calcular "
             "analíticamente. Aceptación-rechazo solo requiere evaluar f(x) y g(x)."),
        ]

        for i, (q, a) in enumerate(questions, 1):
            st.markdown(f"**{i}. {q}**")
            st.markdown(f"> {a}")
            st.markdown("---")


def run_streamlit_app():
    """Función principal de la aplicación Streamlit."""
    render_header()
    distribution, n_values, seed = render_sidebar()

    # Botón de ejecución
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        run_button = st.button("🚀 Ejecutar Simulación", type="primary", use_container_width=True)

    if not run_button:
        st.info("👈 Configura los parámetros en la barra lateral y haz clic en **Ejecutar Simulación**")
        render_educational_section(distribution)
        return

    # Ejecutar simulaciones
    with st.spinner("Ejecutando simulaciones..."):
        results = run_multiple_simulations(distribution, n_values, seed)

    # Mostrar resultados
    st.success("✅ Simulaciones completadas")

    render_metrics_row(results)
    st.markdown("---")
    render_results_table(results)
    st.markdown("---")
    render_plots(results, distribution)
    st.markdown("---")
    render_educational_section(distribution)

    # Resumen estadístico
    with st.expander("📋 Resumen Estadístico Detallado", expanded=False):
        summary = calculate_summary_statistics(results)
        st.json(summary)

    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #888;'>"
        "Simulación - Semana 9 | Método de Aceptación-Rechazo de Von Neumann | "
        "Desarrollado con arquitectura MVC en Python"
        "</div>",
        unsafe_allow_html=True,
    )


# Punto de entrada para ejecución directa
if __name__ == "__main__":
    run_streamlit_app()