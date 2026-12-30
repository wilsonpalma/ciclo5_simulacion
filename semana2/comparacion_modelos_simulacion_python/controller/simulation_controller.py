"""
Controlador principal que coordina la ejecución de simulaciones y visualización.
Actúa como intermediario entre los modelos (model) y la vista (view).
"""
from typing import List, Dict, Any, Optional
import numpy as np

from model import (
    DeterministicModel, 
    DiscreteModel, 
    StochasticModel, 
    ContinuousModel,
    BaseModel,
    SimulationResult
)
from view import SimulationPlotter


class SimulationController:
    """
    Controlador que gestiona la ejecución de los cuatro modelos de simulación
    y la generación de gráficas comparativas.
    """
    
    def __init__(self):
        # Instanciar los cuatro modelos
        self.models: Dict[str, BaseModel] = {
            "deterministic": DeterministicModel(),
            "discrete": DiscreteModel(),
            "stochastic": StochasticModel(),
            "continuous": ContinuousModel(),
        }
        self.plotter = SimulationPlotter()
        self.results: List[SimulationResult] = []
    
    def get_model(self, model_key: str) -> Optional[BaseModel]:
        """Obtiene un modelo por su clave."""
        return self.models.get(model_key)
    
    def list_models(self) -> List[str]:
        """Retorna la lista de modelos disponibles."""
        return list(self.models.keys())
    
    def run_single_model(self, model_key: str, **params) -> Optional[SimulationResult]:
        """
        Ejecuta un solo modelo con los parámetros dados.
        
        Args:
            model_key: Clave del modelo ('deterministic', 'discrete', 'stochastic', 'continuous')
            **params: Parámetros del modelo
            
        Returns:
            SimulationResult o None si el modelo no existe
        """
        model = self.get_model(model_key)
        if model is None:
            print(f"Modelo '{model_key}' no encontrado. Disponibles: {self.list_models()}")
            return None
        
        try:
            result = model.simulate(**params)
            return result
        except Exception as e:
            print(f"Error al ejecutar {model_key}: {e}")
            return None
    
    def run_all_models(self, **common_params) -> List[SimulationResult]:
        """
        Ejecuta los cuatro modelos con parámetros comunes.
        
        Args:
            **common_params: Parámetros compartidos (P0, r, time, sigma, dt, etc.)
            
        Returns:
            Lista de SimulationResult de todos los modelos
        """
        self.results = []
        
        # Parámetros específicos por modelo (algunos modelos necesitan parámetros extra)
        model_params = {
            "deterministic": {k: v for k, v in common_params.items() if k in ["P0", "r", "time", "num_points"]},
            "discrete": {k: v for k, v in common_params.items() if k in ["P0", "r", "time"]},
            "stochastic": {k: v for k, v in common_params.items() if k in ["P0", "r", "sigma", "time", "seed"]},
            "continuous": {k: v for k, v in common_params.items() if k in ["P0", "r", "time", "dt"]},
        }
        
        for key, model in self.models.items():
            params = model_params[key]
            try:
                result = model.simulate(**params)
                self.results.append(result)
                print(f"[OK] {result.model_name} completado ({len(result.time)} puntos)")
            except Exception as e:
                print(f"[ERROR] Error en {key}: {e}")
        
        return self.results
    
    def plot_comparison(self, results: List[SimulationResult] = None, 
                       title: str = "Comparación de Modelos de Crecimiento Poblacional",
                       save_path: str = None) -> None:
        """
        Genera y muestra la gráfica comparativa.
        
        Args:
            results: Lista de resultados (usa self.results si es None)
            title: Título de la gráfica
            save_path: Ruta para guardar la imagen (opcional)
        """
        if results is None:
            results = self.results
        
        if not results:
            print("No hay resultados para graficar. Ejecute run_all_models() primero.")
            return
        
        fig = self.plotter.plot_comparison(results, title=title)
        
        if save_path:
            self.plotter.save_figure(fig, save_path)
        
        self.plotter.show()
    
    def plot_individual_results(self, results: List[SimulationResult] = None) -> None:
        """Genera gráficas individuales para cada resultado."""
        if results is None:
            results = self.results
        
        for result in results:
            fig = self.plotter.plot_individual(result)
            self.plotter.show()
    
    def estimate_growth_rate(self, data: List[float]) -> float:
        """
        Estima la tasa de crecimiento r a partir de datos observados.
        Usa regresión lineal en log(población) vs tiempo.
        
        Args:
            data: Lista de valores de población observados
            
        Returns:
            Tasa de crecimiento estimada r
        """
        if len(data) < 2:
            raise ValueError("Se necesitan al menos 2 puntos de datos")
        
        time = np.arange(len(data))
        log_pop = np.log(np.array(data))
        
        # Regresión lineal: log(P) = log(P0) + r*t
        # Pendiente = r
        A = np.vstack([time, np.ones(len(time))]).T
        r, log_P0 = np.linalg.lstsq(A, log_pop, rcond=None)[0]
        
        return float(r)
    
    def run_with_sample_data(self, data: List[float] = None, 
                            time_total: float = 6, 
                            sigma: float = 50,
                            dt: float = 0.1,
                            seed: int = 42) -> List[SimulationResult]:
        """
        Ejecuta la simulación completa usando los datos de ejemplo del enunciado.
        
        Args:
            data: Datos de población observados (default: [1000, 1100, 1250, 1400, 1600, 1850, 2100])
            time_total: Tiempo total de simulación
            sigma: Nivel de ruido para modelo estocástico
            dt: Paso de tiempo para modelo continuo
            seed: Semilla para reproducibilidad
            
        Returns:
            Lista de resultados de todos los modelos
        """
        if data is None:
            data = [1000, 1100, 1250, 1400, 1600, 1850, 2100]
        
        # Estimar P0 y r a partir de los datos
        P0 = data[0]
        r = self.estimate_growth_rate(data)
        
        print(f"Parámetros estimados: P0={P0}, r={r:.4f}")
        print(f"Datos de entrada: {data}")
        print("-" * 50)
        
        # Parámetros comunes
        params = {
            "P0": P0,
            "r": r,
            "time": time_total,
            "sigma": sigma,
            "dt": dt,
            "seed": seed,
            "num_points": 100
        }
        
        return self.run_all_models(**params)


def main():
    """Función principal para ejecutar la simulación completa."""
    controller = SimulationController()
    
    # Datos del enunciado
    sample_data = [1000, 1100, 1250, 1400, 1600, 1850, 2100]
    
    # Ejecutar todos los modelos
    results = controller.run_with_sample_data(sample_data)
    
    # Mostrar comparación
    controller.plot_comparison(
        results, 
        title="Comparación de Modelos: Determinista, Discreto, Estocástico y Continuo",
        save_path="comparacion_modelos.png"
    )
    
    # Imprimir resumen de resultados
    print("\n" + "=" * 60)
    print("RESUMEN DE RESULTADOS")
    print("=" * 60)
    for result in results:
        print(f"\n{result.model_name}:")
        print(f"  Población final: {result.population[-1]:.2f}")
        print(f"  Parámetros: {result.parameters}")


if __name__ == "__main__":
    main()