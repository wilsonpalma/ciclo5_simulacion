#!/usr/bin/env python3
"""
Punto de entrada principal para la simulación del método de aceptación-rechazo de Von Neumann.

Arquitectura MVC:
- model/: Lógica de negocio, distribuciones y algoritmo
- view/: Visualizaciones (Matplotlib) e interfaz gráfica (Streamlit)
- controller/: Orquestación, CLI y exportación

Uso:
    python main.py                    # Ejecuta simulación completa (CLI)
    python main.py --gui              # Lanza interfaz gráfica Streamlit
    python main.py --help             # Muestra ayuda
"""

import argparse
import sys
from pathlib import Path

# Añadir directorio actual al path para imports relativos
ROOT_DIR = Path(__file__).parent
sys.path.insert(0, str(ROOT_DIR))

from model.distributions import DISTRIBUTION_1, DISTRIBUTION_2, ALL_DISTRIBUTIONS
from controller.simulation_controller import (
    SimulationController,
    run_cli_simulation,
)


def print_banner():
    """Imprime banner de bienvenida."""
    print("""
======================================================================
           METODO DE ACEPTACION-RECHAZO DE VON NEUMANN
                    Simulacion - Semana 9 (APE 009)

  Distribucion 1: f(x) = 2x,  g(x) = 1,  M = 2,  ET = 50%
  Distribucion 2: f(x) = 3x^2, g(x) = 1,  M = 3,  ET = 33.33%
======================================================================
""")


def run_cli_mode(args):
    """Ejecuta en modo línea de comandos."""
    print_banner()

    # Determinar qué distribución(es) usar
    if args.distribution == "both":
        distributions = ALL_DISTRIBUTIONS
        dist_names = ["1", "2"]
    elif args.distribution == "2":
        distributions = [DISTRIBUTION_2]
        dist_names = ["2"]
    else:
        distributions = [DISTRIBUTION_1]
        dist_names = ["1"]

    all_results = {}

    for dist, name in zip(distributions, dist_names):
        print(f"\n{'>>>' * 10} DISTRIBUCION {name} {'<<<' * 10}")

        controller = SimulationController(
            distribution=dist,
            candidate_counts=args.n_values,
            seed=args.seed,
            output_dir=args.output,
        )

        controller.run_simulations()

        if not args.no_plots:
            controller.save_plots()

        if not args.no_export:
            controller.export_csv()
            controller.export_json()

        all_results[name] = controller.summary

    # Comparación final si se ejecutaron ambas
    if len(distributions) > 1:
        print("\n" + "=" * 70)
        print("COMPARACIÓN FINAL ENTRE DISTRIBUCIONES")
        print("=" * 70)
        for name, summary in all_results.items():
            dist_label = "f(x)=2x" if name == "1" else "f(x)=3x²"
            print(f"  {dist_label}: Ef. Teórica={summary['theoretical_efficiency']:.2f}% | "
                  f"Ef. Exp. Promedio={summary['mean_experimental_efficiency']:.2f}% | "
                  f"Desv.Std={summary['std_experimental_efficiency']:.2f}%")

    print(f"\n[OK] Simulacion completada. Resultados en: {args.output}/")
    return 0


def run_gui_mode(args):
    """Lanza la interfaz gráfica Streamlit."""
    import subprocess

    gui_path = ROOT_DIR / "view" / "gui.py"

    print_banner()
    print(">>> Iniciando interfaz grafica (Streamlit)...")
    print(f"   Archivo: {gui_path}")
    print("   Se abrirá en tu navegador por defecto.")
    print("   Presiona Ctrl+C para detener.\n")

    try:
        # Ejecutar streamlit
        cmd = [sys.executable, "-m", "streamlit", "run", str(gui_path)]
        if args.port:
            cmd.extend(["--server.port", str(args.port)])
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n👋 Interfaz gráfica detenida por el usuario.")
    except FileNotFoundError:
        print("[ERROR] Streamlit no esta instalado.")
        print("   Ejecuta: pip install -r requirements.txt")
        return 1
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Error al ejecutar Streamlit: {e}")
        return 1

    return 0


def parse_n_values(values_str: str) -> list[int]:
    """Parsea string de valores N separados por comas."""
    try:
        return [int(v.strip()) for v in values_str.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError("Los valores N deben ser enteros separados por comas (ej: 1000,5000,10000)")


def main():
    """Función principal con parsing de argumentos."""
    parser = argparse.ArgumentParser(
        description="Simulación del método de aceptación-rechazo de Von Neumann (Semana 9)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python main.py                           # CLI con valores por defecto
  python main.py --distribution both       # Ambas distribuciones
  python main.py -n 1000,5000,10000        # Valores N personalizados
  python main.py --seed 123                # Semilla específica
  python main.py --gui                     # Interfaz gráfica Streamlit
  python main.py --gui --port 8501         # GUI en puerto específico
  python main.py --no-plots --no-export    # Solo consola, sin archivos
        """
    )

    # Modo de ejecución
    parser.add_argument(
        "--gui",
        action="store_true",
        help="Lanza la interfaz gráfica Streamlit (recomendado para exposición)"
    )

    # Parámetros de simulación
    parser.add_argument(
        "-d", "--distribution",
        choices=["1", "2", "both"],
        default="1",
        help="Distribución a simular: 1=f(x)=2x, 2=f(x)=3x², both=ambas (default: 1)"
    )

    parser.add_argument(
        "-n", "--n-values",
        type=parse_n_values,
        default=[1000, 5000, 10000],
        help="Valores de N separados por comas (default: 1000,5000,10000)"
    )

    parser.add_argument(
        "-s", "--seed",
        type=int,
        default=42,
        help="Semilla para reproducibilidad (default: 42)"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default="output",
        help="Directorio de salida para gráficas y datos (default: output)"
    )

    # Opciones de salida
    parser.add_argument(
        "--no-plots",
        action="store_true",
        help="No generar ni guardar gráficas"
    )

    parser.add_argument(
        "--no-export",
        action="store_true",
        help="No exportar CSV/JSON"
    )

    # Opciones GUI
    parser.add_argument(
        "--port",
        type=int,
        default=8501,
        help="Puerto para Streamlit (default: 8501)"
    )

    args = parser.parse_args()

    # Validar valores N
    for n in args.n_values:
        if n < 1:
            print("[ERROR] Los valores de N deben ser positivos.")
            return 1

    # Ejecutar modo correspondiente
    if args.gui:
        return run_gui_mode(args)
    else:
        return run_cli_mode(args)


if __name__ == "__main__":
    sys.exit(main())