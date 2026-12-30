# Comparación de Modelos de Simulación - Práctica 02

**Asignatura:** Simulación  
**Ciclo:** 5  
**Universidad:** UNL - Ingeniería en Computación  
**Docente:** Ing. José Guamán  

---

## 1. Descripción del Problema y Propósito

Este proyecto implementa y compara **cuatro paradigmas de simulación** para el crecimiento poblacional, tal como se solicita en la *Guía de Actividades Práctico-Experimentales Nro. 002*:

| Modelo | Tipo | Ecuación | Característica Principal |
|--------|------|----------|-------------------------|
| **Determinista** | Continuo | P(t) = P₀·e^(r·t) | Sin aleatoriedad, crecimiento exponencial puro |
| **Discreto** | Discreto | P_{n+1} = P_n + r·P_n | Cambios en intervalos de tiempo definidos |
| **Estocástico** | Discreto + Aleatorio | P_{n+1} = P_n + r·P_n + N(0,σ) | Incorpora ruido gaussiano |
| **Continuo (Euler)** | Continuo numérico | P_{n+1} = P_n + dt·(r·P_n) | Aproximación numérica por método de Euler |

**Objetivos de la práctica:**
1. Implementar un modelo determinista y uno estocástico.
2. Comparar modelos discretos y continuos.
3. Analizar el efecto de la aleatoriedad sobre los resultados.

**Datos de entrada:** `[1000, 1100, 1250, 1400, 1600, 1850, 2100]` (población observada en 7 períodos)

---

## 2. Tecnologías, Librerías y Versiones

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.10+ | Lenguaje principal |
| **NumPy** | ≥1.24.0 | Cálculos numéricos, arrays, aleatoriedad |
| **Matplotlib** | ≥3.7.0 | Visualización y gráficas comparativas |
| **SciPy** | ≥1.10.0 | Regresión lineal para estimar parámetros |
| **Pandas** | ≥2.0.0 | Manipulación de datos (opcional, para extensiones) |

> **Nota:** Las versiones exactas instaladas se encuentran en `requirements.txt`.

---

## 3. Instrucciones de Instalación y Ejecución

### Prerrequisitos
- Python 3.10 o superior
- Sistema operativo Linux (recomendado) / Windows / macOS

### Pasos

```bash
# 1. Clonar o descargar el proyecto
cd comparacion_modelos_simulacion_python

# 2. Crear entorno virtual (OBLIGATORIO según normas de la asignatura)
python -m venv venv

# 3. Activar entorno virtual
# Linux/macOS:
source venv/bin/activate
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Windows (CMD):
venv\Scripts\activate.bat

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Ejecutar la simulación
python main.py

# 6. (Opcional) Modo interactivo para probar parámetros
python main.py --interactive
```

### Salida esperada
- Gráfica comparativa en pantalla
- Archivo `resultados_comparacion_modelos.png` guardado
- Resumen numérico en consola con población final de cada modelo

---

## 4. Estructura del Proyecto (Arquitectura MVC)

```
comparacion_modelos_simulacion_python/
├── main.py                      # Punto de entrada
├── requirements.txt             # Dependencias
├── README.md                    # Este archivo
├── model/                       # CAPA MODELO - Lógica de negocio
│   ├── __init__.py
│   ├── base_model.py           # Clase base abstracta (patrón Template Method)
│   ├── deterministic.py        # Modelo determinista (exponencial)
│   ├── discrete.py             # Modelo discreto
│   ├── stochastic.py           # Modelo estocástico (ruido gaussiano)
│   └── continuous.py           # Modelo continuo (Euler)
├── view/                        # CAPA VISTA - Visualización
│   ├── __init__.py
│   └── plotter.py              # Gráficas con Matplotlib
├── controller/                  # CAPA CONTROLADOR - Coordinación
│   ├── __init__.py
│   └── simulation_controller.py # Orquesta modelos y vista
└── data/                        # DATOS
    ├── __init__.py
    └── (datos de ejemplo)
```

### Patrones de Diseño Aplicados

| Patrón | Ubicación | Descripción |
|--------|-----------|-------------|
| **MVC (Model-View-Controller)** | Arquitectura general | Separación de responsabilidades: datos, vista, control |
| **Template Method** | `model/base_model.py` | `BaseModel` define la interfaz común; subclases implementan `simulate()` |
| **Strategy** | `controller/simulation_controller.py` | Cada modelo es una estrategia intercambiable de simulación |
| **Factory (implícito)** | `controller/simulation_controller.py` | Diccionario `self.models` actúa como registro de estrategias |
| **Single Responsibility** | Todos los módulos | Cada clase tiene una sola razón de cambio |

---

## 5. Declaración de Uso de Inteligencia Artificial

> **Conforme a las normas de la asignatura (Regla 6), se declara el uso de IA generativa.**

