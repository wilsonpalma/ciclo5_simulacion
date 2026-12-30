#!/usr/bin/env python3
"""
Punto de entrada principal para la simulación de comparación de modelos.

Este script ejecuta los cuatro modelos de crecimiento poblacional:
1. Determinista (Exponencial)
2. Discreto
3. Estocástico (con ruido gaussiano)
4. Continuo (Método de Euler)

Y genera una gráfica comparativa.

Uso:
    python main.py

Autor: Estudiante UNL - Simulación Ciclo 5
Fecha: 2026
"""

from controller import SimulationController
from data import SAMPLE_POPULATION_DATA


def print_banner():
    """Imprime el banner de inicio."""
    print("=" * 70)
    print("  PRÁCTICA 02 - COMPARACIÓN DE MODELOS DE SIMULACIÓN")
    print("  Crecimiento Poblacional: Determinista, Discreto, Estocástico, Continuo")
    print("  UNL - Ingeniería en Computación - Ciclo 5")
    print("=" * 70)


def print_parameters(params: dict):
    """Imprime los parámetros de simulación de forma legible."""
    print("\nPARÁMETROS DE SIMULACIÓN:")
    print("-" * 40)
    for key, value in params.items():
        print(f"  {key}: {value}")
    print("-" * 40)


def run_simulation():
    """Ejecuta la simulación completa."""
    controller = SimulationController()
    
    # Parámetros de simulación (basados en los datos del enunciado)
    params = {
        "P0": SAMPLE_POPULATION_DATA[0],      # Población inicial
        "r": 0.095,                           # Tasa de crecimiento estimada
        "time": 6,                            # Tiempo total (6 períodos)
        "sigma": 50,                          # Nivel de ruido para modelo estocástico
        "dt": 0.1,                            # Paso de tiempo para Euler
        "seed": 42,                           # Semilla para reproducibilidad
        "num_points": 100                     # Puntos para modelo determinista
    }
    
    print_parameters(params)
    
    # Ejecutar todos los modelos
    print("\nEJECUTANDO MODELOS...")
    print("-" * 40)
    results = controller.run_all_models(**params)
    
    if not results:
        print("ERROR: No se pudieron ejecutar los modelos.")
        return
    
    # Generar gráfica comparativa
    print("\nGENERANDO GRÁFICA COMPARATIVA...")
    print("-" * 40)
    controller.plot_comparison(
        results,
        title="Práctica 02: Comparación de Modelos de Crecimiento Poblacional\n(Determinista, Discreto, Estocástico, Continuo - Método Euler)",
        save_path="resultados_comparacion_modelos.png"
    )
    
    # Mostrar resumen numérico
    print("\n" + "=" * 70)
    print("RESUMEN NUMÉRICO DE RESULTADOS")
    print("=" * 70)
    print(f"{'Modelo':<25} {'Población Final':>15} {'Parámetros Clave'}")
    print("-" * 70)
    for result in results:
        key_params = ", ".join([f"{k}={v}" for k, v in result.parameters.items() 
                               if k in ['P0', 'r', 'sigma', 'dt']])
        print(f"{result.model_name:<25} {result.population[-1]:>15.2f}  {key_params}")
    
    print("\n[OK] Simulacion completada exitosamente.")
    print("[OK] Grafica guardada como 'resultados_comparacion_modelos.png'")


def run_interactive():
    """Modo interactivo para probar diferentes parámetros."""
    controller = SimulationController()
    
    print("\nMODO INTERACTIVO")
    print("Ingrese parámetros (Enter para valores por defecto):")
    
    try:
        P0 = float(input(f"P0 (población inicial) [{SAMPLE_POPULATION_DATA[0]}]: ") or SAMPLE_POPULATION_DATA[0])
        r = float(input("r (tasa de crecimiento) [0.095]: ") or "0.095")
        time = float(input("time (tiempo total) [6]: ") or "6")
        sigma = float(input("sigma (ruido estocástico) [50]: ") or "50")
        dt = float(input("dt (paso Euler) [0.1]: ") or "0.1")
        seed = int(input("seed (semilla aleatoria) [42]: ") or "42")
    except ValueError:
        print("Valores inválidos, usando parámetros por defecto.")
        P0, r, time, sigma, dt, seed = SAMPLE_POPULATION_DATA[0], 0.095, 6, 50, 0.1, 42
    
    params = {
        "P0": P0, "r": r, "time": time, 
        "sigma": sigma, "dt": dt, "seed": seed, "num_points": 100
    }
    
    print_parameters(params)
    results = controller.run_all_models(**params)
    controller.plot_comparison(results)


if __name__ == "__main__":
    print_banner()
    
    # Verificar si se pasa argumento para modo interactivo
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        run_interactive()
    else:
        run_simulation()