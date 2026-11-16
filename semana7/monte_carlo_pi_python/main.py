#!/usr/bin/env python3
"""
Punto de entrada principal - Simulacion Monte Carlo para estimar pi.

Este programa implementa el metodo de Monte Carlo para aproximar el valor de pi
generando puntos aleatorios en un cuadrado y contando cuantos caen dentro
del circulo inscrito.

Uso:
    python main.py                    # Ejecucion normal con semilla aleatoria
    python main.py --semilla 42       # Ejecucion reproducible con semilla 42
    python main.py --tamanos 1000 10000 100000  # Personalizar tamaños
    python main.py --ayuda            # Mostrar ayuda

Arquitectura: Modelo-Vista-Controlador (MVC)
- model/: Logica de simulacion y estadisticas
- view/: Interfaz de usuario (consola)
- controller/: Orquesta el flujo del programa
"""
import argparse
import sys
import os

# Agregar el directorio actual al path para imports relativos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from controller.simulation_controller import ControladorSimulacion


def parsear_argumentos():
    """Configura y parsea los argumentos de linea de comandos."""
    parser = argparse.ArgumentParser(
        description="Simulacion Monte Carlo para estimar pi",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python main.py
  python main.py --semilla 12345
  python main.py --tamanos 1000 10000 100000
        """
    )
    parser.add_argument(
        "--semilla", "-s",
        type=int,
        default=None,
        help="Semilla para reproducibilidad (por defecto: aleatoria)"
    )
    parser.add_argument(
        "--tamanos", "-n",
        type=int,
        nargs="+",
        default=[1000, 10000, 100000, 1000000],
        help="Tamanos de muestra a probar (por defecto: 1000 10000 100000 1000000)"
    )
    parser.add_argument(
        "--version", "-v",
        action="version",
        version="Monte Carlo Pi Estimator 1.0"
    )
    return parser.parse_args()


def main():
    """Funcion principal."""
    args = parsear_argumentos()
    
    # Validar tamanos de muestra
    if any(n <= 0 for n in args.tamanos):
        print("Error: Los tamanos de muestra deben ser positivos", file=sys.stderr)
        return 1
    
    # Crear y ejecutar controlador
    controlador = ControladorSimulacion(
        semilla=args.semilla,
        tamanos_muestra=args.tamanos
    )
    
    try:
        controlador.ejecutar_completo()
        return 0
    except KeyboardInterrupt:
        print("\n\nEjecucion interrumpida por el usuario.")
        return 130
    except Exception as e:
        print(f"\nError inesperado: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())