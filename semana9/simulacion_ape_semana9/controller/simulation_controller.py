"""
Controlador principal: Orquesta las simulaciones, maneja entrada/salida y coordina modelo-vista.

Responsabilidades:
- Configurar y ejecutar simulaciones con diferentes parámetros
- Coordinar entre modelo (cálculos) y vista (visualización)
- Exportar resultados a CSV/JSON
- Proporcionar interfaz CLI para ejecución sin GUI
"""

from typing import List, Optional, Dict, Any
import json
import csv
from pathlib import Path
from dataclasses import asdict

from model.distributions import DistributionPair, DISTRIBUTION_1, DISTRIBUTION_2, ALL_DISTRIBUTIONS
from model.acceptance_rejection import (
    AcceptanceRejectionResult,
    run_acceptance_rejection,
    run_multiple_simulations,
    calculate_summary_statistics,
)

# Import lazy de visualización para evitar dependencias de GUI en CLI
def _get_save_all_plots():
    from view.visualization import save_all_plots
    return save_all_plots


class SimulationController:
    """
    Controlador principal para el método de aceptación-rechazo.

    Encapsula la lógica de orquestación: configuración, ejecución, y exportación.
    """

    def __init__(
        self,
        distribution: DistributionPair = DISTRIBUTION_1,
        candidate_counts: Optional[List[int]] = None,
        seed: Optional[int] = None,
        output_dir: str = "output",
    ):
        """
        Inicializa el controlador.

        Args:
            distribution: Par de distribuciones a simular.
            candidate_counts: Lista de valores N para cada simulación.
            seed: Semilla para reproducibilidad.
            output_dir: Directorio base para salidas.
        """
        self.distribution = distribution
        self.candidate_counts = candidate_counts or [1000, 5000, 10000]
        self.seed = seed
        self.output_dir = Path(output_dir)
        self.results: List[AcceptanceRejectionResult] = []
        self.summary: Dict[str, Any] = {}

        # Crear directorios de salida
        self.output_dir.mkdir(parents=True, exist_ok=True)
        (self.output_dir / "plots").mkdir(parents=True, exist_ok=True)
        (self.output_dir / "data").mkdir(parents=True, exist_ok=True)

    def run_simulations(self) -> List[AcceptanceRejectionResult]:
        """
        Ejecuta todas las simulaciones configuradas.

        Returns:
            Lista de resultados de simulación.
        """
        print(f"\n{'='*60}")
        print(f"INICIANDO SIMULACIONES: {self.distribution.name}")
        print(f"{'='*60}")
        print(f"Parámetros: M = {self.distribution.m_constant}")
        print(f"Eficiencia teórica: {self.distribution.theoretical_efficiency:.2f}%")
        print(f"Valores de N: {self.candidate_counts}")
        if self.seed:
            print(f"Semilla: {self.seed}")
        print(f"{'='*60}\n")

        self.results = run_multiple_simulations(
            self.distribution,
            self.candidate_counts,
            self.seed,
        )

        # Mostrar resultados en consola
        for result in self.results:
            self._print_result_summary(result)

        # Calcular resumen
        self.summary = calculate_summary_statistics(self.results)
        self._print_overall_summary()

        return self.results

    def _print_result_summary(self, result: AcceptanceRejectionResult) -> None:
        """Imprime resumen de un resultado individual."""
        diff = result.experimental_efficiency - result.theoretical_efficiency
        if abs(diff) < 5:
            status = "OK"
        elif abs(diff) < 10:
            status = "WARN"
        else:
            status = "FAIL"
        print(f"  N = {result.n_candidates:>6,} | "
              f"Aceptados: {result.accepted_count:>6,} | "
              f"Rechazados: {result.rejected_count:>6,} | "
              f"Ef. Exp: {result.experimental_efficiency:>6.2f}% | "
              f"Diff: {diff:+.2f}% [{status}]")

    def _print_overall_summary(self) -> None:
        """Imprime resumen general."""
        print(f"\n{'='*60}")
        print("RESUMEN GENERAL")
        print(f"{'='*60}")
        print(f"Distribución: {self.summary.get('distribution', 'N/A')}")
        print(f"M = {self.summary.get('m_constant', 0)}")
        print(f"Eficiencia teórica: {self.summary.get('theoretical_efficiency', 0):.2f}%")
        print(f"Eficiencia experimental promedio: {self.summary.get('mean_experimental_efficiency', 0):.2f}%")
        print(f"Desv. estándar eficiencia: {self.summary.get('std_experimental_efficiency', 0):.2f}%")
        print(f"{'='*60}\n")

    def save_plots(self) -> List[str]:
        """
        Guarda todas las gráficas en el directorio de salida.

        Returns:
            Lista de rutas de archivos guardados.
        """
        if not self.results:
            print("[WARN] No hay resultados para graficar. Ejecute run_simulations() primero.")
            return []

        print("Guardando graficas...")
        save_all_plots_func = _get_save_all_plots()
        saved = save_all_plots_func(
            self.results,
            self.distribution,
            str(self.output_dir / "plots"),
        )
        for path in saved:
            print(f"  [OK] {path}")
        return saved

    def export_csv(self, filename: Optional[str] = None) -> str:
        """
        Exporta resultados a CSV.

        Args:
            filename: Nombre del archivo (opcional, se genera automáticamente).

        Returns:
            Ruta del archivo guardado.
        """
        if not self.results:
            raise ValueError("No hay resultados para exportar. Ejecute run_simulations() primero.")

        if filename is None:
            base = self.distribution.name.replace(" ", "_").replace("=", "").replace("²", "2").replace("*", "")
            filename = f"{base}_results.csv"

        filepath = self.output_dir / "data" / filename

        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # Encabezados
            writer.writerow([
                "Distribución", "N", "M", "Eficiencia_Teórica_%",
                "Aceptados", "Rechazados", "Eficiencia_Experimental_%", "Diferencia_%"
            ])
            # Datos
            for result in self.results:
                writer.writerow([
                    result.distribution_name,
                    result.n_candidates,
                    result.m_constant,
                    f"{result.theoretical_efficiency:.2f}",
                    result.accepted_count,
                    result.rejected_count,
                    f"{result.experimental_efficiency:.2f}",
                    f"{result.experimental_efficiency - result.theoretical_efficiency:.2f}",
                ])

        print(f"[OK] Resultados exportados a CSV: {filepath}")
        return str(filepath)

    def export_json(self, filename: Optional[str] = None) -> str:
        """
        Exporta resultados completos a JSON (incluye muestras individuales).

        Args:
            filename: Nombre del archivo (opcional).

        Returns:
            Ruta del archivo guardado.
        """
        if not self.results:
            raise ValueError("No hay resultados para exportar. Ejecute run_simulations() primero.")

        if filename is None:
            base = self.distribution.name.replace(" ", "_").replace("=", "").replace("²", "2").replace("*", "")
            filename = f"{base}_full_results.json"

        filepath = self.output_dir / "data" / filename

        # Preparar datos serializables
        export_data = {
            "distribution": self.distribution.name,
            "m_constant": self.distribution.m_constant,
            "theoretical_efficiency": self.distribution.theoretical_efficiency,
            "candidate_counts": self.candidate_counts,
            "seed": self.seed,
            "summary": self.summary,
            "simulations": [],
        }

        for result in self.results:
            export_data["simulations"].append({
                "n_candidates": result.n_candidates,
                "accepted_count": result.accepted_count,
                "rejected_count": result.rejected_count,
                "experimental_efficiency": result.experimental_efficiency,
                "accepted_samples": result.accepted_samples[:1000],  # Limitar para archivo razonable
                "rejected_samples": result.rejected_samples[:1000],
            })

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)

        print(f"[OK] Resultados completos exportados a JSON: {filepath}")
        return str(filepath)

    def run_complete_workflow(self) -> Dict[str, Any]:
        """
        Ejecuta el flujo completo: simulaciones + gráficas + exportación.

        Returns:
            Diccionario con rutas de archivos generados.
        """
        self.run_simulations()
        plot_files = self.save_plots()
        csv_file = self.export_csv()
        json_file = self.export_json()

        return {
            "plots": plot_files,
            "csv": csv_file,
            "json": json_file,
            "summary": self.summary,
        }


