"""
Modelo Discreto de Crecimiento Poblacional.

La población cambia en intervalos de tiempo definidos (pasos discretos).
Ecuación: P_{n+1} = P_n + r * P_n = P_n * (1 + r)
"""
import numpy as np
from .base_model import BaseModel, SimulationResult


class DiscreteModel(BaseModel):
    """
    Modelo discreto de crecimiento poblacional.
    
    Parámetros:
        P0: Población inicial
        r: Tasa de crecimiento por período
        time: Número de períodos (entero)
    """
    
    def __init__(self):
        super().__init__("Discreto")
    
    def simulate(self, **params) -> SimulationResult:
        self._validate_params(params, ["P0", "r", "time"])
        
        P0 = params["P0"]
        r = params["r"]
        time_periods = int(params["time"])
        
        # Lista para almacenar la población en cada período
        population = [P0]
        
        # Simulación paso a paso en tiempo discreto
        for period in range(1, time_periods + 1):
            current_pop = population[-1]
            increment = r * current_pop
            new_pop = current_pop + increment
            population.append(new_pop)
        
        # Vector de tiempo (períodos 0, 1, 2, ..., time_periods)
        time = np.arange(0, time_periods + 1)
        population = np.array(population)
        
        return SimulationResult(
            time=time,
            population=population,
            model_name=self.name,
            parameters=params.copy()
        )