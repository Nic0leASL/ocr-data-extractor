# D:\UNIVERSIDAD\6 Semestre\Emergentes\Facturas\run_single_ocr.py
import os
from dotenv import load_dotenv
from ocr_processor import extract_text_from_image

def main():
    """
    Script principal para procesar una única imagen y mostrar el resultado.
    """
    # 1. Cargar las credenciales del archivo .env
    print("Cargando credenciales desde el archivo .env...")
    load_dotenv()

    # Verificación extra: Asegurarse de que el archivo de credenciales existe ANTES de llamar a la API
    credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not credentials_path or not os.path.exists(credentials_path):
        print("\n--- ERROR DE CONFIGURACIÓN ---")
        print(f"No se pudo encontrar el archivo de credenciales: '{credentials_path}'")
        print("Por favor, asegúrate de que:")
        print("1. El archivo .env tiene el nombre correcto del archivo .json.")
        print("2. El archivo .json está en la misma carpeta que tus scripts (Facturas/).")
        return

    # 2. Definir la ruta a la imagen que quieres procesar
    image_filename = "Captura de pantalla 2025-09-24 120019.png"
    image_path = os.path.join('images_to_process', image_filename)

    # 3. Verificar si la imagen existe
    if not os.path.exists(image_path):
        print(f"\n--- ERROR ---")
        print(f"No se pudo encontrar la imagen en la ruta: {image_path}")
        print("Asegúrate de que el archivo exista en la carpeta 'images_to_process'.")
        return

    # 4. Ejecutar el OCR y mostrar el resultado
    try:
        print(f"\nProcesando la imagen: {image_path}")
        print("Conectando con la API de Google Cloud Vision...")
        
        # Llamamos a la función que ya teníamos en ocr_processor.py
        texto_extraido = extract_text_from_image(image_path)
        
        print("\n--- TEXTO EXTRAÍDO ---")
        print(texto_extraido)
        print("------------------------\n")

    except Exception as e:
        print(f"\n--- OCURRIÓ UN ERROR ---")
        print(e)

if __name__ == "__main__":
    main()