# 1. IMAGEN BASE LIGERA: Usamos 'slim' para reducir el tamaño y posibles vulnerabilidades
FROM python:3.12-slim

# 2. VARIABLES DE ENTORNO DE PYTHON:
# - PYTHONDONTWRITEBYTECODE=1: evita crear archivos .pyc innecesarios
# - PYTHONUNBUFFERED=1: muestra los logs de Python en tiempo real sin retenerlos en memoria
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. DIRECTORIO DE TRABAJO dentro del contenedor
WORKDIR /app

# 4. CACHÉ DE CAPAS: Copiamos e instalamos primero requirements.txt antes del código.
# Así, si cambias app.py pero no las librerías, Docker reutiliza esta capa y construye en segundos.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. SEGURIDAD (USUARIO NO-ROOT): Nunca ejecutamos una web pública como administrador (root).
RUN useradd -m appuser
USER appuser

# 6. COPIAR CÓDIGO con permisos asignados al usuario seguro
COPY --chown=appuser:appuser app.py .
COPY --chown=appuser:appuser index.html templates/index.html


# 7. DOCUMENTAR EL PUERTO que expone el contenedor
EXPOSE 8080

# 8. ARRANQUE EN PRODUCCIÓN: Usamos Gunicorn (servidor WSGI profesional, no el de pruebas de Flask)
# y escuchamos en el puerto dinámico ${PORT} que asigne Render/Railway (o 8080 por defecto)
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-8080} app:app"]
