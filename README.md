# E-Portafolio de Simulación - Ciclo 5 (UNL)

**Universidad Nacional de Loja**  
**Carrera:** Ingeniería en Computación - Paralelo A  
**Asignatura:** Simulación  
**Docente:** Ing. José Guamán  
**Ciclo:** 5  

---

## 📋 Descripción General

Este repositorio contiene el portafolio de actividades prácticas experimentales (APEs) desarrolladas durante el ciclo 5 de la asignatura Simulación. Cada APE implementa conceptos fundamentales de simulación de sistemas utilizando arquitectura MVC (Modelo-Vista-Controlador) en Python y/o Java.

---

## 🗂️ Estructura del Repositorio

| Semana | Tema | Lenguaje(s) | Carpeta | Estado |
|--------|------|-------------|---------|--------|
| 1 | Modelo de lluvia (Sistema de ecuaciones) | Python | `semana1/` | ✅ Completo |
| 2 | Comparación Modelos Simulación (Población) | Python | `semana2/comparacion_modelos_simulacion_python/` | ✅ Completo |
| 3 | Simulación M/M/1 (Colas) | Python + Streamlit | `semana3/` | ✅ Completo |
| 4 | Modelo SIR (Epidemiológico) | Python + NetLogo | `semana4/` | ✅ Completo |
| 5 | Generador Congruencial Lineal (LCG) | Python + Java | `semana5/` | ✅ Completo |
| 6 | Validación Estadística (Chi², KS) | Python + Java | `semana6/` | ✅ Completo |
| 7 | Monte Carlo (Estimación π) | Python + Java | `semana7/` | ✅ Completo |
| 8 | Transformada Inversa (Exponencial) | Python | `semana8/` | ✅ Completo |
| 9 | Aceptación-Rechazo (Von Neumann) | Python + Streamlit | `semana9/` | ✅ Completo |
| 10 | Distribuciones de Probabilidad (9 dist.) | Python | `semana10/` | ✅ Completo |

---

## 🚀 Instrucciones Generales

### Prerrequisitos
- **Python 3.10+** (para APEs en Python)
- **Java JDK 11+** (para APEs en Java)
- **Git** (para clonar el repositorio)

### Clonar el repositorio
```bash
git clone https://github.com/wilsonpalma/ciclo5_simulacion.git
cd ciclo5_simulacion
```

### Ejecutar cualquier APE (Python)
```bash
# Entrar a la carpeta del APE deseado
cd semanaX/nombre_del_proyecto

# Crear y activar entorno virtual (OBLIGATORIO)
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar (ver README específico de cada APE para opciones)
python main.py --help
```

### Compilar y ejecutar cualquier APE (Java)
```bash
# Entrar a la carpeta del APE Java
cd semanaX/nombre_del_proyecto_java

# Compilar
javac -d out $(find . -name "*.java")

# Ejecutar
java -cp out Main --help
```

> **Nota:** Cada APE tiene su propio `README.md` con instrucciones detalladas, parámetros configurables y ejemplos de uso.

---

## 🏗️ Arquitectura Común: MVC

Todos los APEs siguen el patrón **Model-View-Controller** para garantizar:
- **Separación de responsabilidades** clara
- **Código modular** y mantenible
- **Facilidad de exposición** en clase
- **Testabilidad** independiente de cada capa

```
proyecto_ape/
├── main.py              # Punto de entrada
├── requirements.txt     # Dependencias Python
├── README.md           # Documentación del APE
├── model/              # Lógica matemática y datos
├── view/               # Interfaz (consola, gráficos, GUI)
└── controller/         # Orquestación y flujo principal
```

---

## 🤖 Declaración de Uso de Inteligencia Artificial (Nivel Portafolio)

**Herramientas utilizadas:**
- **Nemotron 3 Ultra (NVIDIA)** via OpenRouter / OpenCode
- **ChatGPT (GPT-4)** / GitHub Copilot (para consultas puntuales)

**Alcance de la asistencia:**
- ✅ Diseño de arquitectura MVC base para cada APE
- ✅ Generación de estructura de carpetas y archivos iniciales
- ✅ Implementación de esqueletos/estructura base de clases y métodos principales
- ✅ Consultas sobre fórmulas matemáticas y algoritmos de simulación
- ✅ Redacción base de documentación técnica (READMEs, docstrings)
- ✅ Generación de código para visualizaciones (Matplotlib, Streamlit)
- ✅ Estructuración de CLI con argparse

