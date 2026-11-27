"""
Statistical analysis module for comparing experimental vs theoretical results.
"""

import numpy as np
from dataclasses import dataclass
from typing import Dict, Any
from model.distributions import UniformSample, ExponentialSample


@dataclass
class ComparisonResult:
    """Container for experimental vs theoretical comparison."""
    experimental_mean: float
    theoretical_mean: float
    experimental_variance: float
    theoretical_variance: float
    mean_error_pct: float
    variance_error_pct: float


class StatisticsAnalyzer:
    """
    Analyzes and compares experimental statistics with theoretical values.
    """

    @staticmethod
    def calculate_percentage_error(experimental: float, theoretical: float) -> float:
        """
        Calculate percentage error between experimental and theoretical values.

        Args:
            experimental: Experimental (measured) value
            theoretical: Theoretical (expected) value

        Returns:
            Percentage error
        """
        if theoretical == 0:
            return float('inf')
        return abs((experimental - theoretical) / theoretical) * 100

    @staticmethod
    def compare_uniform(sample: UniformSample) -> ComparisonResult:
        """
        Compare uniform sample statistics with theoretical values.

        Args:
            sample: UniformSample with experimental data

        Returns:
            ComparisonResult with all metrics
        """
        theo_mean = 0.5
        theo_var = 1.0 / 12.0

        return ComparisonResult(
            experimental_mean=sample.mean,
            theoretical_mean=theo_mean,
            experimental_variance=sample.variance,
            theoretical_variance=theo_var,
            mean_error_pct=StatisticsAnalyzer.calculate_percentage_error(sample.mean, theo_mean),
            variance_error_pct=StatisticsAnalyzer.calculate_percentage_error(sample.variance, theo_var)
        )

    @staticmethod
    def compare_exponential(sample: ExponentialSample) -> ComparisonResult:
        """
        Compare exponential sample statistics with theoretical values.

        Args:
            sample: ExponentialSample with experimental data

        Returns:
            ComparisonResult with all metrics
        """
        theo_mean = 1.0 / sample.lambda_param
        theo_var = 1.0 / (sample.lambda_param ** 2)

        return ComparisonResult(
            experimental_mean=sample.mean,
            theoretical_mean=theo_mean,
            experimental_variance=sample.variance,
            theoretical_variance=theo_var,
            mean_error_pct=StatisticsAnalyzer.calculate_percentage_error(sample.mean, theo_mean),
            variance_error_pct=StatisticsAnalyzer.calculate_percentage_error(sample.variance, theo_var)
        )

    @staticmethod
    def compare_multiple_lambdas(samples: Dict[float, ExponentialSample]) -> Dict[float, ComparisonResult]:
        """
        Compare exponential samples for multiple lambda values.

        Args:
            samples: Dictionary mapping lambda -> ExponentialSample

        Returns:
            Dictionary mapping lambda -> ComparisonResult
        """
        results = {}
        for lam, sample in samples.items():
            results[lam] = StatisticsAnalyzer.compare_exponential(sample)
        return results

    @staticmethod
    def format_comparison_table(results: Dict[float, ComparisonResult]) -> str:
        """
        Format comparison results as a readable table.

        Args:
            results: Dictionary mapping lambda -> ComparisonResult

        Returns:
            Formatted string table
        """
        lines = []
        lines.append("=" * 95)
        lines.append(f"{'Lambda':<8} | {'Exp Mean':>12} | {'Theo Mean':>12} | {'Mean Err%':>10} | "
                     f"{'Exp Var':>12} | {'Theo Var':>12} | {'Var Err%':>10}")
        lines.append("-" * 95)

        for lam in sorted(results.keys()):
            r = results[lam]
            lines.append(f"{lam:<8} | {r.experimental_mean:>12.6f} | {r.theoretical_mean:>12.6f} | "
                         f"{r.mean_error_pct:>10.4f} | {r.experimental_variance:>12.6f} | "
                         f"{r.theoretical_variance:>12.6f} | {r.variance_error_pct:>10.4f}")

        lines.append("=" * 95)
        return "\n".join(lines)

    @staticmethod
    def format_uniform_table(result: ComparisonResult) -> str:
        """Format uniform comparison as a readable table."""
        lines = []
        lines.append("=" * 75)
        lines.append(f"{'Metric':<20} | {'Experimental':>15} | {'Theoretical':>15} | {'Error %':>15}")
        lines.append("-" * 75)
        lines.append(f"{'Mean':<20} | {result.experimental_mean:>15.6f} | {result.theoretical_mean:>15.6f} | "
                     f"{result.mean_error_pct:>15.4f}")
        lines.append(f"{'Variance':<20} | {result.experimental_variance:>15.6f} | "
                     f"{result.theoretical_variance:>15.6f} | {result.variance_error_pct:>15.4f}")
        lines.append("=" * 75)
        return "\n".join(lines)