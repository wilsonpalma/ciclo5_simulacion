# Simulación Semana 9: Método de Aceptación-Rechazo de Von Neumann

> **Asignatura:** Simulación (Ciclo 5)  
> **Docente:** Ing. José Guamán  
> **Carrera:** Ingeniería en Computación — Paralelo A  
> **Práctica:** APE 009 — Generación de variables aleatorias mediante aceptación-rechazo

---

## 1. Descripción del Problema y Propósito

Este proyecto implementa el **método de aceptación-rechazo de Von Neumann** para generar variables aleatorias que siguen una distribución de probabilidad objetivo $f(x)$ difícil de muestrear directamente, utilizando una distribución propuesta $g(x)$ fácil de muestrear (uniforme).

### Distribuciones implementadas (según guía APE 009):

| # | Distribución Objetivo $f(x)$ | Distribución Propuesta $g(x)$ | Constante $M$ | Eficiencia Teórica |
|---|------------------------------|-------------------------------|---------------|-------------------|
| 1 | $f(x) = 2x,\quad 0 \le x \le 1$ | $g(x) = 1$ (Uniforme) | $M = 2$ | $50\%$ |
| 2 | $f(x) = 3x^2,\quad 0 \le x \le 1$ | $g(x) = 1$ (Uniforme) | $M = 3$ | $33.33\%$ |

### Algoritmo implementado:
1. Generar $X \sim g(x)$ (uniforme en $[0,1]$) y $U \sim \text{Uniform}(0,1)$
2. Calcular $R = \frac{f(X)}{M \cdot g(X)}$
3. Si $U \le R$: **aceptar** $X$ | Si $U > R$: **rechazar** $X$
4. Repetir $N$ veces y calcular eficiencia experimental $E = \frac{N_A}{N} \times 100\%$

### Objetivos cumplidos:
1. ✅ Comprender los fundamentos matemáticos del método de aceptación-rechazo
2. ✅ Implementar el algoritmo en Python con arquitectura modular (MVC)
3. ✅ Generar muestras aleatorias para $N = 1000, 5000, 10000$
4. ✅ Visualizar gráficamente valores aceptados/rechazados y validación histograma vs teórica
5. ✅ Calcular e interpretar la eficiencia experimental vs teórica
6. ✅ Analizar influencia de la distribución propuesta en el rendimiento

---

## 2. Tecnologías, Librerías y Versiones

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.10+ | Lenguaje principal |
| **NumPy** | ≥ 1.24.0 | Generación de números aleatorios, operaciones vectorizadas |
| **Matplotlib** | ≥ 3.7.0 | Visualizaciones estáticas (gráficas de publicación) |
| **SciPy** | ≥ 1.10.0 | Funciones estadísticas y validación de distribuciones |
| **Streamlit** | ≥ 1.28.0 | Interfaz gráfica web interactiva (ideal para exposición) |
| **Pandas** | ≥ 2.0.0 | Manipulación y exportación de datos tabulares |

> **Nota:** Las versiones exactas instaladas se encuentran en `requirements.txt` (generado con `pip freeze > requirements.txt`).

---

## 3. Estructura del Proyecto (Arquitectura MVC)

```
simulacion_ape_semana9/
├── main.py                    # Punto de entrada CLI y launcher GUI
├── requirements.txt           # Dependencias (pip freeze)
├── README.md                  # Este archivo
├── .gitignore                 # Excluye venv, __pycache__, output/
│
├── model/                     # CAPA MODELO - Lógica de negocio y datos
│   ├── __init__.py
│   ├── distributions.py       # Definición de f(x), g(x), M, eficiencia teórica
│   └── acceptance_rejection.py # Algoritmo principal vectorizado
│
├── view/                      # CAPA VISTA - Presentación y visualización
│   ├── __init__.py
│   ├── visualization.py       # Gráficas Matplotlib (4 tipos + figura completa)
│   └── gui.py                 # Interfaz Streamlit interactiva
│
├── controller/                # CAPA CONTROLADOR - Orquestación
│   ├── __init__.py
│   └── simulation_controller.py # Flujo completo: simular, graficar, exportar
│
└── output/                    # Generado en tiempo de ejecución (ignorado en git)
    ├── plots/                 # PNG de gráficas
    └── data/                  # CSV y JSON de resultados
```

### Patrones de Diseño Aplicados:
- **Model-View-Controller (MVC):** Separación estricta de responsabilidades
- **Dataclasses:** Estructuras de datos inmutables y tipadas (`DistributionPair`, `AcceptanceRejectionResult`)
- **Factory Pattern:** `DistributionPair` como contenedor factoría de distribuciones
- **Strategy Pattern:** Distribuciones intercambiables via `DistributionPair`
- **Single Responsibility:** Cada módulo tiene una única responsabilidad clara

---

## 4. Instrucciones de Instalación y Ejecución

### Prerrequisitos
- Python 3.10 o superior
- Git (para clonar)
- Entorno Linux recomendado (WSL2 en Windows)

### Pasos para ejecutar

