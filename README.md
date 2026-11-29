# 🌤️ Weather Predictor App — Despliegue con Docker y Flask

Aplicación web desarrollada en **Python + Flask** que consulta datos meteorológicos en tiempo real mediante la API pública de **Open-Meteo** y genera recomendaciones contextuales según las condiciones climáticas actuales.

Proyecto contenerizado aplicando buenas prácticas de seguridad y optimización de imágenes Docker, desplegado en la nube mediante **Render (Free Tier)**.

---

## 🚀 Características principales
- **Consulta meteorológica en tiempo real:** Obtiene temperatura actual, humedad relativa y velocidad del viento.
- **Interfaz *user-friendly* ** 
- **Contenerización optimizada:** Imagen ligera basada en `python:3.11-slim`, ejecución con servidor WSGI de producción (`Gunicorn`) y usuario sin privilegios (`non-root`).
- **Despliegue continuo:** Integración directa con GitHub y Render sin costes ni recursos residuales activos.

---

## ☁️ Despliegue en Render (Free Tier)
1. Conectar este repositorio de GitHub a un nuevo **Web Service** en [Render](https://render.com).
2. Seleccionar **Docker** como *Runtime* y el plan **Free ($0/month)**.
3. Render construye automáticamente el `Dockerfile` y expone la aplicación mediante HTTPS en una URL pública (`https://<tu-app>.onrender.com`).

---

## 🔒 Buenas prácticas aplicadas
- **Imagen base ligera (`slim`):** Reduce el tamaño del contenedor y la superficie de ataque.
- **Usuario no-root (`appuser`):** Evita ejecutar la aplicación con permisos de administrador dentro del contenedor.
- **Servidor WSGI (`Gunicorn`):** Sustituye el servidor de desarrollo de Flask por uno apto para producción.
- **Gestión de caché y contexto:** Uso de `.dockerignore` y copia previa de `requirements.txt` para optimizar las capas de Docker.
