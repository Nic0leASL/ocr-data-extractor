# /path/to/your/project/ocr-data-extractor/ocr_processor.py
import re
from google.cloud import vision
import pandas as pd

def extract_text_from_image(image_path: str) -> str:
    """
    Usa la API de Google Cloud Vision para extraer texto de una imagen.

    Args:
        image_path: La ruta al archivo de imagen local.

    Returns:
        El texto completo detectado en la imagen.
    """
    try:
        client = vision.ImageAnnotatorClient()

        with open(image_path, "rb") as image_file:
            content = image_file.read()

        image = vision.Image(content=content)

        response = client.text_detection(image=image)
        texts = response.text_annotations

        if response.error.message:
            raise Exception(
                f"{response.error.message}\nPara más información, visita https://cloud.google.com/apis/design/errors"
            )

        # La primera anotación es siempre el texto completo.
        return texts[0].description if texts else ""
    except Exception as e:
        print(f"Error al procesar la imagen {image_path}: {e}")
        # Devuelve el error para que pueda ser mostrado en la interfaz
        raise e

def find_numbers_in_text(text: str) -> list[float]:
    """
    Encuentra todos los números (enteros o decimales) en un bloque de texto.
    Maneja comas como separadores decimales y elimina los puntos de miles.

    Args:
        text: El texto a procesar.

    Returns:
        Una lista de números flotantes encontrados.
    """
    # Elimina los puntos de miles (ej. 1.000 -> 1000)
    text_no_thousands = text.replace('.', '')
    # Reemplaza las comas decimales por puntos (ej. 12,50 -> 12.50)
    text_decimal_point = text_no_thousands.replace(',', '.')
    
    # Expresión regular para encontrar números, incluyendo decimales.
    # Busca secuencias de dígitos, opcionalmente seguidas de un punto y más dígitos.
    regex = r'\b\d+\.?\d*\b'
    
    numbers_str = re.findall(regex, text_decimal_point)
    
    return [float(num) for num in numbers_str]

def analyze_image_data(image_path: str) -> dict:
    """
    Esta es la función que tu app.py está intentando importar.

    Orquesta el proceso completo para una imagen: OCR, extracción de números y cálculo.

    Args:
        image_path: La ruta al archivo de imagen.

    Returns:
        Un diccionario con los resultados del análisis.
    """
    try:
        full_text = extract_text_from_image(image_path)
        numbers = find_numbers_in_text(full_text)
    except Exception as e:
        return {
            "archivo": image_path,
            "texto_extraido": f"ERROR: {str(e)}",
            "numeros_encontrados": [],
            "sumatoria": 0,
            "promedio": 0,
            "cantidad_numeros": 0
        }
    
    total_sum = sum(numbers)
    average = total_sum / len(numbers) if numbers else 0
    
    return {
        "archivo": image_path,
        "texto_extraido": full_text,
        "numeros_encontrados": numbers,
        "sumatoria": total_sum,
        "promedio": average,
        "cantidad_numeros": len(numbers)
    }
