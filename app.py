import requests
import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Mi estación meteorológica",
    page_icon="⛅"
)

st.title("⛅ Mi estación meteorológica")
st.write("Datos actuales de nuestra estación.")

# Dirección del servidor de Render
URL_API = "https://CAMBIA-ESTO.onrender.com/api/estado"

# Función para obtener los datos
def obtener_datos():
    try:
        respuesta = requests.get(URL_API, timeout=20)
        respuesta.raise_for_status()
        return respuesta.json()
    except requests.RequestException:
        return None

# Obtener los datos
datos = obtener_datos()

# Mostrar información
if datos:
    st.caption(
        "Última actualización: "
        + str(datos.get("fecha", "Sin dato"))
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🌡️ Temperatura",
            str(datos.get("temperatura_C", "--")) + " °C"
        )
        st.metric(
            "💧 Humedad",
            str(datos.get("humedad_pct", "--")) + " %"
        )

    with col2:
        st.metric(
            "💨 Viento",
            str(datos.get("viento_kmh", "--")) + " km/h"
        )
        st.metric(
            "🌧️ Lluvia",
            str(datos.get("lluvia_acumulada_mm", "--")) + " mm"
        )

    # Aviso según la temperatura
    temperatura = datos.get("temperatura_C")

    if isinstance(temperatura, (int, float)):
        if temperatura > 25:
            st.warning("¡Hace calor! Más de 25 °C.")
        elif temperatura < 10:
            st.info("¡Hace frío! Menos de 10 °C.")
        else:
            st.success("La temperatura es agradable.")
    else:
        st.info("No hay datos válidos de temperatura.")

else:
    st.error("No se ha podido conectar con el servidor.")
    st.write(
        "Comprueba la dirección del servidor y vuelve a intentarlo."
    )
