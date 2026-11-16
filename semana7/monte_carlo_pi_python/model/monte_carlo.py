"""Modulo principal del experimento Monte Carlo para estimar pi."""
import random
import time
import math
from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class ResultadoExperimento:
    """Almacena los resultados de una ejecucion del experimento."""
    n_puntos: int
    pi_estimado: float
    error_absoluto: float
    tiempo_ejecucion: float
    puntos_dentro: int


class MonteCarloPi:
    """
    Implementa el metodo de Monte Carlo para estimar pi.
    
    La idea: generamos puntos aleatorios en un cuadrado de lado 2 (centrado en el origen)
    y contamos cuantos caen dentro del circulo unitario inscrito.
    La razon (puntos_dentro / total_puntos) ~ pi/4, asi que pi ~ 4 * (puntos_dentro / total_puntos).
    """
    
    def __init__(self, semilla: int = None):
        """
        Inicializa el generador de numeros aleatorios.
        
        Args:
            semilla: Semilla para reproducibilidad. Si es None, usa aleatoriedad del sistema.
        """
        self.generador = random.Random(semilla)
        self.PI_REAL = math.pi
    
    def generar_punto(self) -> Tuple[float, float]:
        """
        Genera un punto aleatorio uniforme en el cuadrado [-1, 1] x [-1, 1].
        
        Returns:
            Tupla (x, y) con las coordenadas del punto.
        """
        x = self.generador.uniform(-1.0, 1.0)
        y = self.generador.uniform(-1.0, 1.0)
        return x, y
    
    def esta_dentro_circulo(self, x: float, y: float) -> bool:
        """
        Verifica si un punto esta dentro del circulo unitario.
        
        Args:
            x: Coordenada x.
            y: Coordenada y.
            
        Returns:
            True si x² + y² <= 1, False en caso contrario.
        """
        return x * x + y * y <= 1.0
    
    def ejecutar_experimento(self, n_puntos: int) -> ResultadoExperimento:
        """
        Ejecuta el experimento Monte Carlo con n puntos.
        
        Args:
            n_puntos: Numero de puntos aleatorios a generar.
            
        Returns:
            ResultadoExperimento con los datos de la simulacion.
        """
        inicio = time.perf_counter()
        puntos_dentro = 0
        
        for _ in range(n_puntos):
            x, y = self.generar_punto()
            if self.esta_dentro_circulo(x, y):
                puntos_dentro += 1
        
        fin = time.perf_counter()
        tiempo = fin - inicio
        
        pi_estimado = 4.0 * puntos_dentro / n_puntos
        error_absoluto = abs(pi_estimado - self.PI_REAL)
        
        return ResultadoExperimento(
            n_puntos=n_puntos,
            pi_estimado=pi_estimado,
            error_absoluto=error_absoluto,
            tiempo_ejecucion=tiempo,
            puntos_dentro=puntos_dentro
        )
    
    def ejecutar_multiple(self, tamanos_muestra: List[int]) -> List[ResultadoExperimento]:
        """
        Ejecuta el experimento para multiples tamanos de muestra.
        
        Args:
            tamanos_muestra: Lista de tamanos de muestra a probar.
            
        Returns:
            Lista de ResultadoExperimento, uno por cada tamano.
        """
        resultados = []
        for n in tamanos_muestra:
            resultado = self.ejecutar_experimento(n)
            resultados.append(resultado)
        return resultados


def crear_experimento(semilla: int = None) -> MonteCarloPi:
    """Factory para crear una instancia de MonteCarloPi."""
    return MonteCarloPi(semilla)