**Responsabilidad del estudiante:**
- 🔍 Revisión, comprensión y validación de **todo** el código generado
- 🧪 Ejecución y verificación de resultados experimentales
- 🐛 Corrección de errores y adaptación a requisitos específicos de la guía
- 📝 Completar/ajustar documentación según normas de la asignatura
- 🎯 Preparación para exposición oral (regla de la ruleta)

**Prompts principales utilizados (representativos):**
> *"Genera una arquitectura MVC en Python para [tema del APE] con estructura modular, requirements.txt, y README base. Solo realiza un esqueleto/estructura base de las clases principales, no implementes la lógica completa."*

> *"Implementa el algoritmo de [Monte Carlo / Transformada Inversa / Aceptación-Rechazo / LCG / M/M/1 / SIR] siguiendo la guía de la práctica. Usa la estructura MVC ya creada."*

> *"Crea visualizaciones con Matplotlib/Streamlit para mostrar [histogramas, convergencia, scatter plots] con estilo académico."*

> *"Redacta un README.md completo con: descripción, instalación, ejecución, arquitectura MVC, declaración de IA, y referencias IEEE."*

---

## 📚 Referencias Bibliográficas Comunes (Formato IEEE)

[1] J. Banks, J. S. Carson, B. L. Nelson, and D. M. Nicol, *Discrete-Event System Simulation*, 5th ed. Pearson, 2010.

[2] A. M. Law, *Simulation Modeling and Analysis*, 5th ed. McGraw-Hill, 2015.

[3] S. M. Ross, *Simulation*, 5th ed. Academic Press, 2013.

[4] W. H. Press, S. A. Teukolsky, W. T. Vetterling, and B. P. Flannery, *Numerical Recipes: The Art of Scientific Computing*, 3rd ed. Cambridge University Press, 2007.

[5] P. L'Ecuyer, "Tables of linear congruential generators of different sizes and good lattice structure," *Mathematics of Computation*, vol. 68, no. 225, pp. 249-260, 1999.

---

## 👥 Autores

**Grupo 2** - Simulación, Ciclo 5 - UNL
- KATHERYN MELISSA CONTENTO MALDONADO
- JUAN ALBERTO CALOPINO MARTINEZ
- WILSON PATRICIO PALMA SAMANIEGO
- BRYAN GUSTAVO TROYA VELEZ

**Docente:** Ing. José Guamán

---

## 📄 Licencia

Uso académico exclusivamente para la asignatura de Simulación (Ciclo 5 - UNL).

---

## 🔗 Enlaces Rápidos a Cada APE

| Semana | README | Carpeta Principal |
|--------|--------|-------------------|
| 1 | [README](semana1/README.md) | `semana1/` |
| 2 | [README](semana2/comparacion_modelos_simulacion_python/README.md) | `semana2/comparacion_modelos_simulacion_python/` |
| 3 | [README](semana3/README.md) | `semana3/` |
| 4 | [README](semana4/README.md) | `semana4/` |
| 5 (Py) | [README](semana5/simulacion_practica05_grupo02_python/README.md) | `semana5/simulacion_practica05_grupo02_python/` |
| 5 (Java) | [README](semana5/simulacion_practica05_grupo02_java/README.md) | `semana5/simulacion_practica05_grupo02_java/` |
| 6 (Py) | [README](semana6/python/README.md) | `semana6/python/` |
| 6 (Java) | [README](semana6/java/README.md) | `semana6/java/` |
| 7 (Py) | [README](semana7/monte_carlo_pi_python/README.md) | `semana7/monte_carlo_pi_python/` |
| 7 (Java) | [README](semana7/monte_carlo_pi_java/README.md) | `semana7/monte_carlo_pi_java/` |
| 8 | [README](semana8/transformada_inversa_python/README.md) | `semana8/transformada_inversa_python/` |
| 9 | [README](semana9/simulacion_ape_semana9/README.md) | `semana9/simulacion_ape_semana9/` |
| 10 | [README](semana10/simulacion_distribuciones/README.md) | `semana10/simulacion_distribuciones/` |

---
*Última actualización: Diciembre 2026*