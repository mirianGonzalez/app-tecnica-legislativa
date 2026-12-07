# Capacitación en Técnica Legislativa - HCD Posadas (App Flask para Cloud Run)

Esta aplicación Flask fue estructurada específicamente para capacitar anualmente a los agentes y asesores en el **Manual de Técnica Legislativa del HCD de Posadas**.

## Contenido del Archivo ZIP
- `app.py`: Backend Flask con endpoints para los 5 módulos, generador de plantillas y validador sintáctico.
- `templates/index.html`: Interfaz web interactiva (Tailwind CSS) con simulador, validador de artículos y test.
- `Dockerfile`: Archivo de configuración optimizado para Google Cloud Run.
- `requirements.txt`: Dependencias ligeras (`flask` y `gunicorn`).

## Comandos Rápidos de Despliegue en Cloud Shell (1 Minuto)

1. **Subir y descomprimir los archivos en Cloud Shell**:
   ```bash
   unzip manual_tecnica_legislativa_app.zip -d app_tecnica_legislativa
   cd app_tecnica_legislativa
   ```

2. **Desplegar directamente en Cloud Run con `gcloud`**:
   ```bash
   gcloud run deploy app-tecnica-legislativa \
     --source . \
     --region us-central1 \
     --allow-unauthenticated
   ```

¡Listo! Al finalizar la compilación, Cloud Shell te devolverá la URL pública de la aplicación funcional.
