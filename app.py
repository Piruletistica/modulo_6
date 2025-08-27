import joblib
import numpy as np
from flask import Flask, request, jsonify

# 1. Cargar el modelo
# Asegúrate de que este archivo exista en la misma carpeta
try:
    model = joblib.load('modelo_clasificacion.pkl')
except FileNotFoundError:
    print("Error: El archivo 'modelo_clasificacion.pkl' no se encontró. Asegúrate de haber ejecutado el código de validación cruzada primero.")
    exit()

# 2. Inicializar la aplicación Flask
app = Flask(__name__)

# 3. Definir el endpoint de la API
@app.route('/predict', methods=['POST'])
def predict():
    # Obtener los datos del cuerpo de la solicitud (Request Body)
    data = request.get_json(force=True)

    # Extraer la característica del JSON
    # En este caso, esperamos un JSON como: {"feature": 1.7}
    feature_value = data['feature']

    # Formatear la entrada para el modelo (debe ser un array 2D)
    input_data = np.array([[feature_value]])

    # Realizar la predicción
    prediction = model.predict(input_data)

    # Convertir el resultado a un formato serializable (por ejemplo, a un entero)
    result = int(prediction[0])

    # Devolver la predicción en formato JSON
    return jsonify({'prediction': result})

# 4. Ejecutar la aplicación
if __name__ == '__main__':
    app.run(debug=True, port=5000)