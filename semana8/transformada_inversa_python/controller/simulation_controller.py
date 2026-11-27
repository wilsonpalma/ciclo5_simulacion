"""
Main controller coordinating the simulation workflow.
Implements the MVC pattern - orchestrates Model and View.
"""

from model.distributions import (
    UniformDistribution,
    ExponentialDistribution,
    MultiLambdaExponential,
    UniformSample,
    ExponentialSample
)
from model.statistics import StatisticsAnalyzer
from view.console import ConsoleView
from view.plots import PlotView
from typing import Dict, List
import numpy as np


class SimulationController:
    """
    Main controller for the Inverse Transform Method simulation.
    Coordinates data generation, analysis, and visualization.
    """

    def __init__(self, sample_size: int = 10000, seed: int = 42, output_dir: str = "output"):
        """
        Initialize the simulation controller.

        Args:
            sample_size: Number of random numbers to generate (default: 10000)
            seed: Random seed for reproducibility (default: 42)
            output_dir: Directory for output files (default: "output")
        """
        self.sample_size = sample_size
        self.seed = seed
        self.output_dir = output_dir

        # Initialize components
        self.console = ConsoleView()
        self.plotter = PlotView(output_dir)
        self.analyzer = StatisticsAnalyzer()

        # Storage for results
        self.uniform_sample: UniformSample = None
        self.exponential_samples: Dict[float, ExponentialSample] = {}

    def run_full_simulation(self, lambdas: List[float] = None, show_plots: bool = False) -> None:
        """
        Run the complete simulation workflow.

        Args:
            lambdas: List of lambda values to test (default: [0.5, 1.0, 2.0])
            show_plots: Whether to display plots interactively
        """
        if lambdas is None:
            lambdas = [0.5, 1.0, 2.0]

        self.console.print_header("SIMULACION - METODO DE TRANSFORMADA INVERSA")
        self.console.print_info(f"Tamaño de muestra: {self.sample_size:,}")
        self.console.print_info(f"Semilla aleatoria: {self.seed}")
        self.console.print_info(f"Valores de lambda: {lambdas}")

        # Step 1: Generate uniform random variables
        self._generate_uniform()

        # Step 2: Apply Inverse Transform for each lambda
        self._generate_exponentials(lambdas)

        # Step 3: Statistical comparisons
        self._compare_statistics()

        # Step 4: Generate visualizations
        self._generate_visualizations(show_plots)

        # Step 5: Show control questions
        self.console.print_control_questions()

        self.console.print_success("Simulación completada exitosamente!")
        self.console.print_info(f"Gráficos guardados en: {self.output_dir}/")

    def _generate_uniform(self) -> None:
        """Generate uniform random variables."""
        self.console.print_subheader("PASO 1: Generando variables uniformes U(0,1)")

        uniform_dist = UniformDistribution(self.sample_size, self.seed)
        self.uniform_sample = uniform_dist.generate()

        self.console.print_uniform_generation(self.uniform_sample)

        # Compare with theoretical
        uniform_comparison = self.analyzer.compare_uniform(self.uniform_sample)
        self.console.print_uniform_comparison(uniform_comparison)

        # Plot uniform histogram
        self.plotter.plot_uniform_histogram(self.uniform_sample)

    def _generate_exponentials(self, lambdas: List[float]) -> None:
        """Generate exponential variables using Inverse Transform Method."""
        self.console.print_subheader("PASO 2: Aplicando Transformada Inversa")

        # Show theoretical reference table
        self.console.print_theoretical_table()

        # Generate for each lambda
        multi_lambda = MultiLambdaExponential(lambdas, self.uniform_sample.values)
        self.exponential_samples = multi_lambda.generate_all()

        # Display results for each lambda
        for lam in sorted(lambdas):
            sample = self.exponential_samples[lam]
            self.console.print_exponential_generation(sample)

    def _compare_statistics(self) -> None:
        """Compare experimental vs theoretical statistics."""
        self.console.print_subheader("PASO 3: Comparación estadística")

        # Individual comparisons
        for lam in sorted(self.exponential_samples.keys()):
            sample = self.exponential_samples[lam]
            comparison = self.analyzer.compare_exponential(sample)
            self.console.print_exponential_comparison(comparison)

        # Multi-lambda summary table
        all_comparisons = self.analyzer.compare_multiple_lambdas(self.exponential_samples)
        self.console.print_multi_lambda_comparison(all_comparisons)

    def _generate_visualizations(self, show_plots: bool) -> None:
        """Generate all visualization plots."""
        self.console.print_subheader("PASO 4: Generando visualizaciones")

        # Individual exponential histograms
        for lam, sample in self.exponential_samples.items():
            self.plotter.plot_exponential_histogram(sample, show=show_plots)
            self.plotter.plot_cdf_comparison(sample, show=show_plots)

        # Multi-lambda comparison
        self.plotter.plot_multi_lambda_comparison(self.exponential_samples, show=show_plots)

        # Uniform vs Exponential side by side
        self.plotter.plot_uniform_vs_exponential(self.uniform_sample, self.exponential_samples, show=show_plots)

    def run_single_lambda(self, lambda_param: float = 0.5, show_plots: bool = False) -> None:
        """
        Run simulation for a single lambda value (simpler workflow).

        Args:
            lambda_param: Lambda parameter for exponential distribution
            show_plots: Whether to display plots interactively
        """
        self.console.print_header("SIMULACION - SINGLE LAMBDA")

        # Generate uniform
        uniform_dist = UniformDistribution(self.sample_size, self.seed)
        self.uniform_sample = uniform_dist.generate()

        # Generate exponential
        exp_dist = ExponentialDistribution(lambda_param, self.uniform_sample.values)
        sample = exp_dist.generate()
        self.exponential_samples = {lambda_param: sample}

        # Display
        self.console.print_uniform_generation(self.uniform_sample)
        self.console.print_exponential_generation(sample)

        # Compare
        uniform_comp = self.analyzer.compare_uniform(self.uniform_sample)
        exp_comp = self.analyzer.compare_exponential(sample)
        self.console.print_uniform_comparison(uniform_comp)
        self.console.print_exponential_comparison(exp_comp)

        # Visualize
        self.plotter.plot_uniform_histogram(self.uniform_sample, show=show_plots)
        self.plotter.plot_exponential_histogram(sample, show=show_plots)
        self.plotter.plot_cdf_comparison(sample, show=show_plots)

        self.console.print_success("Simulación single-lambda completada!")


def main():
    """Entry point for running the simulation."""
    # Configuration matching the guide
    SAMPLE_SIZE = 10000
    SEED = 42
    LAMBDAS = [0.5, 1.0, 2.0]

    controller = SimulationController(
        sample_size=SAMPLE_SIZE,
        seed=SEED,
        output_dir="output"
    )

    controller.run_full_simulation(lambdas=LAMBDAS, show_plots=False)


if __name__ == "__main__":
    main()