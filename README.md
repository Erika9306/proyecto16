# Predicción Meteorológica — Despliegue con Docker y Flask

Aplicación web en **Python + Flask** que consulta datos meteorológicos en tiempo real mediante **Open-Meteo** (con respaldo automático en **wttr.in**), contenerizada con **Docker** y desplegada en **Render (Free Tier / $0)**.

---

##  Enlace OnRender

* **URL pública en Render:** [https://proyecto16.onrender.com](https://proyecto16.onrender.com)

> **Nota sobre el estado del despliegue:** Siguiendo las indicaciones del enunciado (*apagar recursos al finalizar y verificar gasto cero*), el servicio se suspendió tras la primera comprobación para obtener la evidencia de apagado (`Suspended`). Posteriormente **se ha vuelto a activar (`Live`)** en el plan gratuito de Render ($0/mes) para que pueda ser visitado y valorado en vivo durante la corrección *(al estar en Free Tier, la primera carga puede tardar unos 30-50 segundos si la instancia estaba en reposo)*.

---

##  Características y buenas prácticas aplicadas

* **Funcionalidad:** Consulta temperatura actual y velocidad del viento para ciudades españolas, devolviendo recomendaciones contextuales.
* **Servidor de producción:** Ejecución mediante **Gunicorn** escuchando en `0.0.0.0:${PORT}` en lugar del servidor de desarrollo de Flask.
* **Optimización y seguridad Docker:** Imagen base ligera `python:3.12-slim`, ejecución con usuario sin privilegios (`appuser`, *non-root*), variables `PYTHONDONTWRITEBYTECODE=1` y `PYTHONUNBUFFERED=1`, y exclusión de archivos innecesarios mediante `.dockerignore`.

---

## Evidencias del despliegue y apagado

### 1. Aplicación funcionando online
Interfaz web operativa en `https://proyecto16.onrender.com` mostrando la consulta meteorológica para **Granada**:

![Aplicación funcionando online](funciona.png)

### 2. Servicio activo (`Live`) en Render
Panel de Render confirmando la construcción del `Dockerfile` desde `Erika9306/proyecto16`:

![Servicio Live en Render](live.png)

### 3. Evidencia de suspensión y gasto cero ($0)
Panel de Render verificando el apagado temporal solicitado en el enunciado (`Suspended by you — You are not billed for suspended services`) antes de su reactivación para revisión:

![Servicio suspendido y gasto cero](apagado.png)
