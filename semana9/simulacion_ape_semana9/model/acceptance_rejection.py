"""
Implementación del algoritmo de aceptación-rechazo de Von Neumann.

Algoritmo según la guía:
1. Definir el número de candidatos N.
2. Definir la constante M.
3. Inicializar contadores de aceptados y rechazados.
4. REPETIR N VECES:
   4.1 Generar X aleatorio entre 0 y 1 (según g(x)).
   4.2 Generar U aleatorio entre 0 y 1.
   4.3 Calcular f(X).
   4.4 Calcular g(X).
   4.5 Calcular R = f(X) / (M * g(X)).
   4.6 SI U <= R ENTONCES: Aceptar X, incrementar aceptados.
       SI NO: Incrementar rechazados.
5. Calcular eficiencia: E = (aceptados / N) * 100.
"""

from dataclasses import dataclass, field
from typing import List, Tuple
import numpy as np

from .distributions import DistributionPair


@dataclass
class AcceptanceRejectionResult:
    """
    Resultado de una simulación de aceptación-rechazo.

    Attributes:
        distribution_name: Nombre de la distribución utilizada.
        n_candidates: Número total de candidatos generados (N).
        m_constant: Constante M utilizada.
        theoretical_efficiency: Eficiencia teórica esperada (%).
        accepted_samples: Lista de muestras aceptadas (valores X).
        rejected_samples: Lista de muestras rechazadas (valores X).
        accepted_count: Cantidad de muestras aceptadas.
        rejected_count: Cantidad de muestras rechazadas.
        experimental_efficiency: Eficiencia experimental calculada (%).
        acceptance_ratios: Lista de ratios R = f(X)/(M*g(X)) para cada candidato.
        uniform_values: Valores U generados para cada candidato.
    """
    distribution_name: str
    n_candidates: int
    m_constant: float
    theoretical_efficiency: float
    accepted_samples: List[float] = field(default_factory=list)
    rejected_samples: List[float] = field(default_factory=list)
    accepted_count: int = 0
    rejected_count: int = 0
    experimental_efficiency: float = 0.0
    acceptance_ratios: List[float] = field(default_factory=list)
    uniform_values: List[float] = field(default_factory=list)

    def __post_init__(self):
        self.accepted_count = len(self.accepted_samples)
        self.rejected_count = len(self.rejected_samples)
        if self.n_candidates > 0:
            self.experimental_efficiency = (self.accepted_count / self.n_candidates) * 100

    def to_dict(self) -> dict:
        """Convierte el resultado a diccionario para exportación/visualización."""
        return {
            "distribution": self.distribution_name,
            "n_candidates": self.n_candidates,
            "m_constant": self.m_constant,
            "theoretical_efficiency": self.theoretical_efficiency,
            "accepted_count": self.accepted_count,
            "rejected_count": self.rejected_count,
            "experimental_efficiency": round(self.experimental_efficiency, 2),
            "difference": round(self.experimental_efficiency - self.theoretical_efficiency, 2),
        }


def run_acceptance_rejection(
    distribution: DistributionPair,
    n_candidates: int,
    seed: int | None = None,
) -> AcceptanceRejectionResult:
    """
    Ejecuta el algoritmo de aceptación-rechazo de Von Neumann.

    Args:
        distribution: Par de distribuciones (objetivo y propuesta) con constante M.
        n_candidates: Número de candidatos a generar (N).
        seed: Semilla para reproducibilidad (opcional).

    Returns:
        AcceptanceRejectionResult con todas las muestras y estadísticas.
    """
    if seed is not None:
        np.random.seed(seed)

    accepted_samples = []
    rejected_samples = []
    acceptance_ratios = []
    uniform_values = []

    accepted_count = 0
    rejected_count = 0

    x_min = distribution.x_min
    x_max = distribution.x_max
    m = distribution.m_constant
    target_pdf = distribution.target_pdf
    proposed_pdf = distribution.proposed_pdf

    # Generar todos los candidatos de una vez para eficiencia (vectorizado)
    # X ~ g(x) = Uniform(x_min, x_max)
    X_candidates = np.random.uniform(x_min, x_max, n_candidates)
    # U ~ Uniform(0, 1)
    U_values = np.random.uniform(0.0, 1.0, n_candidates)

    for i in range(n_candidates):
        x = X_candidates[i]
        u = U_values[i]

        f_x = target_pdf(x)
        g_x = proposed_pdf(x)

        # R = f(X) / (M * g(X))
        if g_x > 0:
            ratio = f_x / (m * g_x)
        else:
            ratio = 0.0

        acceptance_ratios.append(ratio)
        uniform_values.append(u)

        # Criterio de aceptación: U <= R
        if u <= ratio:
            accepted_samples.append(x)
            accepted_count += 1
        else:
            rejected_samples.append(x)
            rejected_count += 1

    experimental_efficiency = (accepted_count / n_candidates) * 100 if n_candidates > 0 else 0.0

    return AcceptanceRejectionResult(
        distribution_name=distribution.name,
        n_candidates=n_candidates,
        m_constant=m,
        theoretical_efficiency=distribution.theoretical_efficiency,
        accepted_samples=accepted_samples,
        rejected_samples=rejected_samples,
        accepted_count=accepted_count,
        rejected_count=rejected_count,
        experimental_efficiency=experimental_efficiency,
        acceptance_ratios=acceptance_ratios,
        uniform_values=uniform_values,
    )


def run_multiple_simulations(
    distribution: DistributionPair,
    candidate_counts: List[int],
    seed: int | None = None,
) -> List[AcceptanceRejectionResult]:
    """
    Ejecuta múltiples simulaciones con diferentes tamaños de muestra.

    Args:
        distribution: Par de distribuciones a usar.
        candidate_counts: Lista de valores N para cada simulación.
        seed: Semilla base para reproducibilidad.

    Returns:
        Lista de resultados, uno por cada N.
    """
    results = []
    for i, n in enumerate(candidate_counts):
        # Usar semilla diferente para cada simulación si se proporciona
        sim_seed = seed + i if seed is not None else None
        result = run_acceptance_rejection(distribution, n, sim_seed)
        results.append(result)
    return results


def calculate_summary_statistics(results: List[AcceptanceRejectionResult]) -> dict:
    """
    Calcula estadísticas de resumen para una lista de resultados.

    Args:
        results: Lista de resultados de simulaciones.

    Returns:
        Diccionario con estadísticas agregadas.
    """
    if not results:
        return {}

    return {
        "distribution": results[0].distribution_name,
        "m_constant": results[0].m_constant,
        "theoretical_efficiency": results[0].theoretical_efficiency,
        "simulations": [r.to_dict() for r in results],
        "mean_experimental_efficiency": round(
            np.mean([r.experimental_efficiency for r in results]), 2
        ),
        "std_experimental_efficiency": round(
            np.std([r.experimental_efficiency for r in results]), 2
        ),
    }