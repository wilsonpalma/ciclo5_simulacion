"""Paquete del modelo - Lógica de simulación Monte Carlo."""
from .monte_carlo import MonteCarloPi
from .statistics import calcular_error_absoluto, formatear_tiempo

__all__ = ["MonteCarloPi", "calcular_error_absoluto", "formatear_tiempo"]