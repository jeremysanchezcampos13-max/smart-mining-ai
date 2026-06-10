import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title="Smart Mining AI",
    page_icon="⛏️",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #0f172a;
}
h1, h2, h3, p, label {
    color: white;
}
.stMetric {
    background-color: #111827;
    padding: 15px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("⛏️ SMART MINING AI")
st.subheader("Plataforma Inteligente para Minería Responsable")

st.info("""
📍 Proyecto ubicado en Arequipa - Perú

Smart Mining AI integra Google Earth Engine,
IBM Watson y ChatGPT para una minería sostenible,
segura y responsable.
""")

st.markdown("""
Esta plataforma une tres inteligencias artificiales:

🌍 **Google Earth Engine**: analiza terreno, mapas y zonas mineralizadas.  
🧠 **IBM Watson**: predice riesgos, fallas y eficiencia operativa.  
🤖 **ChatGPT**: genera reportes, recomendaciones y protocolos.
""")

st.header("🛰️ Ubicación del Proyecto")

mapa = folium.Map(
    location=[-16.4090, -71.5375],
    zoom_start=8
)

folium.Marker(
    [-16.4090, -71.5375],
    tooltip="Proyecto Minería Responsable AI"
).add_to(mapa)

st_folium(
    mapa,
    width=1200,
    height=450
)

st_folium(
    mapa,
    width=1200,
    height=450
)

st.header("📍 Información del Proyecto")

st.write("""
...
""")

st.divider()

st.sidebar.title("📊 Ingreso de datos")

area = st.sidebar.number_input("Área minera (hectáreas)", 1, 1000, 35)
pendiente = st.sidebar.slider("Pendiente del terreno (%)", 0, 100, 18)
potencial_mineral = st.sidebar.slider("Potencial mineral (%)", 0, 100, 72)
vegetacion = st.sidebar.slider("Cobertura vegetal (%)", 0, 100, 48)
distancia = st.sidebar.number_input("Distancia de transporte (km)", 1, 100, 6)
volquetes = st.sidebar.number_input("Cantidad de volquetes", 1, 50, 4)
combustible = st.sidebar.slider("Consumo de combustible (L/h)", 1, 100, 28)
polvo = st.sidebar.slider("Nivel de polvo (%)", 0, 100, 58)
agua = st.sidebar.slider("Calidad del agua (%)", 0, 100, 72)
accidentes = st.sidebar.number_input("Accidentes o incidentes por mes", 0, 20, 2)
costo = st.sidebar.number_input("Costo estimado del proyecto (S/)", 100, 10000, 500)
venta = st.sidebar.number_input("Precio de venta sugerido (S/)", 100, 10000, 1000)

riesgo_terreno = min(100, round(pendiente * 2.2 + distancia * 2 + (100 - vegetacion) * 0.25))
potencial = min(100, round(potencial_mineral * 0.85 + area * 0.18))
impacto_ambiental = min(100, round(polvo * 0.45 + (100 - agua) * 0.35 + (100 - vegetacion) * 0.25))
eficiencia = max(20, min(100, round(100 - combustible * 0.75 - distancia * 1.5 + volquetes * 3)))
seguridad = max(10, min(100, round(100 - riesgo_terreno * 0.45 - accidentes * 9)))
ganancia = venta - costo
roi = round((ganancia / costo) * 100, 2)

if riesgo_terreno < 40:
    nivel_riesgo = "BAJO"
elif riesgo_terreno < 70:
    nivel_riesgo = "MEDIO"
else:
    nivel_riesgo = "ALTO"

if impacto_ambiental < 40:
    nivel_ambiental = "BAJO"
elif impacto_ambiental < 70:
    nivel_ambiental = "MEDIO"
else:
    nivel_ambiental = "ALTO"

st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("🌍 Potencial mineral", f"{potencial}%")
col2.metric("⚠️ Riesgo geológico", f"{riesgo_terreno}%")
col3.metric("🚛 Eficiencia operativa", f"{eficiencia}%")
col4.metric("🌱 Impacto ambiental", f"{impacto_ambiental}%")

col5, col6, col7, col8 = st.columns(4)

col5.metric("🛡️ Seguridad", f"{seguridad}%")
col6.metric("💰 Costo", f"S/ {costo}")
col7.metric("🏷️ Venta", f"S/ {venta}")
col8.metric("📈 Ganancia", f"S/ {ganancia}")

st.divider()

st.header("🔗 Acceso a Tecnologías Integradas")

colA, colB, colC = st.columns(3)

with colA:
    st.link_button(
        "🌍 Google Earth Engine",
        "https://earthengine.google.com/"
    )

with colB:
    st.link_button(
        "🧠 IBM Watson",
        "https://www.ibm.com/watson"
    )

with colC:
    st.link_button(
        "🤖 ChatGPT",
        "https://chatgpt.com"
    )

st.divider()

st.header("🧠 Cómo trabajan juntas las 3 inteligencias artificiales")

c1, c2, c3 = st.columns(3)

with c1:
    st.subheader("🌍 Google Earth Engine")
    st.write("""
    - Analiza imágenes satelitales.
    - Evalúa relieve y pendiente.
    - Detecta zonas mineralizadas.
    - Identifica vegetación y zonas sensibles.
    """)
    st.success("Resultado: mapa inteligente del terreno.")

with c2:
    st.subheader("🧠 IBM Watson")
    st.write("""
    - Predice riesgos geológicos.
    - Analiza maquinaria y combustible.
    - Calcula eficiencia operativa.
    - Detecta posibles fallas.
    """)
    st.warning("Resultado: predicción de riesgos.")

with c3:
    st.subheader("🤖 ChatGPT")
    st.write("""
    - Genera reportes automáticos.
    - Redacta protocolos de seguridad.
    - Crea recomendaciones técnicas.
    - Resume los resultados del sistema.
    """)
    st.info("Resultado: informe claro para vender el proyecto.")

st.divider()

st.header("📡 Monitoreo en Tiempo Real")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🌡️ Temperatura", "24°C")

with c2:
    st.metric("💨 Calidad del Aire", "Buena")

with c3:
    st.metric("💧 Estado del Agua", "Estable")

st.divider()

st.header("📊 Resultados visuales")

datos = pd.DataFrame({
    "Indicador": [
        "Potencial mineral",
        "Riesgo geológico",
        "Impacto ambiental",
        "Eficiencia operativa",
        "Seguridad"
    ],
    "Valor": [
        potencial,
        riesgo_terreno,
        impacto_ambiental,
        eficiencia,
        seguridad
    ]
})

fig = px.bar(
    datos,
    x="Indicador",
    y="Valor",
    title="Indicadores principales de Smart Mining AI",
    text="Valor"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("📍 Centro de Monitoreo Minero")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("⛏️ Zonas Analizadas", "15")

with c2:
    st.metric("🚜 Equipos Activos", "10")

with c3:
    st.metric("⚠️ Riesgo Actual", nivel_riesgo)

with c4:
    st.metric("🌱 Nivel Ambiental", nivel_ambiental)

st.divider()

st.header("🔔 Alertas Inteligentes")

if polvo > 60:
    st.warning("Alta concentración de polvo detectada.")

if agua < 50:
    st.error("Calidad de agua por debajo del nivel recomendado.")

if accidentes > 3:
    st.error("Incremento de incidentes operativos detectado.")

if eficiencia > 80:
    st.success("Excelente rendimiento operativo.")

st.divider()

st.header("🌱 Recomendaciones Ambientales")

if vegetacion < 50:
    st.write("• Implementar programa de reforestación.")

if polvo > 60:
    st.write("• Aplicar sistemas de control de polvo.")

if agua < 60:
    st.write("• Fortalecer monitoreo de recursos hídricos.")

if impacto_ambiental < 40:
    st.success("Indicadores ambientales dentro de parámetros aceptables.")

st.divider()

st.header("🧰 Materiales y recursos necesarios")

materiales = pd.DataFrame({
    "Material / Recurso": [
        "Computadora o laptop",
        "Internet",
        "Base de datos en la nube",
        "Licencias de IA",
        "Google Earth Engine",
        "IBM Watson",
        "ChatGPT",
        "Personal técnico",
        "Sensores opcionales"
    ],
    "Costo estimado (S/)": [
        0,
        50,
        100,
        150,
        100,
        100,
        100,
        300,
        100
    ]
})

st.dataframe(materiales, use_container_width=True)

st.divider()

st.header("💵 Costo y venta")

colA, colB, colC = st.columns(3)

colA.metric("Costo estimado", f"S/ {costo}")
colB.metric("Precio de venta", f"S/ {venta}")
colC.metric("Ganancia estimada", f"S/ {ganancia}")

st.write(f"ROI estimado: **{roi}%**")

st.divider()

st.header("🚨 Estado General del Proyecto")

if riesgo_terreno < 40 and impacto_ambiental < 40:
    st.success("OPERACIÓN ESTABLE")

elif riesgo_terreno < 70:
    st.warning("OPERACIÓN BAJO MONITOREO")

else:
    st.error("OPERACIÓN DE ALTO RIESGO")

st.divider()

st.header("📄 Reporte generado por ChatGPT")

if riesgo_terreno > 70 or impacto_ambiental > 70:
    recomendacion = "Se recomienda rediseñar rutas, reforzar seguridad y aplicar mitigación ambiental antes de iniciar operaciones."
elif potencial > 75 and impacto_ambiental < 60:
    recomendacion = "La zona tiene alta oportunidad minera y puede iniciar exploración responsable con control ambiental."
else:
    recomendacion = "El proyecto es viable, pero requiere monitoreo continuo y control técnico."

reporte = f"""
REPORTE TÉCNICO SIMULADO - SMART MINING AI

1. Resumen del proyecto:
Smart Mining AI es una plataforma inteligente para minería responsable que une Google Earth Engine, IBM Watson y ChatGPT en un solo sistema.

2. Análisis del terreno:
- Área evaluada: {area} hectáreas.
- Pendiente del terreno: {pendiente}%.
- Potencial mineral: {potencial}%.
- Riesgo geológico: {nivel_riesgo}.

3. Análisis ambiental:
- Nivel de polvo: {polvo}%.
- Calidad del agua: {agua}%.
- Impacto ambiental estimado: {nivel_ambiental}.

4. Operación minera:
- Volquetes disponibles: {volquetes}.
- Distancia de transporte: {distancia} km.
- Eficiencia operativa: {eficiencia}%.
- Seguridad estimada: {seguridad}%.

5. Costos y venta:
- Costo estimado: S/ {costo}.
- Precio de venta sugerido: S/ {venta}.
- Ganancia aproximada: S/ {ganancia}.
- ROI estimado: {roi}%.

6. Recomendación:
{recomendacion}

Conclusión:
La plataforma permite tomar mejores decisiones, reducir riesgos, mejorar la eficiencia y demostrar una minería más responsable, moderna y sostenible.
"""

st.text_area("Reporte automático", reporte, height=430)

st.download_button(
    label="📥 Descargar reporte en TXT",
    data=reporte,
    file_name="reporte_smart_mining_ai.txt",
    mime="text/plain"
)

st.divider()
