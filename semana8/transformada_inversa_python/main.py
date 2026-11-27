#!/usr/bin/env python3
"""
Main entry point for the Inverse Transform Method simulation.
APE 008 - Generación de variables aleatorias mediante el método de Transformada Inversa.

This script demonstrates the Inverse Transform Method for generating
exponential random variables from uniform random variables.

Usage:
    python main.py                    # Run full simulation with default parameters
    python main.py --single 0.5       # Run single lambda simulation
    python main.py --help             # Show help message

Architecture: MVC (Model-View-Controller)
- model/: Data structures and mathematical logic
- view/: Console output and visualizations
- controller/: Workflow orchestration
"""

import argparse
import sys
from controller.simulation_controller import SimulationController, main as run_default


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="APE 008 - Transformada Inversa para variables aleatorias exponenciales",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python main.py                    # Simulación completa (lambda=0.5, 1.0, 2.0)
  python main.py --single 1.0       # Solo lambda=1.0
  python main.py --size 5000 --seed 123  # Parámetros personalizados
  python main.py --show-plots       # Mostrar gráficos interactivamente
        """
    )
    parser.add_argument(
        '--single', '-s',
        type=float,
        metavar='LAMBDA',
        help='Ejecutar simulación para un solo valor de lambda'
    )
    parser.add_argument(
        '--lambdas', '-l',
        type=float,
        nargs='+',
        default=[0.5, 1.0, 2.0],
        metavar='LAMBDA',
        help='Lista de valores lambda para comparar (default: 0.5 1.0 2.0)'
    )
    parser.add_argument(
        '--size', '-n',
        type=int,
        default=10000,
        metavar='N',
        help='Tamaño de la muestra (default: 10000)'
    )
    parser.add_argument(
        '--seed',
        type=int,
        default=42,
        metavar='SEED',
        help='Semilla aleatoria para reproducibilidad (default: 42)'
    )
    parser.add_argument(
        '--output', '-o',
        type=str,
        default='output',
        metavar='DIR',
        help='Directorio de salida para gráficos (default: output)'
    )
    parser.add_argument(
        '--show-plots',
        action='store_true',
        help='Mostrar gráficos interactivamente (bloquea ejecución)'
    )
    return parser.parse_args()


def main():
    """Main entry point."""
    args = parse_arguments()

    # Validate arguments
    if args.size <= 0:
        print("Error: El tamaño de muestra debe ser positivo")
        sys.exit(1)

    if args.single is not None and args.single <= 0:
        print("Error: Lambda debe ser mayor que 0")
        sys.exit(1)

    for lam in args.lambdas:
        if lam <= 0:
            print(f"Error: Lambda {lam} debe ser mayor que 0")
            sys.exit(1)

    # Create controller
    controller = SimulationController(
        sample_size=args.size,
        seed=args.seed,
        output_dir=args.output
    )

    # Run simulation
    try:
        if args.single is not None:
            controller.run_single_lambda(
                lambda_param=args.single,
                show_plots=args.show_plots
            )
        else:
            controller.run_full_simulation(
                lambdas=args.lambdas,
                show_plots=args.show_plots
            )
    except KeyboardInterrupt:
        print("\n\nSimulación interrumpida por el usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError durante la simulación: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()