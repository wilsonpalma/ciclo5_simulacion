"""
Visualization view for generating plots and charts.
Uses matplotlib for histograms and theoretical curve comparison.
"""

import numpy as np
import matplotlib.pyplot as plt
from model.distributions import UniformSample, ExponentialSample, ExponentialDistribution
from typing import Dict, List, Optional
import os


class PlotView:
    """
    Handles all visualization for the simulation.
    Generates histograms with theoretical curve overlays.
    """

    def __init__(self, output_dir: str = "output"):
        """
        Initialize the plot view.

        Args:
            output_dir: Directory to save generated plots
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        # Set style for better looking plots
        plt.style.use('seaborn-v0_8-whitegrid')

    def plot_uniform_histogram(self, sample: UniformSample, bins: int = 50,
                                save: bool = True, show: bool = False) -> str:
        """
        Plot histogram of uniform distribution.

        Args:
            sample: UniformSample data
            bins: Number of histogram bins
            save: Whether to save to file
            show: Whether to display the plot

        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        # Histogram
        ax.hist(sample.values, bins=bins, density=True, alpha=0.7,
                color='skyblue', edgecolor='black', label='Muestra experimental')

        # Theoretical PDF (uniform: f(x) = 1 for x in [0,1])
        x = np.linspace(0, 1, 100)
        ax.plot(x, np.ones_like(x), 'r-', linewidth=2, label='PDF Teórica U(0,1)')

        ax.set_xlabel('Valor', fontsize=12)
        ax.set_ylabel('Densidad', fontsize=12)
        ax.set_title(f'Distribución Uniforme U(0,1) - n={sample.sample_size:,}', fontsize=14)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)

        filepath = os.path.join(self.output_dir, "uniform_histogram.png")
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
        if show:
            plt.show()
        else:
            plt.close()

        return filepath

    def plot_exponential_histogram(self, sample: ExponentialSample, bins: int = 50,
                                    save: bool = True, show: bool = False) -> str:
        """
        Plot histogram of exponential distribution with theoretical curve.

        Args:
            sample: ExponentialSample data
            bins: Number of histogram bins
            save: Whether to save to file
            show: Whether to display the plot

        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        # Histogram
        ax.hist(sample.values, bins=bins, density=True, alpha=0.7,
                color='lightgreen', edgecolor='black', label='Muestra experimental')

        # Theoretical PDF
        dist = ExponentialDistribution(sample.lambda_param, np.array([0.5]))  # dummy uniform
        x_max = min(np.percentile(sample.values, 99.5), 5.0 / sample.lambda_param)
        x = np.linspace(0, x_max, 200)
        ax.plot(x, dist.pdf(x), 'r-', linewidth=2, label=f'PDF Teórica Exp(lambda={sample.lambda_param})')

        ax.set_xlabel('Valor', fontsize=12)
        ax.set_ylabel('Densidad', fontsize=12)
        ax.set_title(f'Distribución Exponencial (lambda={sample.lambda_param}) - n={sample.sample_size:,}', fontsize=14)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)

        filepath = os.path.join(self.output_dir, f"exponential_histogram_lambda_{sample.lambda_param}.png")
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
        if show:
            plt.show()
        else:
            plt.close()

        return filepath

    def plot_multi_lambda_comparison(self, samples: Dict[float, ExponentialSample],
                                      bins: int = 40, save: bool = True, show: bool = False) -> str:
        """
        Plot comparison of exponential distributions for multiple lambda values.

        Args:
            samples: Dictionary mapping lambda -> ExponentialSample
            bins: Number of histogram bins
            save: Whether to save to file
            show: Whether to display the plot

        Returns:
            Path to saved file
        """
        n_lambdas = len(samples)
        fig, axes = plt.subplots(n_lambdas, 1, figsize=(10, 5 * n_lambdas), squeeze=False)

        for idx, (lam, sample) in enumerate(sorted(samples.items())):
            ax = axes[idx, 0]

            # Histogram
            ax.hist(sample.values, bins=bins, density=True, alpha=0.7,
                    color=plt.cm.Set2(idx), edgecolor='black', label=f'Experimental (lambda={lam})')

            # Theoretical PDF
            dist = ExponentialDistribution(lam, np.array([0.5]))
            x_max = min(np.percentile(sample.values, 99.5), 5.0 / lam)
            x = np.linspace(0, x_max, 200)
            ax.plot(x, dist.pdf(x), 'r-', linewidth=2, label=f'Teórica Exp(lambda={lam})')

            ax.set_xlabel('Valor', fontsize=11)
            ax.set_ylabel('Densidad', fontsize=11)
            ax.set_title(f'lambda = {lam}  |  Media teórica: {1/lam:.2f}  |  Media experimental: {sample.mean:.2f}', fontsize=12)
            ax.legend(fontsize=10)
            ax.grid(True, alpha=0.3)

        plt.tight_layout()

        filepath = os.path.join(self.output_dir, "multi_lambda_comparison.png")
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
        if show:
            plt.show()
        else:
            plt.close()

        return filepath

    def plot_uniform_vs_exponential(self, uniform_sample: UniformSample,
                                     exp_samples: Dict[float, ExponentialSample],
                                     save: bool = True, show: bool = False) -> str:
        """
        Plot uniform distribution and exponential transformations side by side.

        Args:
            uniform_sample: UniformSample data
            exp_samples: Dictionary of exponential samples
            save: Whether to save to file
            show: Whether to display the plot

        Returns:
            Path to saved file
        """
        n_plots = 1 + len(exp_samples)
        fig, axes = plt.subplots(1, n_plots, figsize=(6 * n_plots, 5), squeeze=False)

        # Plot uniform
        ax = axes[0, 0]
        ax.hist(uniform_sample.values, bins=50, density=True, alpha=0.7,
                color='skyblue', edgecolor='black', label='Experimental')
        ax.plot([0, 1], [1, 1], 'r-', linewidth=2, label='Teórica U(0,1)')
        ax.set_xlabel('Valor')
        ax.set_ylabel('Densidad')
        ax.set_title('Uniforme U(0,1)')
        ax.legend()
        ax.grid(True, alpha=0.3)

        # Plot exponentials
        for idx, (lam, sample) in enumerate(sorted(exp_samples.items())):
            ax = axes[0, idx + 1]
            ax.hist(sample.values, bins=50, density=True, alpha=0.7,
                    color=plt.cm.Set2(idx), edgecolor='black', label=f'Experimental')
            dist = ExponentialDistribution(lam, np.array([0.5]))
            x_max = min(np.percentile(sample.values, 99.5), 5.0 / lam)
            x = np.linspace(0, x_max, 200)
            ax.plot(x, dist.pdf(x), 'r-', linewidth=2, label=f'Teórica lambda={lam}')
            ax.set_xlabel('Valor')
            ax.set_ylabel('Densidad')
            ax.set_title(f'Exponencial lambda={lam}')
            ax.legend()
            ax.grid(True, alpha=0.3)

        plt.tight_layout()

        filepath = os.path.join(self.output_dir, "uniform_vs_exponential.png")
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
        if show:
            plt.show()
        else:
            plt.close()

        return filepath

    def plot_cdf_comparison(self, sample: ExponentialSample,
                             save: bool = True, show: bool = False) -> str:
        """
        Plot empirical CDF vs theoretical CDF.

        Args:
            sample: ExponentialSample data
            save: Whether to save to file
            show: Whether to display the plot

        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        # Empirical CDF
        sorted_vals = np.sort(sample.values)
        ecdf = np.arange(1, len(sorted_vals) + 1) / len(sorted_vals)
        ax.plot(sorted_vals, ecdf, 'b-', linewidth=1, label='CDF Empírica', alpha=0.7)

        # Theoretical CDF
        dist = ExponentialDistribution(sample.lambda_param, np.array([0.5]))
        x_max = min(np.percentile(sample.values, 99.5), 5.0 / sample.lambda_param)
        x = np.linspace(0, x_max, 200)
        ax.plot(x, dist.cdf(x), 'r-', linewidth=2, label=f'CDF Teórica Exp(lambda={sample.lambda_param})')

        ax.set_xlabel('Valor', fontsize=12)
        ax.set_ylabel('Probabilidad Acumulada', fontsize=12)
        ax.set_title('Comparación CDF: Empírica vs Teórica', fontsize=14)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)

        filepath = os.path.join(self.output_dir, f"cdf_comparison_lambda_{sample.lambda_param}.png")
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
        if show:
            plt.show()
        else:
            plt.close()

        return filepath