"""Funciones estadisticas y de formateo para el experimento Monte Carlo."""
import math
from typing import List
from .monte_carlo import ResultadoExperimento


PI_REAL = math.pi


def calcular_error_absoluto(valor_estimado: float, valor_real: float = PI_REAL) -> float:
    """
    Calcula el error absoluto entre un valor estimado y el real.
    
    Args:
        valor_estimado: Valor obtenido por la simulacion.
        valor_real: Valor de referencia (por defecto pi).
        
    Returns:
        Error absoluto |estimado - real|.
    """
    return abs(valor_estimado - valor_real)


def calcular_error_relativo(valor_estimado: float, valor_real: float = PI_REAL) -> float:
    """
    Calcula el error relativo porcentual.
    
    Args:
        valor_estimado: Valor obtenido por la simulacion.
        valor_real: Valor de referencia.
        
    Returns:
        Error relativo en porcentaje.
    """
    if valor_real == 0:
        return float('inf')
    return abs(valor_estimado - valor_real) / abs(valor_real) * 100


def formatear_tiempo(segundos: float) -> str:
    """
    Formatea un tiempo en segundos a una representacion legible.
    
    Args:
        segundos: Tiempo en segundos.
        
    Returns:
        String formateado (ej: "1.23 ms", "0.45 s", "2.34 min").
    """
    if segundos < 0.001:
        return f"{segundos * 1_000_000:.2f} us"
    elif segundos < 1:
        return f"{segundos * 1000:.2f} ms"
    elif segundos < 60:
        return f"{segundos:.4f} s"
    else:
        minutos = segundos / 60
        return f"{minutos:.2f} min"


def formatear_numero(numero: int) -> str:
    """
    Formatea un numero entero con separadores de miles.
    
    Args:
        numero: Entero a formatear.
        
    Returns:
        String con separadores (ej: "1.000.000").
    """
    return f"{numero:,}".replace(",", ".")


def analizar_convergencia(resultados: List[ResultadoExperimento]) -> dict:
    """
    Analiza la convergencia de los resultados.
    
    Args:
        resultados: Lista de resultados ordenados por tamano de muestra.
        
    Returns:
        Diccionario con analisis de convergencia.
    """
    if not resultados:
        return {}
    
    errores = [r.error_absoluto for r in resultados]
    tamanos = [r.n_puntos for r in resultados]
    
    # Verificar si el error disminuye en general
    error_disminuye = all(errores[i] >= errores[i+1] for i in range(len(errores)-1))
    
    # Mejor aproximacion (menor error)
    mejor_idx = errores.index(min(errores))
    mejor_resultado = resultados[mejor_idx]
    
    return {
        "error_disminuye_monotonamente": error_disminuye,
        "mejor_aproximacion": mejor_resultado,
        "errores": errores,
        "tamanos": tamanos
    }


def imprimir_tabla_resultados(resultados: List[ResultadoExperimento]) -> str:
    """
    Genera una tabla formateada con los resultados.
    
    Args:
        resultados: Lista de resultados del experimento.
        
    Returns:
        String con la tabla en formato markdown.
    """
    lineas = []
    lineas.append("| N (puntos) | pi estimado | Error absoluto | Tiempo Python |")
    lineas.append("|------------|------------|----------------|---------------|")
    
    for r in resultados:
        n_str = formatear_numero(r.n_puntos)
        pi_str = f"{r.pi_estimado:.6f}"
        error_str = f"{r.error_absoluto:.6f}"
        tiempo_str = formatear_tiempo(r.tiempo_ejecucion)
        lineas.append(f"| {n_str} | {pi_str} | {error_str} | {tiempo_str} |")
    
    return "\n".join(lineas)