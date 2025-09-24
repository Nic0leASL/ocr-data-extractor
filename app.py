# /path/to/your/project/ocr-data-extractor/app.py
import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
import pandas as pd
from ocr_processor import analyze_image_data

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

# Configuración de la aplicación Flask
app = Flask(__name__)
IMAGE_FOLDER = 'images_to_process'
app.config['IMAGE_FOLDER'] = IMAGE_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    results = None
    if request.method == 'POST':
        image_files = [f for f in os.listdir(app.config['IMAGE_FOLDER']) if os.path.isfile(os.path.join(app.config['IMAGE_FOLDER'], f))]
        
        analysis_results = []
        for filename in image_files:
            image_path = os.path.join(app.config['IMAGE_FOLDER'], filename)
            # Solo procesa archivos de imagen comunes
            if image_path.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff', '.bmp')):
                print(f"Procesando {image_path}...")
                analysis = analyze_image_data(image_path)
                analysis_results.append(analysis)
        
        # Convertir los resultados a un DataFrame de Pandas para fácil visualización
        df = pd.DataFrame(analysis_results)
        # Convertir el DataFrame a HTML para mostrarlo en la plantilla
        results = df.to_html(classes='table table-striped', index=False)

    return render_template('index.html', results=results)

if __name__ == '__main__':
    # Asegurarse de que la carpeta de imágenes exista
    if not os.path.exists(IMAGE_FOLDER):
        os.makedirs(IMAGE_FOLDER)
    app.run(debug=True)