| Aspecto | Detalle |
|---------|---------|
| **Herramienta** | Nemotron 3 Ultra (NVIDIA) via OpenRouter |
| **Alcance** | Generación del esqueleto/estructura base: arquitectura MVC (carpetas model/view/controller), clases base con docstrings, controlador, vista de gráficas, README base, requirements.txt |
| **Prompts principales** | 1. *"Genera la estructura base (esqueleto) en Python para comparar 4 modelos de simulación (determinista, discreto, estocástico, continuo con Euler) con arquitectura MVC. Solo realiza un esqueleto/estructura base: carpetas, clases principales con docstrings, requirements.txt, README base. El estudiante implementará la lógica matemática de cada modelo, controlador y visualización."*<br>2. *"Genera requirements.txt y README.md siguiendo normas UNL: sin espacios en nombres, declarar IA, estructura de carpetas MVC. El estudiante completará los detalles."* |
| **Revisión humana** | Todo el código fue revisado, comprendido, completado y validado por el estudiante antes de entrega. Se entiende la matemática detrás de cada modelo y la arquitectura implementada. |

---

## 6. Explicación Matemática de los Modelos

### Modelo Determinista (Exponencial)
$$
P(t) = P_0 \cdot e^{r \cdot t}
$$
- Solución analítica exacta de $dP/dt = rP$
- Sin incertidumbre, trayectoria única

### Modelo Discreto
$$
P_{n+1} = P_n + r \cdot P_n = P_n(1 + r)
$$
- Diferencias finitas, tiempo en pasos enteros
- Equivalente a interés compuesto

### Modelo Estocástico
$$
P_{n+1} = P_n + r \cdot P_n + \epsilon_n, \quad \epsilon_n \sim \mathcal{N}(0, \sigma)
$$
- Ruido aditivo gaussiano
- $\sigma$ controla la variabilidad ambiental

### Modelo Continuo (Euler)
$$
\frac{dP}{dt} = rP \quad \Rightarrow \quad P_{n+1} = P_n + \Delta t \cdot (r \cdot P_n)
$$
- Aproximación numérica de primer orden
- $\Delta t$ (dt) controla precisión vs costo computacional

---

## 7. Preguntas de Control (Respuestas Breves)

| Pregunta | Respuesta |
|----------|-----------|
| **¿Qué representa el arreglo de entrada?** | Datos observados de población en 7 períodos consecutivos: `[1000, 1100, 1250, 1400, 1600, 1850, 2100]` |
| **Diferencia determinista vs estocástico** | Determinista: misma entrada → misma salida siempre. Estocástico: incorpora aleatoriedad → resultados varían por simulación. |
| **Efecto de modificar tasa (r)** | r > 0: crecimiento exponencial. r < 0: decrecimiento. r mayor → crecimiento más rápido. |
| **¿Qué representa σ (sigma)?** | Desviación estándar del ruido gaussiano; nivel de variabilidad/incertidumbre ambiental. |
| **¿Qué ocurre al aumentar el ruido?** | Mayor dispersión en trayectorias; posible extinción (población → 0) si ruido negativo grande. |
| **Diferencia discreto vs continuo** | Discreto: cambios en instantes fijos (Δt=1). Continuo: cambio instantáneo, aproximado numéricamente con Δt→0. |
| **Función de dt** | Tamaño de paso en Euler. dt menor → mayor precisión, más cómputo. dt grande → inestabilidad numérica. |
| **¿Por qué visualizar con gráficas?** | Permite comparar trayectorias, ver efecto de parámetros, identificar patrones, comunicar resultados. |
| **¿Qué modelo presenta comportamiento aleatorio?** | Modelo estocástico (incorpora `np.random.normal(0, sigma)`). |
| **Cambio con nuevo arreglo de datos** | Se re-estima r (regresión log-lineal); P₀ cambia; todas las trayectorias se ajustan a nueva dinámica. |

---

## 8. Ejecución de Pruebas y Validación

```bash
# Verificar que todos los módulos importan correctamente
python -c "from model import *; from view import *; from controller import *; print('✓ Imports OK')"

# Ejecutar simulación completa
python main.py

# Probar modelo individual
python -c "
from controller import SimulationController
c = SimulationController()
r = c.run_single_model('stochastic', P0=1000, r=0.1, sigma=30, time=10, seed=123)
print(f'Estocástico final: {r.population[-1]:.2f}')
"
```

---

## 9. Extensiones Futuras (Ideas para el Proyecto Integrador)

- [ ] Interfaz gráfica (Tkinter/PyQt) para ajustar parámetros en tiempo real
- [ ] Exportar resultados a CSV/Excel
- [ ] Análisis de sensibilidad (variar r, σ, dt sistemáticamente)
- [ ] Múltiples corridas estocásticas con bandas de confianza
- [ ] Integración con NetLogo (como menciona la guía original vía pyNetLogo)
- [ ] Tests unitarios con `pytest`

---

## 10. Licencia y Autoría

**Autor:** Estudiante UNL - Paralelo A - Ciclo 5  
**Curso:** Simulación - Ing. José Guamán  
**Fecha:** Octubre 2026  

> **Nota:** Este código es para fines educáticos. No subir carpetas `venv/`, `__pycache__/`, ni archivos `.pyc` a repositorios Git (normas de la asignatura).