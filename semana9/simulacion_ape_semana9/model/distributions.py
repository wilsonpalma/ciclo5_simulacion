"""
Definición de distribuciones objetivo y propuestas para el método de aceptación-rechazo.

Según la guía de la práctica:
- Distribución 1: f(x) = 2x, g(x) = 1, M = 2, eficiencia teórica = 50%
- Distribución 2: f(x) = 3x², g(x) = 1, M = 3, eficiencia teórica = 33.33%
"""

from dataclasses import dataclass
from typing import Callable
import numpy as np


@dataclass(frozen=True)
class DistributionPair:
    """
    Representa un par de distribuciones (objetivo y propuesta) con su constante M.

    Attributes:
        name: Nombre identificador de la distribución.
        target_pdf: Función de densidad de probabilidad objetivo f(x).
        proposed_pdf: Función de densidad de probabilidad propuesta g(x).
        m_constant: Constante M = max(f(x)/g(x)).
        theoretical_efficiency: Eficiencia teórica = (1/M) * 100.
        x_min: Límite inferior del dominio.
        x_max: Límite superior del dominio.
    """
    name: str
    target_pdf: Callable[[float], float]
    proposed_pdf: Callable[[float], float]
    m_constant: float
    theoretical_efficiency: float
    x_min: float = 0.0
    x_max: float = 1.0


def target_distribution_1(x: float) -> float:
    """
    Distribución objetivo 1: f(x) = 2x para 0 ≤ x ≤ 1.

    Args:
        x: Valor en el dominio [0, 1].

    Returns:
        Valor de la densidad f(x).
    """
    if 0 <= x <= 1:
        return 2.0 * x
    return 0.0


def proposed_distribution_1(x: float) -> float:
    """
    Distribución propuesta 1: g(x) = 1 (uniforme) para 0 ≤ x ≤ 1.

    Args:
        x: Valor en el dominio [0, 1].

    Returns:
        Valor de la densidad g(x).
    """
    if 0 <= x <= 1:
        return 1.0
    return 0.0


def target_distribution_2(x: float) -> float:
    """
    Distribución objetivo 2 (actividad complementaria): f(x) = 3x² para 0 ≤ x ≤ 1.

    Args:
        x: Valor en el dominio [0, 1].

    Returns:
        Valor de la densidad f(x).
    """
    if 0 <= x <= 1:
        return 3.0 * x * x
    return 0.0


def proposed_distribution_2(x: float) -> float:
    """
    Distribución propuesta 2: g(x) = 1 (uniforme) para 0 ≤ x ≤ 1.

    Args:
        x: Valor en el dominio [0, 1].

    Returns:
        Valor de la densidad g(x).
    """
    if 0 <= x <= 1:
        return 1.0
    return 0.0


# Pares de distribuciones predefinidos según la guía
DISTRIBUTION_1 = DistributionPair(
    name="f(x)=2x, g(x)=1",
    target_pdf=target_distribution_1,
    proposed_pdf=proposed_distribution_1,
    m_constant=2.0,
    theoretical_efficiency=50.0,
    x_min=0.0,
    x_max=1.0,
)

DISTRIBUTION_2 = DistributionPair(
    name="f(x)=3x², g(x)=1",
    target_pdf=target_distribution_2,
    proposed_pdf=proposed_distribution_2,
    m_constant=3.0,
    theoretical_efficiency=33.33,
    x_min=0.0,
    x_max=1.0,
)

ALL_DISTRIBUTIONS = [DISTRIBUTION_1, DISTRIBUTION_2]