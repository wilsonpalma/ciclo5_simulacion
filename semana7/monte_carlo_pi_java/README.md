# Monte Carlo Pi Estimator (Java)

Simulación del método de Monte Carlo para estimar el valor de π mediante muestreo aleatorio. Implementación en Java con arquitectura MVC.

## Descripción

Este proyecto implementa el método de Monte Carlo para aproximar numéricamente el valor de π. El algoritmo genera puntos aleatorios uniformemente distribuidos en un cuadrado de lado 2 (centrado en el origen) y cuenta cuántos caen dentro del círculo unitario inscrito. La proporción de puntos dentro del círculo se acerca a π/4 a medida que aumenta el número de muestras.

**Fórmula:** π ≈ 4 × (puntos_dentro / total_puntos)

## Estructura del Proyecto (Arquitectura MVC)

```
monte_carlo_java/
├── Main.java                    # Punto de entrada
├── README.md                    # Este archivo
├── model/                       # Modelo - Lógica de simulación
│   ├── MonteCarloPi.java       # Algoritmo principal Monte Carlo
│   ├── ResultadoExperimento.java # Clase de datos para resultados
│   └── Statistics.java         # Funciones estadísticas y formateo
├── view/                        # Vista - Interfaz de usuario (consola)
│   └── VistaConsola.java       # Salida por terminal
└── controller/                  # Controlador - Orquestación
    └── ControladorSimulacion.java # Flujo principal
```

## Tecnologías

- **Java 11+** (usa `var`, `List.of`, `String.repeat`, etc.)
- Sin dependencias externas (solo JDK estándar)

## Compilación y Ejecución

### Compilar
```bash
# Desde la carpeta monte_carlo_java
javac -d out $(find . -name "*.java")
```

### Ejecutar
```bash
# Básico
java -cp out Main

# Reproducible (semilla fija)
java -cp out Main --semilla 42

# Tamaños personalizados
java -cp out Main --tamanos 1000 5000 10000 50000 100000

# Ver ayuda
java -cp out Main --ayuda
```

### Script rápido (Windows PowerShell)
```ps1
# Compilar y ejecutar en un paso
javac -d out *.java model/*.java view/*.java controller/*.java; java -cp out Main --semilla 42
```

### Script rápido (Linux/Mac)
```bash
#!/bin/bash
javac -d out $(find . -name "*.java")
java -cp out Main --semilla 42
```

## Resultados Esperados

El programa ejecuta el experimento con 4 tamaños de muestra por defecto:
- 1,000 puntos
- 10,000 puntos  
- 100,000 puntos
- 1,000,000 puntos

Para cada uno muestra:
- Estimación de π
- Error absoluto respecto al valor real
- Tiempo de ejecución en Java

## Preguntas de Control (Guía de la Práctica)

1. **¿Qué es Monte Carlo?**  
   Método computacional que usa muestreo aleatorio repetido para obtener resultados numéricos.

2. **¿Por qué el error disminuye al aumentar las muestras?**  
   Por la Ley de los Grandes Números: el promedio de muestras converge al valor esperado. El error decrece como ~1/√N.

3. **¿Qué relación existe entre precisión y costo computacional?**  
   Reducir el error a la mitad requiere cuadruplicar las muestras (costo O(N)). Hay un trade-off: más precisión = más tiempo.

4. **¿Qué diferencias se observaron entre Python y Java?**  
   Java suele ser más rápido en bucles numéricos puros por compilación JIT. Python es más lento pero más conciso. La diferencia se nota en N=1,000,000.

5. **¿En qué otros problemas puede utilizarse Monte Carlo?**  
   Integración numérica, optimización, simulación de sistemas físicos/financieros, pricing de opciones, análisis de riesgo, renderizado (path tracing).

## Ejemplo de Salida

```
======================================================================
  SIMULACION MONTE CARLO - ESTIMACION DE pi (JAVA)
  Practica 07 - Simulacion (Ciclo 5)
======================================================================

Configuracion del experimento:
  Tamanos de muestra: 1.000, 10.000, 100.000, 1.000.000
  Semilla: 42 (resultados reproducibles)

Iniciando simulaciones...

  [1/4] Ejecutando con N = 1.000... pi ~ 3.180000 | Error = 0.038407 | Tiempo = 1.23 ms
  [2/4] Ejecutando con N = 10.000... pi ~ 3.135600 | Error = 0.005993 | Tiempo = 4.56 ms
  [3/4] Ejecutando con N = 100.000... pi ~ 3.141520 | Error = 0.000073 | Tiempo = 32.14 ms
  [4/4] Ejecutando con N = 1.000.000... pi ~ 3.140004 | Error = 0.001589 | Tiempo = 289.67 ms

RESULTADOS FINALES
----------------------------------------------------------------------
| N (puntos) | pi estimado | Error absoluto | Tiempo Java |
|------------|------------|----------------|-------------|
| 1.000      | 3.180000   | 0.038407       | 1.23 ms     |
| 10.000     | 3.135600   | 0.005993       | 4.56 ms     |
| 100.000    | 3.141520   | 0.000073       | 32.14 ms    |
| 1.000.000  | 3.140004   | 0.001589       | 289.67 ms   |

ANALISIS DE CONVERGENCIA
----------------------------------------------------------------------
  Mejor aproximacion: N = 100.000
  pi ~ 3.141520 (error = 0.000073)
  El error NO disminuye monotonamente (comportamiento estocastico)

PREGUNTAS DE CONTROL
----------------------------------------------------------------------
  1. Que es Monte Carlo?
  2. Por que el error disminuye al aumentar las muestras?
  3. Que relacion existe entre precision y costo computacional?
  4. Que diferencias se observaron entre Python y Java?
  5. En que otros problemas puede utilizarse Monte Carlo?

======================================================================
  Simulacion completada.
======================================================================
```

## Declaración de Uso de IA

Se utilizó IA generativa (Nemotron 3 Ultra / ChatGPT / Claude) para:
- Generar el esqueleto/estructura base de la arquitectura MVC en Java: estructura de paquetes, clases del modelo (MonteCarloPi, ResultadoExperimento, Statistics), vista de consola y controlador con docstrings
- Generar la estructura base equivalente en Python con la misma arquitectura MVC
- Consultar conceptos teóricos del método Monte Carlo y fórmula de estimación de π
- Redactar la documentación base del README (estructura, compilación, ejecución, preguntas de control)

El estudiante revisó, compiló, probó, completó la lógica, corrigió y validó todo el código entregado; verificó que ambas versiones (Java y Python) producen resultados consistentes con la misma semilla; y confirmó el cumplimiento de los requisitos de la guía (tamaños de muestra, métricas, preguntas de control).

**Prompt principal utilizado para la generación de código:**
> Genera la estructura base (esqueleto) en Java para Monte Carlo π con arquitectura MVC (model/view/controller). Tamaños de muestra: 1000, 10000, 100000, 1000000. Solo realiza un esqueleto/estructura base: carpetas, clases principales con docstrings, README base. El estudiante implementará la lógica de Monte Carlo (π estimado, error absoluto, tiempo, análisis convergencia, 5 preguntas control). Sin gráficos, solo consola. Java 11+, sin dependencias externas.

## Autor

Wilson Patricio Palma Samaniego - Simulación (Ciclo 5 - UNL)

Trabajo individual (práctica calificada individual, no grupal).

## Licencia

Proyecto académico para fines educativos.