def run_cli_simulation(
    distribution_name: str = "1",
    n_values: Optional[List[int]] = None,
    seed: Optional[int] = 42,
    output_dir: str = "output",
    no_plots: bool = False,
    no_export: bool = False,
) -> SimulationController:
    """
    Función de conveniencia para ejecutar simulación desde CLI.

    Args:
        distribution_name: "1" para f(x)=2x, "2" para f(x)=3x², "both" para ambas.
        n_values: Lista de valores N.
        seed: Semilla aleatoria.
        output_dir: Directorio de salida.
        no_plots: Si True, no genera gráficas.
        no_export: Si True, no exporta CSV/JSON.

    Returns:
        Controlador con resultados.
    """
    # Seleccionar distribución(es)
    if distribution_name == "both":
        distributions = ALL_DISTRIBUTIONS
    elif distribution_name == "2":
        distributions = [DISTRIBUTION_2]
    else:
        distributions = [DISTRIBUTION_1]

    all_controllers = []

    for dist in distributions:
        controller = SimulationController(
            distribution=dist,
            candidate_counts=n_values,
            seed=seed,
            output_dir=output_dir,
        )
        controller.run_simulations()

        if not no_plots:
            controller.save_plots()

        if not no_export:
            controller.export_csv()
            controller.export_json()

        all_controllers.append(controller)

    # Si se ejecutaron ambas, mostrar comparación final
    if len(all_controllers) > 1:
        print("\n" + "="*60)
        print("COMPARACIÓN ENTRE DISTRIBUCIONES")
        print("="*60)
        for c in all_controllers:
            s = c.summary
            print(f"  {s['distribution']}: "
                  f"Ef. Teórica={s['theoretical_efficiency']:.2f}% | "
                  f"Ef. Exp. Promedio={s['mean_experimental_efficiency']:.2f}% | "
                  f"Desv.Std={s['std_experimental_efficiency']:.2f}%")

    return all_controllers[0] if all_controllers else None


