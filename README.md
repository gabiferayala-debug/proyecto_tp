\# Proyecto TP - Sistema de Ventas



\## 1. Instalación

python -m venv .venv

.venv\\Scripts\\activate

pip install -r requirements.txt



\## 2. Configuración del entorno

El proyecto usa SQLite con el archivo `ventas.db` que ya viene incluido. No hace falta configurar variables de entorno.



\## 3. Cómo levantar el servidor y la interfaz

Para la interfaz gráfica:

python main.py



Para el servidor (si se usa el backend en app):

uvicorn app.main:app --reload