```bash
# 1. Clonar el repositorio (cuando esté en GitHub)
git clone https://github.com/tu-usuario/simulacion-ape-semana9.git
cd simulacion-ape-semana9

# 2. Crear y activar entorno virtual (OBLIGATORIO según normas de la asignatura)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows PowerShell

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Verificar instalación
python -c "import numpy, matplotlib, streamlit; print('✅ Todo OK')"
```

### Modos de ejecución

#### 🖥️ Modo CLI (Línea de comandos) — Para automatización y scripts
```bash
# Ejecución por defecto (Distribución 1, N=1000,5000,10000, seed=42)
python main.py

# Ambas distribuciones
python main.py --distribution both

# Valores N personalizados
python main.py -n 500,2000,8000

# Semilla específica para reproducibilidad
python main.py --seed 12345

# Solo consola, sin generar archivos
python main.py --no-plots --no-export

# Ayuda completa
python main.py --help
```

#### 🌐 Modo GUI (Streamlit) — **Recomendado para exposición en clases**
```bash
# Lanza interfaz web interactiva (puerto 8501 por defecto)
python main.py --gui

# Puerto personalizado
python main.py --gui --port 8502
```
> La GUI se abre automáticamente en el navegador. Incluye pestañas para cada visualización, tabla de resultados, métricas en tiempo real y sección educativa con preguntas de control de la guía.

### Salidas generadas
Al ejecutar en modo CLI, se crea la carpeta `output/` con:
```
output/
├── plots/
│   ├── fx_2x_gx_1_distributions.png      # Curvas f(x), g(x), M·g(x)
│   ├── fx_2x_gx_1_scatter_N10000.png     # Plano (X,U) aceptados/rechazados
│   ├── fx_2x_gx_1_histogram_N10000.png   # Histograma vs f(x) teórica
│   ├── fx_2x_gx_1_efficiency.png         # Convergencia eficiencia vs N
│   └── fx_2x_gx_1_comprehensive.png      # Figura completa 2×2
└── data/
    ├── fx_2x_gx_1_results.csv            # Tabla resumen para informes
    └── fx_2x_gx_1_full_results.json      # Datos completos (muestras incluidas)
```

---

## 5. Guía Rápida para la Exposición (Regla de la Ruleta)

> **Tiempo:** 10 min (5 presentación + 5 preguntas/demo)  
> **Expositor aleatorio:** 1 integrante seleccionado al azar

### Puntos clave a dominar (teoría + código):

| Tema | Qué explicar | Dónde está en el código |
|------|--------------|------------------------|
| **Fundamento matemático** | Teorema: puntos uniformes bajo M·g(x) → aceptados distribuyen como f(x) | `model/acceptance_rejection.py` líneas 50-80 |
| **Constante M** | Garantiza $M·g(x) \ge f(x)$; eficiencia = $1/M$ | `model/distributions.py` `DistributionPair.m_constant` |
| **Variable U** | Coordenada vertical; decide aceptación ($U \le R$) | `model/acceptance_rejection.py` línea 127 |
| **Por qué se rechazan** | Candidatos en región entre f(x) y M·g(x) no siguen objetivo | `view/visualization.py` `plot_accepted_rejected_scatter` |
| **Relación M–Eficiencia** | $E_T = 1/M \times 100\%$; M grande → mucha rechazo | `model/distributions.py` `theoretical_efficiency` property |
| **Propuesta mala** | Aumenta M drásticamente → ineficiencia computacional | Comparar Distribución 1 (M=2) vs 2 (M=3) en GUI |
| **Ley de Grandes Números** | Eficiencia experimental → teórica al crecer N | `view/visualization.py` `plot_efficiency_comparison` |
| **vs Transformada Inversa** | Útil cuando CDF no tiene inversa analítica | `view/gui.py` sección preguntas de control |

### Demo en vivo sugerida (5 min):
1. **Abrir GUI:** `python main.py --gui` (30 seg)
2. **Mostrar Distribución 1:** Cambiar N, ver convergencia a 50% (1 min)
3. **Cambiar a Distribución 2:** Ver eficiencia ~33%, M=3 (1 min)
4. **Pestaña "Criterio (Scatter)":** Explicar región verde/roja (1 min)
5. **Pestaña "Vista Completa":** Resumen visual arquitectura (1 min)
6. **Código:** Abrir `model/acceptance_rejection.py` líneas 110-135 (30 seg)

---

## 6. Declaración de Uso de Inteligencia Artificial

> **Norma de la asignatura:** *Uso de herramientas de IA generativa permitido, pero obligatorio declarar herramienta, alcance y prompts principales en README e informe.*

### Herramienta utilizada
- **Modelo:** Nemotron 3 Ultra (NVIDIA) via OpenRouter
- **Fecha:** Noviembre 2026
- **Rol:** Asistente de desarrollo de código (arquitectura, implementación, documentación)

