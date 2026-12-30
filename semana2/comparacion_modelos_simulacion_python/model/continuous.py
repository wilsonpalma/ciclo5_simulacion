"""
Modelo Continuo de Crecimiento Poblacional (Método de Euler).

Aproximación numérica de la ecuación diferencial dP/dt = r * P
Usando el método de Euler: P_{n+1} = P_n + dt * (r * P_n)
"""
import numpy as np
from .base_model import BaseModel, SimulationResult


class ContinuousModel(BaseModel):
    """
    Modelo continuo usando el método de Euler para resolver dP/dt = r*P.
    
    Parámetros:
        P0: Población inicial
        r: Tasa de crecimiento
        time: Tiempo total de simulación
        dt: Tamaño del paso de tiempo (delta t)
    """
    
    def __init__(self):
        super().__init__("Continuo (Euler)")
    
    def simulate(self, **params) -> SimulationResult:
        self._validate_params(params, ["P0", "r", "time", "dt"])
        
        P0 = params["P0"]
        r = params["r"]
        time_total = params["time"]
        dt = params["dt"]
        
        # Vector de tiempo usando dt como paso
        time = np.arange(0, time_total + dt, dt)
        
        population = [P0]
        
        # Método de Euler: P_{n+1} = P_n + dt * (r * P_n)
        for i in range(1, len(time)):
            current_pop = population[-1]
            change = r * current_pop
            new_pop = current_pop + dt * change
            population.append(new_pop)
        
        population = np.array(population)
        
        # Asegurar que time y population tengan la misma longitud
        time = time[:len(population)]
        
        return SimulationResult(
            time=time,
            population=population,
            model_name=self.name,
            parameters=params.copy()
        )