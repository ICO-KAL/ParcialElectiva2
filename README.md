# Parcial Final DevOps CI/CD con GitHub

Este proyecto incluye una práctica completa con:

- aplicación web Hola Mundo en Flask,
- pruebas unitarias con pytest,
- Dockerfile para contenedorización,
- GitHub Actions para CI/CD,
- despliegue automático a Render cuando se configuren los secrets.

## Ejecutar localmente

1. Instalar dependencias:

   pip install -r requirements.txt

2. Ejecutar la app:

   python app.py

3. Abrir en el navegador:

- http://localhost:5000
- http://localhost:5000/health

## Ejecutar pruebas

pytest -q

## Construir imagen Docker

docker build -t ico12/parcial-electiva2:latest .

## Ejecutar contenedor

docker run -p 5000:5000 ico12/parcial-electiva2:latest

## Secrets para GitHub Actions

Agrega estos secretos en GitHub:

- DOCKER_USERNAME
- DOCKER_PASSWORD
- RENDER_API_KEY
- RENDER_SERVICE_ID