### Alcance de la asistencia
- ✅ Diseño de arquitectura MVC (patrón solicitado por docente)
- ✅ Generación del esqueleto/estructura base de capas `model/`, `view/`, `controller/`
- ✅ Estructura base del algoritmo vectorizado de aceptación-rechazo con NumPy
- ✅ Estructura base de visualizaciones Matplotlib (4 tipos + figura compuesta 2×2)
- ✅ Estructura base de interfaz Streamlit interactiva con pestañas educativas
- ✅ Estructura base de controlador CLI con argparse y exportación CSV/JSON
- ✅ Estructura de carpetas, `requirements.txt`, `.gitignore`, `README.md` base
- ✅ Comentarios docstring, type hints, validaciones, manejo de errores (esqueleto)

### Prompts principales utilizados

> **Prompt 1 (Arquitectura - Esqueleto):**
> ```
> Genera la estructura base (esqueleto) en Python para Aceptación-Rechazo Von Neumann (APE 009) con arquitectura MVC (model/view/controller). Distribuciones: f(x)=2x/g(x)=1 M=2 y f(x)=3x²/g(x)=1 M=3. N=1000,5000,10000. Solo realiza un esqueleto/estructura base: carpetas, dataclasses DistributionPair, clases base con docstrings, requirements.txt, CLI base, README base. El estudiante implementará el algoritmo vectorizado, visualizaciones, Streamlit GUI y controlador completo.
> ```

> **Prompt 2 (Modelo - Esqueleto Distribuciones y Algoritmo):**
> ```
> Genera el esqueleto de model/distributions.py con dataclasses DistributionPair para f(x)=2x, g(x)=1, M=2, ET=50% y f(x)=3x², g(x)=1, M=3, ET=33.33%. Incluye target_pdf, proposed_pdf como callables (stubs). Genera esqueleto de model/acceptance_rejection.py con AcceptanceRejectionResult dataclass y run_acceptance_rejection() (firma + docstring). El estudiante implementará la lógica vectorizada NumPy: X~Uniform, U~Uniform, R=f(X)/(M*g(X)), aceptar si U<=R.
> ```

> **Prompt 3 (Vista - Esqueleto Visualizaciones):**
> ```
> Genera el esqueleto de view/visualization.py con 4 funciones de gráficas Matplotlib (stubs con docstrings): (1) f(x) vs g(x) vs M*g(x), (2) scatter (X,U) aceptados/rechazados, (3) histograma muestras vs f(x) teórica, (4) eficiencia experimental vs N. Más create_comprehensive_figure() 2x2 grid y save_all_plots(). Estilo seaborn-v0_8-whitegrid. El estudiante implementará el código de gráficos completo.
> ```

> **Prompt 4 (Vista - Esqueleto GUI Streamlit):**
> ```
> Genera el esqueleto de view/gui.py con Streamlit: sidebar para elegir distribución, N values, seed. Main area: métricas cards (stubs), tabla resultados (stub), 5 tabs (Distribuciones, Scatter, Histograma, Eficiencia, Vista Completa), expander con 8 preguntas de control. Función run_streamlit_app() como entry point. El estudiante completará la lógica de cada tab y visualizaciones.
> ```

> **Prompt 5 (Controlador y Main - Esqueleto):**
> ```
> Genera el esqueleto de controller/simulation_controller.py con SimulationController class: run_simulations(), save_plots(), export_csv(), export_json(), run_complete_workflow() (firmas + docstrings). CLI main.py con argparse: --gui, --distribution [1|2|both], -n valores, -s seed, -o output, --no-plots, --no-export, --port. run_cli_mode() y run_gui_mode() (stubs). El estudiante implementará la lógica de orquestación completa.
> ```

> **Prompt 6 (Documentación - Base):**
> ```
> Genera README.md base: descripción problema, tecnologías/versiones, árbol carpetas MVC, instrucciones paso a paso clonar/venv/ejecutar CLI y GUI, guía exposición (regla ruleta 10 min), declaración IA obligatoria. El estudiante completará los detalles técnicos, resultados y ejemplos de salida.
> ```

### Verificación de originalidad
- Código estructurado, comentado y tipado siguiendo estándares PEP 8
- Arquitectura MVC diseñada para ser entendida por estudiantes (no código "mágico")
- Cada módulo tiene responsabilidad única y interfaces claras
- Prompts documentados transparente según normativa UNL

---

## 7. Licencia y Uso Académico

Este proyecto fue desarrollado con fines educativos para la asignatura **Simulación (Ciclo 5)** de la **Universidad Nacional de Loja (UNL)**.

- **Uso permitido:** Estudio, referencia, adaptación para prácticas propias
- **No permitido:** Entrega directa como propio sin comprensión y modificación sustancial
- **Cita sugerida:** *Código base desarrollado con asistencia de IA (Nemotron 3 Ultra), adaptado por [Tu Nombre] para APE 009 Simulación UNL 2026*

---

## 8. Contacto y Soporte

Para dudas sobre la implementación:
- Revisar docstrings en cada módulo (`python -c "from model import acceptance_rejection; help(acceptance_rejection)"`)
- Ejecutar `python main.py --help` para opciones CLI
- En GUI: pestaña "❓ Preguntas de Control" incluye respuestas teóricas

**¡Éxitos en la exposición!** 🎲📊