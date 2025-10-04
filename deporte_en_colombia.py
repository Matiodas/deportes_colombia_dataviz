import streamlit as st

st.set_page_config(page_title="Deporte Físico en Colombia", layout="wide")

st.title("Deporte físico en Colombia")
st.markdown("""
Este proyecto analiza la base de datos de práctica de **deporte físico** en Colombia,
utilizando visualizaciones interactivas.  

En el menú lateral encontrarás:
- **Mapa**: Distribución geográfica del deporte físico por departamento.
- **Dashboard**: Análisis descriptivo con gráficos y comparaciones.
""")

# Contexto escrito
st.markdown("---")
st.subheader("Contexto del Estudio")

st.markdown("""
Se está realizando un estudio sobre la práctica de actividad física y deporte en Colombia, 
con el objetivo de entender los patrones de comportamiento deportivo a nivel nacional. 
El análisis se centra en evaluar cómo varía la práctica deportiva entre diferentes 
departamentos del país y across distintas categorías de actividad física.

Este estudio permite identificar regiones con mayor y menor participación en actividades 
deportivas, así como detectar oportunidades para promover hábitos saludables en 
poblaciones con menores índices de práctica física. Los datos recopilados proporcionan 
una visión integral del estado actual del deporte en Colombia, sirviendo como base para 
la toma de decisiones en políticas públicas y programas de promoción de la salud.

El análisis incluye la evaluación de tres categorías principales de actividad física, 
permitiendo una comprensión detallada de los tipos de ejercicio que predominan en cada 
región y las preferencias deportivas de la población colombiana.
""")

st.image("https://upload.wikimedia.org/wikipedia/commons/2/21/Flag_of_Colombia.svg", 
         caption="Colombia", 
         use_container_width=True)