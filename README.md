## DESPLIEGUE DE UN MODELO DE MACHINE LEARNING CON API FLASK

Este proyecto demuestra el desplieqgue de un modelo Machine Learning como una aPI RESTful utilizando el framework FLASK.
El objetivo es encapsular las funcionalidades de predicción y clasificación del modelo, haciendolas accsesibles a través de solicitudes HTTP.
El desarrollo incluye la evaluación de métricas de desempeño, la persistencia del modelo y la validación de su correcto funcionamiento antes y después del despliegue.

## CARACTERÍSTICAS:
+ Modelo de Regresión: Cálculo de métricas de desempeño como MAE, MSE,RMSE y R2.
+ Modelo de Clasificación: Evaluación con la matriz de confusión, precisión, exactitud, sensibilidad y especificidad.
+ Curva ROC-AUC: Generación y visualización para evaluar la performance del clasificador.
+ Validación cruzada: Evaluación de la robustez del modelo antes del despliegue.
+ Persistencia del Modelo: se utiliza joblib para guardar y cargar el modelo.
+ API FLASK: Una API simulada que recibe datos y devuelve predicciones utilizando el modelo desplegado.

## Instalación y uso:

Requisitos: tener instalado python 3.x, se recomineda tener un entorno virtual para manejar las dependencias del proyecto:
```
# Crear y activar el entorno virtual: 
python -m venv venv
# en windows: 
venv\Scripts\activate
# En macOS/linux:
source venv/bin/activate
```


## Instalación de dependencias:

Instalar las bibliotecas necesarias:
+ flask
+ scikit-learn
+ numpy
+ matplotlib
+ joblib


## Estructura del Proyecto
```
.
├── app.py           # Script principal de la API
├── model.py         # Script para entrenar y guardar el modelo (opcional)
├── model.joblib     # Archivo del modelo serializado
├── requirements.txt # Dependencias del proyecto
└── README.md
```
## Ejecución de la API
``
python app.py
``
## Endpoints de la API
**1. Endpoint de predicción de regresión**

+ URL: /predict_regression
+ Método: POST
+ Descripción: Recibe un conjunto de datos en formato JSON y devuelve la predicción del modelo de regresión.

**2. Endpoint de predicción de clasificación**
+ URL: /predict_classification 
+ Méstodo: POST
+ Descripción: Recibe un conjunto de datos en formato JSON y devuelve las clases predichas por el modelo de clasificación.




