# Sistema Académico

Aplicación web para registrar estudiantes, calcular promedios y clasificar su situación académica.

## Criterios de ejemplo
- Notas en escala de 0 a 10.
- Aprueba con promedio igual o superior a 7.
- Recuperación con promedio desde 5 hasta menos de 7.
- Reprueba por notas con promedio menor a 5.
- Reprueba por faltas cuando registra más de 10 faltas.

## Ejecutar localmente
1. Instalar Python 3.
2. Abrir una terminal en la carpeta del proyecto.
3. Instalar dependencias: `pip install -r requirements.txt`
4. Iniciar: `python app.py`
5. Abrir `http://127.0.0.1:5000` en el navegador.

## Publicar en Render
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Runtime: Python 3
- Instance Type: Free

Después de publicar, agregar aquí el enlace entregado por Render.

## Archivos
- `app.py`: aplicación Flask.
- `templates/index.html`: interfaz web.
- `requirements.txt`: dependencias.
- `sistema_academico.py`: versión de consola.
- `sistema_academico.ipynb`: notebook para Google Colab.
