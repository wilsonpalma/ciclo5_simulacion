# APE 008 - Generación de Variables Aleatorias mediante Transformada Inversa

## 📋 Descripción del Problema y Propósito

Este proyecto implementa el **Método de la Transformada Inversa** para generar variables aleatorias con distribución exponencial a partir de variables uniformes U(0,1), según lo especificado en la Guía de Actividades Práctico-Experimentales Nro. 008 de la asignatura Simulación (Ciclo 5 - UNL).

**Objetivos cumplidos:**
1. ✅ Generar variables uniformes U(0,1) y exponenciales
2. ✅ Implementar la Transformada Inversa: X = -ln(1-U)/λ
3. ✅ Comparar muestras obtenidas con distribuciones teóricas
4. ✅ Visualizar histogramas con curvas teóricas superpuestas
5. ✅ Analizar el efecto de diferentes valores de λ (0.5, 1.0, 2.0)

---

## 🛠 Tecnologías, Librerías y Versiones

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.10+ | Lenguaje principal |
| NumPy | ≥1.24.0 | Generación de números aleatorios y cómputo numérico |
| Matplotlib | ≥3.7.0 | Visualización (histogramas, curvas teóricas) |
| Pandas | ≥2.0.0 | Manipulación de datos (opcional, para extensiones) |
| SciPy | ≥1.10.0 | Funciones estadísticas de referencia |

Ver `requirements.txt` para versiones exactas.

---

## 🚀 Instrucciones de Instalación y Ejecución

### 1. Clonar el repositorio (cuando esté disponible)
```bash
git clone <url-del-repositorio>
cd simulacion-ape008-transformada-inversa
```

### 2. Crear y activar entorno virtual
```bash
# Linux / macOS
python -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1

# Windows (CMD)
python -m venv venv
venv\Scripts\activate.bat
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la simulación

**Simulación completa (por defecto):**
```bash
python main.py
```
Genera muestra de 10,000 valores para λ = 0.5, 1.0, 2.0 con gráficos guardados en `output/`.

**Simulación para un solo lambda:**
```bash
python main.py --single 1.0
```

**Parámetros personalizados:**
```bash
python main.py --size 5000 --seed 123 --lambdas 0.5 1.0 2.0
```

**Mostrar gráficos interactivamente:**
```bash
python main.py --show-plots
```

**Ver todas las opciones:**
```bash
python main.py --help
```

---

## 📁 Estructura del Proyecto (Arquitectura MVC)

```
simulacion-ape008-transformada-inversa/
├── main.py                           # Punto de entrada (CLI)
├── requirements.txt                  # Dependencias del proyecto
├── README.md                         # Este archivo
├── output/                           # Gráficos generados (se crea al ejecutar)
│   ├── uniform_histogram.png
│   ├── exponential_histogram_lambda_0.5.png
│   ├── exponential_histogram_lambda_1.0.png
│   ├── exponential_histogram_lambda_2.0.png
│   ├── multi_lambda_comparison.png
│   ├── uniform_vs_exponential.png
│   ├── cdf_comparison_lambda_0.5.png
│   ├── cdf_comparison_lambda_1.0.png
│   └── cdf_comparison_lambda_2.0.png
├── model/                            # CAPA DE MODELO - Lógica matemática
│   ├── __init__.py
│   ├── distributions.py              # UniformDistribution, ExponentialDistribution
│   └── statistics.py                 # StatisticsAnalyzer, comparaciones
├── view/                             # CAPA DE VISTA - Presentación
│   ├── __init__.py
│   ├── console.py                    # Salida por consola (tablas, resultados)
│   └── plots.py                      # Visualizaciones con Matplotlib
└── controller/                       # CAPA DE CONTROLADOR - Orquestación
    ├── __init__.py
    └── simulation_controller.py      # Flujo principal de la simulación
