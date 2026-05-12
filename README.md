# Stadister - Inteligencia Criminal 911

Esta aplicación utiliza Procesamiento de Lenguaje Natural (NLP) para analizar resúmenes de hechos delictivos y extraer información estructurada como víctimas, objetos sustraídos y niveles de violencia.

## Características

- **Carga de CSV**: Permite subir reportes de incidentes.
- **Análisis NLP**: Clasificación automática de víctimas y objetos.
- **Detección de Violencia**: Identificación de patrones de violencia física o armada.
- **Visualización**: Tabla interactiva con los resultados procesados.

## Instalación Local

1. Clonar el repositorio.
2. Crear un entorno virtual: `python -m venv venv`.
3. Activar el entorno:
   - Windows: `.\venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Instalar dependencias: `pip install -r requirements.txt`.
5. Ejecutar: `streamlit run app.py`.

## Despliegue en Streamlit Cloud

Esta aplicación está lista para ser conectada directamente con Streamlit Cloud apuntando al archivo `app.py`.
