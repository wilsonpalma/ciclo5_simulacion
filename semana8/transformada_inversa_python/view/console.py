"""
Console view for displaying simulation results in the terminal.
"""

from model.distributions import UniformSample, ExponentialSample
from model.statistics import ComparisonResult, StatisticsAnalyzer


class ConsoleView:
    """
    Handles all console output for the simulation.
    """

    @staticmethod
    def print_header(title: str) -> None:
        """Print a formatted header."""
        print("\n" + "=" * 60)
        print(f"  {title}")
        print("=" * 60)

    @staticmethod
    def print_subheader(title: str) -> None:
        """Print a formatted subheader."""
        print(f"\n--- {title} ---")

    @staticmethod
    def print_uniform_generation(sample: UniformSample) -> None:
        """Display uniform distribution generation results."""
        ConsoleView.print_header("GENERACION DE VARIABLES UNIFORMES U(0,1)")
        print(f"Tamano de muestra: {sample.sample_size:,}")
        print(f"Primeros 10 valores: {sample.values[:10]}")
        print(f"Media experimental:   {sample.mean:.6f}")
        print(f"Varianza experimental: {sample.variance:.6f}")
        print(f"Media teorica:        {UniformSample.theoretical_mean() if hasattr(UniformSample, 'theoretical_mean') else 0.5:.6f}")
        print(f"Varianza teorica:     {1.0/12.0:.6f}")

    @staticmethod
    def print_exponential_generation(sample: ExponentialSample, n_show: int = 10) -> None:
        """Display exponential distribution generation results."""
        ConsoleView.print_header("TRANSFORMADA INVERSA - DISTRIBUCION EXPONENCIAL")
        print(f"Parametro lambda:     {sample.lambda_param}")
        print(f"Tamano de muestra:    {sample.sample_size:,}")
        print(f"Primeros {n_show} valores:   {sample.values[:n_show]}")
        print(f"Media experimental:   {sample.mean:.6f}")
        print(f"Varianza experimental: {sample.variance:.6f}")
        print(f"Media teorica (1/lambda):  {1.0/sample.lambda_param:.6f}")
        print(f"Varianza teorica (1/lambda^2): {1.0/(sample.lambda_param**2):.6f}")

    @staticmethod
    def print_uniform_comparison(result: ComparisonResult) -> None:
        """Display uniform distribution statistical comparison."""
        ConsoleView.print_subheader("COMPARACION ESTADISTICA - UNIFORME U(0,1)")
        print(StatisticsAnalyzer.format_uniform_table(result))

    @staticmethod
    def print_exponential_comparison(result: ComparisonResult) -> None:
        """Display exponential distribution statistical comparison."""
        ConsoleView.print_subheader(f"COMPARACION ESTADISTICA - EXPONENCIAL (lambda={result.theoretical_mean:.4f})")
        # We need to reconstruct lambda from theoretical mean
        lam = 1.0 / result.theoretical_mean if result.theoretical_mean > 0 else 0
        lines = []
        lines.append("=" * 75)
        lines.append(f"{'Metrica':<20} | {'Experimental':>15} | {'Teorica':>15} | {'Error %':>15}")
        lines.append("-" * 75)
        lines.append(f"{'Media (1/lambda)':<20} | {result.experimental_mean:>15.6f} | {result.theoretical_mean:>15.6f} | {result.mean_error_pct:>15.4f}")
        lines.append(f"{'Varianza (1/lambda^2)':<20} | {result.experimental_variance:>15.6f} | {result.theoretical_variance:>15.6f} | {result.variance_error_pct:>15.4f}")
        lines.append("=" * 75)
        print("\n".join(lines))

    @staticmethod
    def print_multi_lambda_comparison(results: dict) -> None:
        """Display comparison for multiple lambda values."""
        ConsoleView.print_header("COMPARACION MULTIPLES VALORES DE LAMBDA")
        print(StatisticsAnalyzer.format_comparison_table(results))

    @staticmethod
    def print_theoretical_table() -> None:
        """Print the theoretical values reference table from the guide."""
        ConsoleView.print_header("VALORES TEORICOS DE REFERENCIA (TABLA DE LA GUÍA)")
        print(f"{'Lambda':<8} | {'Media Teorica':>15} | {'Varianza Teorica':>18}")
        print("-" * 45)
        for lam in [0.5, 1.0, 2.0]:
            mean = 1.0 / lam
            var = 1.0 / (lam ** 2)
            print(f"{lam:<8} | {mean:>15.2f} | {var:>18.2f}")
        print("-" * 45)

    @staticmethod
    def print_control_questions() -> None:
        """Print the control questions from the guide."""
        ConsoleView.print_header("PREGUNTAS DE CONTROL (PARA EL INFORME)")
        questions = [
            "1. ¿Por qué es necesario generar primero números aleatorios uniformes para aplicar el método de la Transformada Inversa?",
            "2. ¿Qué relación existe entre la función de distribución acumulada y su función inversa?",
            "3. ¿Por qué la distribución exponencial presenta una mayor concentración de valores cerca de cero?",
            "4. ¿Qué sucede con la media y la varianza cuando aumenta el parámetro lambda?",
            "5. ¿Por qué existen diferencias entre las medidas estadísticas experimentales y las teóricas?",
            "6. ¿Qué ventajas ofrece el método de la Transformada Inversa frente a la generación directa de variables aleatorias?",
            "7. ¿En qué situaciones reales podría utilizarse una distribución exponencial para modelar tiempos de espera?"
        ]
        for q in questions:
            print(q)

    @staticmethod
    def print_success(message: str) -> None:
        """Print success message."""
        print(f"\n[OK] {message}")

    @staticmethod
    def print_error(message: str) -> None:
        """Print error message."""
        print(f"\n[ERROR] {message}")

    @staticmethod
    def print_info(message: str) -> None:
        """Print info message."""
        print(f"\n[INFO] {message}")