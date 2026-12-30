"""
Modelo Estocástico de Crecimiento Poblacional.

Incorpora una variable aleatoria (ruido) siguiendo una distribución normal.
Ecuación: P_{n+1} = P_n + r * P_n + ruido, donde ruido ~ N(0, sigma)
"""
import numpy as np
from .base_model import BaseModel, SimulationResult


class StochasticModel(BaseModel):
    """
    Modelo estocástico de crecimiento poblacional con ruido gaussiano.
    
    Parámetros:
        P0: Población inicial
        r: Tasa de crecimiento por período
        sigma: Nivel de aleatoriedad (desviación estándar del ruido)
        time: Número de períodos (entero)
        seed: Semilla para reproducibilidad (opcional)
    """
    
    def __init__(self):
        super().__init__("Estocástico")
    
    def simulate(self, **params) -> SimulationResult:
        self._validate_params(params, ["P0", "r", "sigma", "time"])
        
        P0 = params["P0"]
        r = params["r"]
        sigma = params["sigma"]
        time_periods = int(params["time"])
        seed = params.get("seed", None)
        
        # Establecer semilla si se proporciona para reproducibilidad
        if seed is not None:
            np.random.seed(seed)
        
        population = [P0]
        
        for period in range(1, time_periods + 1):
            current_pop = population[-1]
            
            # Generar ruido aleatorio de distribución normal N(0, sigma)
            noise = np.random.normal(0, sigma)
            
            # Nueva población = actual + crecimiento determinista + ruido
            new_pop = current_pop + (r * current_pop) + noise
            
            # La población no puede ser negativa
            if new_pop < 0:
                new_pop = 0
            
            population.append(new_pop)
        
        time = np.arange(0, time_periods + 1)
        population = np.array(population)
        
        return SimulationResult(
            time=time,
            population=population,
            model_name=self.name,
            parameters=params.copy()
        )