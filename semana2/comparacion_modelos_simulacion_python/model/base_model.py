"""
Clase base abstracta para los modelos de simulación.
Define la interfaz común que deben implementar todos los modelos.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Tuple
import numpy as np


@dataclass
class SimulationResult:
    """Contiene los resultados de una simulación."""
    time: np.ndarray
    population: np.ndarray
    model_name: str
    parameters: dict


class BaseModel(ABC):
    """
    Clase base abstracta para modelos de simulación de crecimiento poblacional.
    
    Todos los modelos concretos deben heredar de esta clase e implementar
    el método simulate().
    """
    
    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def simulate(self, **params) -> SimulationResult:
        """
        Ejecuta la simulación con los parámetros dados.
        
        Args:
            **params: Parámetros específicos del modelo (P0, r, time, sigma, dt, etc.)
            
        Returns:
            SimulationResult: Objeto con tiempo, población, nombre del modelo y parámetros usados.
        """
        pass
    
    def _validate_params(self, params: dict, required: List[str]) -> None:
        """Valida que todos los parámetros requeridos estén presentes."""
        missing = [p for p in required if p not in params]
        if missing:
            raise ValueError(f"Parámetros faltantes para {self.name}: {missing}")
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}')"