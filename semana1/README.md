# APE 01 - Simulación: modelo de lluvia en Python

## Estructura

```text
simulacion_ape01_python/
├── app/
│   ├── main.py
│   └── model_factory.py
├── domain/
│   ├── entities.py
│   ├── rain_model.py
│   └── temperature.py
├── infrastructure/
│   └── data_repository.py
├── services/
│   └── simulation_service.py
├── visualization/
│   └── plotter.py
├── tests/
│   └── test_rain_model.py
├── .gitignore
└── requirements.txt
```

## Ejecución

```bash
python3 -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
python -m app.main
```

Para ejecutar las pruebas:

```bash
python -m pytest
```

## Prompt de IA utilizado

> Genera la estructura base (esqueleto) en Python de la APE 01 de Simulación para un modelo de posibilidad de lluvia. Usa NumPy y Matplotlib. Organiza el proyecto en arquitectura modular con patrones de diseño (MVC). Solo realiza un esqueleto/estructura base: carpetas model/view/controller, clases principales con docstrings, requirements.txt y .gitignore. El estudiante completará la lógica matemática, implementación del modelo I = 0.5H + 0.3N + 0.2Tf, normalización, tablas, gráficas y pruebas.
