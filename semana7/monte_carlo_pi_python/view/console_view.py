"""Vista de consola - Salida por terminal."""
from typing import List
from model.monte_carlo import ResultadoExperimento
from model.statistics import imprimir_tabla_resultados, formatear_numero


class VistaConsola:
    """Maneja toda la salida por consola del programa."""
    
    def __init__(self):
        self.ancho = 70
    
    def mostrar_bienvenida(self):
        """Muestra el mensaje de bienvenida."""
        print("=" * self.ancho)
        print("  SIMULACION MONTE CARLO - ESTIMACION DE pi")
        print("  Practica 07 - Simulacion (Ciclo 5)")
        print("=" * self.ancho)
        print()
    
    def mostrar_configuracion(self, tamanos: List[int], semilla: int = None):
        """Muestra la configuracion del experimento."""
        print("Configuracion del experimento:")
        print(f"  Tamanos de muestra: {', '.join(formatear_numero(n) for n in tamanos)}")
        if semilla is not None:
            print(f"  Semilla: {semilla} (resultados reproducibles)")
        else:
            print("  Semilla: Aleatoria (resultados diferentes cada ejecucion)")
        print()
    
    def mostrar_progreso(self, actual: int, total: int, n_puntos: int):
        """Muestra progreso de ejecucion."""
        print(f"  [{actual}/{total}] Ejecutando con N = {formatear_numero(n_puntos)}...", end=" ")
    
    def mostrar_resultado_individual(self, resultado: ResultadoExperimento):
        """Muestra el resultado de una ejecucion individual."""
        from model.statistics import formatear_tiempo
        print(f"pi ~ {resultado.pi_estimado:.6f} | "
              f"Error = {resultado.error_absoluto:.6f} | "
              f"Tiempo = {formatear_tiempo(resultado.tiempo_ejecucion)}")
    
    def mostrar_tabla_resultados(self, resultados: List[ResultadoExperimento]):
        """Muestra la tabla completa de resultados."""
        print()
        print("RESULTADOS FINALES")
        print("-" * self.ancho)
        print(imprimir_tabla_resultados(resultados))
        print()
    
    def mostrar_analisis(self, analisis: dict):
        """Muestra el analisis de convergencia."""
        print("ANALISIS DE CONVERGENCIA")
        print("-" * self.ancho)
        mejor = analisis.get("mejor_aproximacion")
        if mejor:
            print(f"  Mejor aproximacion: N = {formatear_numero(mejor.n_puntos)}")
            print(f"  pi ~ {mejor.pi_estimado:.6f} (error = {mejor.error_absoluto:.6f})")
        
        if analisis.get("error_disminuye_monotonamente"):
            print("  El error disminuye monotonamente al aumentar N (ok)")
        else:
            print("  El error NO disminuye monotonamente (comportamiento estocastico)")
        print()
    
    def mostrar_preguntas_control(self):
        """Muestra las preguntas de control de la guia."""
        print("PREGUNTAS DE CONTROL")
        print("-" * self.ancho)
        preguntas = [
            "1. Que es Monte Carlo?",
            "2. Por que el error disminuye al aumentar las muestras?",
            "3. Que relacion existe entre precision y costo computacional?",
            "4. Que diferencias se observaron entre Python y Java?",
            "5. En que otros problemas puede utilizarse Monte Carlo?"
        ]
        for p in preguntas:
            print(f"  {p}")
        print()
    
    def mostrar_despedida(self):
        """Muestra mensaje de despedida."""
        print("=" * self.ancho)
        print("  Simulacion completada.")
        print("=" * self.ancho)