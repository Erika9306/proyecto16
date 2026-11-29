from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__, template_folder='.')

CIUDADES = {
    "granada": (37.1773, -3.5986, "Granada"),
    "madrid": (40.4168, -3.7038, "Madrid"),
    "barcelona": (41.3874, 2.1686, "Barcelona"),
    "sevilla": (37.3891, -5.9845, "Sevilla"),
    "valencia": (39.4699, -0.3763, "Valencia")
}

def consultar_tiempo_hoy(ciudad):
    clave = ciudad.strip().lower()
    if clave not in CIUDADES:
        return "Ciudad no disponible. Prueba con: Granada, Madrid, Barcelona, Sevilla o Valencia."

    lat, lon, nombre = CIUDADES[clave]

    # Consulta directa a tu URL oficial de Open-Meteo
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
    }
    headers = {"User-Agent": "Proyecto16"}
    resp = requests.get(url, params=params, headers=headers, timeout=10)
    w_res = resp.json()

    if "current_weather" in w_res:
        actual = w_res["current_weather"]
        temp = actual["temperature"]
        viento = actual["windspeed"]
    else:
        # 2. Respaldo automático con wttr.in si Open-Meteo limita la IP de Render
        r_alt = requests.get(
            f"https://wttr.in/{nombre}?format=j1",
            headers=headers,
            timeout=10,
        )
        r_alt.raise_for_status()
        actual_alt = r_alt.json()["current_condition"][0]
        temp = float(actual_alt["temp_C"])
        viento = actual_alt["windspeedKmph"]


    consejo = (
        "Hace frío hoy, lleva abrigo." if temp < 12 else
        "Temperatura agradable hoy, ideal para salir." if temp <= 25 else
        "Hace calor hoy, mantente hidratado."
    )

    return f"Hoy en {nombre}: {temp}°C | Viento: {viento} km/h. {consejo}"

@app.route('/', methods=['GET', 'POST'])
def home():
    resultado = None
    ciudad = None

    if request.method == 'POST':
        ciudad = request.form.get('ciudad')
        try:
            resultado = consultar_tiempo_hoy(ciudad)
        except Exception as e:
            resultado = f"Error al consultar el tiempo: {str(e)}"

    return render_template('index.html', ciudad=ciudad, resultado=resultado)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