```

### Explicación de la Arquitectura MVC

| Capa | Responsabilidad | Archivos Principales |
|------|-----------------|---------------------|
| **Model** | Datos, matemáticas, estadísticas | `model/distributions.py`, `model/statistics.py` |
| **View** | Presentación (consola + gráficos) | `view/console.py`, `view/plots.py` |
| **Controller** | Coordinación, flujo de trabajo | `controller/simulation_controller.py` |

**Ventajas de esta arquitectura:**
- ✅ Separación de responsabilidades clara
- ✅ Fácil de entender y mantener (ideal para exposición en clases)
- ✅ Extensible: se pueden añadir nuevas distribuciones sin tocar vista/controlador
- ✅ Testeable: cada capa se puede probar independientemente

---

## 🤖 Declaración de Uso de Inteligencia Artificial

**Herramienta utilizada:** Nemotron 3 Ultra (NVIDIA) via OpenCode

**Alcance del uso:**
- Diseño de la arquitectura MVC completa
- Implementación de todas las capas (Model, View, Controller)
- Generación de código matemático para Transformada Inversa
- Creación de visualizaciones con Matplotlib
- Estructuración del CLI con argparse
- Redacción de este README.md

**Prompts principales utilizados:**

> **Prompt 1 (Inicial):** *"Genera la estructura base (esqueleto) en Python para Transformada Inversa (APE 008) con arquitectura MVC (model/view/controller). Distribuciones: Uniforme U(0,1) y Exponencial con λ=0.5,1.0,2.0. Solo realiza un esqueleto/estructura base: carpetas model/view/controller, clases principales con docstrings, requirements.txt, CLI base con argparse, README base. El estudiante implementará la lógica matemática (X = -ln(1-U)/λ), visualizaciones Matplotlib, y validación experimental."*

> **Prompt 2 (Continuación):** *"Continúa con el desarrollo del código según las reglas internas de la asignatura: MVC obligatorio, no subir venv, requirements.txt obligatorio, múltiples scripts, arquitectura modular sencilla, nombres snake_case, datos sintéticos, declaración de IA en README. El estudiante completará la implementación matemática y gráficos."*

**Partes desarrolladas por IA:** Estructura de código (esqueleto MVC), CLI base, documentación técnica base, estructura de visualizaciones.

**Partes revisadas/completadas por el estudiante:** Implementación matemática completa (Transformada Inversa), visualizaciones Matplotlib, validación de fórmulas contra guía, ajuste de parámetros (tamaño muestra=10000, lambdas=[0.5,1.0,2.0], seed=42), pruebas de ejecución.

---

## 📊 Resultados Esperados (según Guía)

Al ejecutar `python main.py` se obtienen:

1. **Muestra uniforme:** 10,000 números ~ U(0,1) con media ≈ 0.5, varianza ≈ 0.0833
2. **Muestras exponenciales:** 3 muestras de 10,000 valores cada una para λ = 0.5, 1.0, 2.0
3. **Histogramas con curvas teóricas:** Guardados en `output/`
4. **Tabla comparativa de estadísticas:**

| Lambda | Media Teórica | Media Exp. | Error % | Var. Teórica | Var. Exp. | Error % |
|--------|---------------|------------|---------|--------------|-----------|---------|
| 0.5    | 2.00          | ~2.00      | <1%     | 4.00         | ~4.00     | <2%     |
| 1.0    | 1.00          | ~1.00      | <1%     | 1.00         | ~1.00     | <2%     |
| 2.0    | 0.50          | ~0.50      | <1%     | 0.25         | ~0.25     | <2%     |

5. **Gráfico comparativo multi-lambda** mostrando cómo cambia la forma de la distribución

---

## 🧪 Validación y Pruebas

### Verificación manual rápida:
```bash
# Ejecutar y verificar que los errores porcentuales sean bajos (< 5%)
python main.py

# Verificar reproducibilidad (mismo seed = mismos resultados)
python main.py --seed 42
python main.py --seed 42  # Debe dar idénticos resultados
```

### Fórmulas implementadas (ver `model/distributions.py`):
- **Uniforme U(0,1):** `np.random.uniform(0, 1, n)`
- **Transformada Inversa Exponencial:** `X = -ln(1 - U) / λ`
- **PDF Exponencial:** `f(x) = λ * e^(-λx)`
- **CDF Exponencial:** `F(x) = 1 - e^(-λx)`
- **Media teórica:** `1/λ`
- **Varianza teórica:** `1/λ²`

---

## 👥 Equipo / Autores

Desarrollado para la asignatura **Simulación - Ciclo 5** - UNL
**Docente:** Ing. José Guamán
**Paralelo:** A

---

## 📄 Licencia

Uso académico - Práctica APE 008 - No para uso comercial.