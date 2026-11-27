"""
Distribution models for the Inverse Transform Method simulation.
Implements Uniform and Exponential distribution generation.
"""

import numpy as np
from dataclasses import dataclass
from typing import List


@dataclass
class UniformSample:
    """Container for uniform distribution sample data."""
    values: np.ndarray
    sample_size: int
    mean: float
    variance: float


@dataclass
class ExponentialSample:
    """Container for exponential distribution sample data."""
    values: np.ndarray
    sample_size: int
    lambda_param: float
    mean: float
    variance: float


class UniformDistribution:
    """
    Generates uniform random variables U(0, 1).
    This is the foundation for the Inverse Transform Method.
    """

    def __init__(self, sample_size: int = 10000, seed: int = None):
        """
        Initialize the uniform distribution generator.

        Args:
            sample_size: Number of random numbers to generate (default: 10000)
            seed: Random seed for reproducibility (default: None)
        """
        self.sample_size = sample_size
        if seed is not None:
            np.random.seed(seed)

    def generate(self) -> UniformSample:
        """
        Generate uniform random variables in (0, 1).

        Returns:
            UniformSample containing values and computed statistics
        """
        values = np.random.uniform(0, 1, self.sample_size)
        mean = np.mean(values)
        variance = np.var(values, ddof=1)  # Sample variance
        return UniformSample(
            values=values,
            sample_size=self.sample_size,
            mean=mean,
            variance=variance
        )

    @staticmethod
    def theoretical_mean() -> float:
        """Theoretical mean of U(0, 1) = 0.5"""
        return 0.5

    @staticmethod
    def theoretical_variance() -> float:
        """Theoretical variance of U(0, 1) = 1/12"""
        return 1.0 / 12.0


class ExponentialDistribution:
    """
    Generates exponential random variables using the Inverse Transform Method.
    X = -ln(1 - U) / lambda, where U ~ Uniform(0, 1)
    """

    def __init__(self, lambda_param: float, uniform_values: np.ndarray):
        """
        Initialize the exponential distribution generator.

        Args:
            lambda_param: Rate parameter (lambda > 0)
            uniform_values: Pre-generated uniform random values
        """
        if lambda_param <= 0:
            raise ValueError("Lambda parameter must be greater than 0")
        self.lambda_param = lambda_param
        self.uniform_values = uniform_values

    def generate(self) -> ExponentialSample:
        """
        Apply Inverse Transform Method to generate exponential variables.
        Formula: X = -ln(1 - U) / lambda

        Returns:
            ExponentialSample containing values and computed statistics
        """
        # Inverse Transform: X = -ln(1 - U) / lambda
        # Note: 1 - U is also Uniform(0, 1), so we can use -ln(U) / lambda
        # But we follow the formula from the guide exactly
        values = -np.log(1 - self.uniform_values) / self.lambda_param
        mean = np.mean(values)
        variance = np.var(values, ddof=1)  # Sample variance
        return ExponentialSample(
            values=values,
            sample_size=len(values),
            lambda_param=self.lambda_param,
            mean=mean,
            variance=variance
        )

    def theoretical_mean(self) -> float:
        """Theoretical mean of Exponential(lambda) = 1/lambda"""
        return 1.0 / self.lambda_param

    def theoretical_variance(self) -> float:
        """Theoretical variance of Exponential(lambda) = 1/lambda^2"""
        return 1.0 / (self.lambda_param ** 2)

    def pdf(self, x: np.ndarray) -> np.ndarray:
        """
        Probability Density Function of Exponential distribution.
        f(x) = lambda * exp(-lambda * x) for x >= 0
        """
        return self.lambda_param * np.exp(-self.lambda_param * x)

    def cdf(self, x: np.ndarray) -> np.ndarray:
        """
        Cumulative Distribution Function of Exponential distribution.
        F(x) = 1 - exp(-lambda * x) for x >= 0
        """
        return 1 - np.exp(-self.lambda_param * x)


class MultiLambdaExponential:
    """
    Generates exponential samples for multiple lambda values
    to compare how the distribution changes.
    """

    def __init__(self, lambdas: List[float], uniform_values: np.ndarray):
        """
        Initialize with multiple lambda values.

        Args:
            lambdas: List of lambda parameters
            uniform_values: Pre-generated uniform random values
        """
        self.lambdas = lambdas
        self.uniform_values = uniform_values

    def generate_all(self) -> dict:
        """
        Generate exponential samples for all lambda values.

        Returns:
            Dictionary mapping lambda -> ExponentialSample
        """
        results = {}
        for lam in self.lambdas:
            dist = ExponentialDistribution(lam, self.uniform_values)
            results[lam] = dist.generate()
        return results