def export_results_to_csv(results: List[AcceptanceRejectionResult], filepath: str) -> None:
    """Función standalone para exportar resultados a CSV."""
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Distribución", "N", "M", "Eficiencia_Teórica_%",
            "Aceptados", "Rechazados", "Eficiencia_Experimental_%", "Diferencia_%"
        ])
        for result in results:
            writer.writerow([
                result.distribution_name,
                result.n_candidates,
                result.m_constant,
                f"{result.theoretical_efficiency:.2f}",
                result.accepted_count,
                result.rejected_count,
                f"{result.experimental_efficiency:.2f}",
                f"{result.experimental_efficiency - result.theoretical_efficiency:.2f}",
            ])


def export_results_to_json(results: List[AcceptanceRejectionResult], filepath: str, distribution: DistributionPair) -> None:
    """Función standalone para exportar resultados a JSON."""
    export_data = {
        "distribution": distribution.name,
        "m_constant": distribution.m_constant,
        "theoretical_efficiency": distribution.theoretical_efficiency,
        "simulations": [
            {
                "n_candidates": r.n_candidates,
                "accepted_count": r.accepted_count,
                "rejected_count": r.rejected_count,
                "experimental_efficiency": r.experimental_efficiency,
                "accepted_samples": r.accepted_samples[:1000],
                "rejected_samples": r.rejected_samples[:1000],
            }
            for r in results
        ],
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)