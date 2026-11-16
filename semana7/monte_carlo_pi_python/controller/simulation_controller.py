"""Controlador principal - Orquesta modelo, vista y flujo del programa."""
from typing import List, Optional
from model.monte_carlo import MonteCarloPi, ResultadoExperimento, crear_experimento
from model.statistics import analizar_convergencia
from view.console_view import VistaConsola


class ControladorSimulacion:
    """
    Controlador que coordina la ejecucion completa del experimento Monte Carlo.
    
    Responsabilidades:
    - Configurar el experimento
    - Ejecutar la simulacion usando el modelo
    - Mostrar resultados usando la vista
    """
    
    TAMANOS_MUESTRA_POR_DEFECTO = [1000, 10000, 100000, 1000000]
    
    def __init__(self, semilla: Optional[int] = None, 
                 tamanos_muestra: Optional[List[int]] = None):
        """
        Inicializa el controlador.
        
        Args:
            semilla: Semilla para reproducibilidad (None = aleatorio).
            tamanos_muestra: Lista de tamanos de muestra a probar.
        """
        self.semilla = semilla
        self.tamanos_muestra = tamanos_muestra or self.TAMANOS_MUESTRA_POR_DEFECTO
        
        # Componentes MVC
        self.modelo: MonteCarloPi = None
        self.vista_consola: VistaConsola = VistaConsola()
        
        # Resultados
        self.resultados: List[ResultadoExperimento] = []
    
    def inicializar(self):
        """Inicializa el modelo y muestra configuracion."""
        self.modelo = crear_experimento(self.semilla)
        self.vista_consola.mostrar_bienvenida()
        self.vista_consola.mostrar_configuracion(self.tamanos_muestra, self.semilla)
    
    def ejecutar(self) -> List[ResultadoExperimento]:
        """
        Ejecuta el experimento completo para todos los tamanos de muestra.
        
        Returns:
            Lista de resultados de cada ejecucion.
        """
        print("Iniciando simulaciones...")
        print()
        
        total = len(self.tamanos_muestra)
        for i, n in enumerate(self.tamanos_muestra, 1):
            self.vista_consola.mostrar_progreso(i, total, n)
            
            # Ejecutar experimento
            resultado = self.modelo.ejecutar_experimento(n)
            self.resultados.append(resultado)
            
            # Mostrar resultado inmediato
            self.vista_consola.mostrar_resultado_individual(resultado)
        
        return self.resultados
    
    def mostrar_resultados(self):
        """Muestra la tabla de resultados y analisis."""
        self.vista_consola.mostrar_tabla_resultados(self.resultados)
        
        analisis = analizar_convergencia(self.resultados)
        self.vista_consola.mostrar_analisis(analisis)
        
        self.vista_consola.mostrar_preguntas_control()
    
    def finalizar(self):
        """Finaliza la ejecucion."""
        self.vista_consola.mostrar_despedida()
    
    def ejecutar_completo(self) -> List[ResultadoExperimento]:
        """
        Ejecuta el flujo completo: inicializar -> ejecutar -> mostrar -> finalizar.
        
        Returns:
            Lista de resultados finales.
        """
        self.inicializar()
        self.ejecutar()
        self.mostrar_resultados()
        self.finalizar()
        return self.resultados