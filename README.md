# EhecatlDx - Sistema de Diagnóstico Automatizado

EhecatlDx es un Producto Mínimo Viable (MVP) desarrollado para asistir en el diagnóstico clínico de neumonía mediante el análisis automatizado de radiografías de tórax. 

Este sistema combina un modelo de Inteligencia Artificial de visión por computadora con una API robusta y una interfaz clínica intuitiva.

## Características Principales
* **Análisis por IA:** Utiliza Transfer Learning con una arquitectura VGG16, optimizada y balanceada para mitigar sesgos en datos médicos.
* **Interfaz Clínica:** Frontend responsivo que permite al personal médico subir radiografías y obtener diagnósticos en segundos con porcentajes de certeza matemática.
* **Persistencia de Datos:** Sistema de base de datos relacional (SQLite) para mantener un historial clínico ordenado por paciente, folio y fecha.
* **Backend de Alto Rendimiento:** Construido con FastAPI para un procesamiento asíncrono ágil y ligero.

## Stack Tecnológico
* **Inteligencia Artificial:** TensorFlow, Keras, NumPy, Pillow (Procesamiento a 224x224).
* **Backend & API:** Python, FastAPI, Uvicorn.
* **Base de Datos:** SQLite3.
* **Frontend:** HTML5, CSS3, Jinja2 Templates.

## Demostración Visual
![Pantalla de Análisis Clínico](static/captura_analisis.png)
<br>
![Tabla de Historial](static/captura_historial.png)
<br>
![Pantalla de Analisis Clinico](static/captura_analisis2.png)

## Notas de Ingeniería
El modelo original de predicción fue recalibrado matemáticamente ajustando el umbral de decisión a `0.20` para compensar la penalización de pesos de clase (`class_weight`) durante el entrenamiento, garantizando así una alta sensibilidad clínica ante verdaderos positivos de neumonía.

