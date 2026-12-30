"""
Modelo Determinista de Crecimiento Poblacional (Exponencial).

Ecuación: P(t) = P0 * e^(r * t)

No utiliza aleatoriedad. El crecimiento es continuo y predecible.
"""
import numpy as np
from .base_model import BaseModel, SimulationResult


class DeterministicModel(BaseModel):
    """
    Modelo determinista de crecimiento exponencial.
    
    Parámetros:
        P0: Población inicial
        r: Tasa de crecimiento
        time: Tiempo total de simulación
        num_points: Número de puntos de tiempo (opcional, default=100)
    """
    
    def __init__(self):
        super().__init__("Determinista (Exponencial)")
    
    def simulate(self, **params) -> SimulationResult:
        self._validate_params(params, ["P0", "r", "time"])
        
        P0 = params["P0"]
        r = params["r"]
        time_total = params["time"]
        num_points = params.get("num_points", 100)
        
        # Vector de tiempo desde 0 hasta time_total
        time = np.linspace(0, time_total, num_points)
        
        # Ecuación exponencial: P(t) = P0 * e^(r * t)
        population = P0 * np.exp(r * time)
        
        return SimulationResult(
            time=time,
            population=population,
            model_name=self.name,
            parameters=params.copy()
        )