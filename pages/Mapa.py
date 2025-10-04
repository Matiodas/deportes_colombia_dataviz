import pandas as pd
import geopandas as gpd
import folium
import streamlit as st
from streamlit_folium import st_folium

# =======================
# Cargar datos
# =======================
csv_url = "https://raw.githubusercontent.com/Kalbam/Datos_DATAVIZ/refs/heads/main/deporte_fisico.csv"
shapefile_path = "data/COLOMBIA/COLOMBIA.shp"

df = pd.read_csv(csv_url)
df.rename(columns={"Departamento": "DPTO_CNMBR"}, inplace=True)
gdf = gpd.read_file(shapefile_path, encoding="utf-8")

# =======================
# NORMALIZACIÓN MEJORADA DE NOMBRES
# =======================

# Función para normalizar texto
def normalizar_texto(s):
    if pd.isna(s):
        return s
    s = str(s).lower().strip()
    # Normalizar caracteres especiales
    mal_car = ['á', 'é', 'í', 'ó', 'ú', 'ñ', 'ü', '?']
    bien_car = ['a', 'e', 'i', 'o', 'u', 'n', 'u', 'n']
    for i in range(len(mal_car)):
        s = s.replace(mal_car[i], bien_car[i])
    # Eliminar puntos, comas y espacios extra
    s = s.replace('.', '').replace(',', '')
    s = ' '.join(s.split())
    return s

# Aplicar normalización primero
df["DPTO_CNMBR"] = df["DPTO_CNMBR"].apply(normalizar_texto)
gdf["DPTO_CNMBR"] = gdf["DPTO_CNMBR"].apply(normalizar_texto)

# Ahora aplicar reemplazos específicos DESPUÉS de la normalización
reemplazos_df = {
    "valle del cauca": "valle",
    "bogota dc": "bogota",
    "n de santander": "norte de santander",
    "n santander": "norte de santander"
}

reemplazos_gdf = {
    "valle del cauca": "valle",
    "bogota dc": "bogota", 
    "bogota d.c.": "bogota",
    "archipielago de san andres": "san andres",
    "san andres y providencia": "san andres"
}

# Aplicar reemplazos
df["DPTO_CNMBR"] = df["DPTO_CNMBR"].replace(reemplazos_df)
gdf["DPTO_CNMBR"] = gdf["DPTO_CNMBR"].replace(reemplazos_gdf)

# =======================
# Procesamiento de datos
# =======================
# Agrupar por departamento usando la columna "Valor"
df_sum = df.groupby("DPTO_CNMBR")["Valor"].mean().reset_index()

# Unir datos con geometría
Datos_tot = gdf.merge(df_sum, on="DPTO_CNMBR", how="left")

# =======================
# Mapa Folium con tooltips
# =======================
st.title("Mapa interactivo - Deporte físico en Colombia")

# Crear el mapa base
m = folium.Map(location=[4.5, -74], zoom_start=5)

# Añadir el choropleth
choropleth = folium.Choropleth(
    geo_data=Datos_tot,
    data=Datos_tot,
    columns=["DPTO_CNMBR", "Valor"],
    key_on="feature.properties.DPTO_CNMBR",
    fill_color="YlGnBu",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Promedio de práctica de deporte físico (Valor)",
    highlight=True
).add_to(m)

# Añadir tooltips interactivos
folium.GeoJson(
    Datos_tot,
    style_function=lambda feature: {
        'fillColor': 'transparent',
        'color': 'transparent',
        'weight': 0,
    },
    tooltip=folium.GeoJsonTooltip(
        fields=['DPTO_CNMBR', 'Valor'],
        aliases=['Departamento:', 'Valor promedio:'],
        localize=True,
        sticky=False,
        labels=True,
        style="""
            background-color: #F0EFEF;
            border: 2px solid black;
            border-radius: 3px;
            box-shadow: 3px;
        """,
        max_width=800,
    )
).add_to(m)

st_folium(m, width=800, height=500)

# =======================
# Información adicional - SOLO DATOS DEL DF
# =======================
st.subheader("Datos por departamento")

# Crear tabla solo con los departamentos que están en el DF original
df_display = df_sum.copy()
df_display['DPTO_CNMBR'] = df_display['DPTO_CNMBR'].str.title()
df_display['Valor'] = df_display['Valor'].round(2)
df_display = df_display.rename(columns={
    'DPTO_CNMBR': 'Departamento',
    'Valor': 'Valor Promedio'
})
df_display = df_display.sort_values('Valor Promedio', ascending=False)

st.dataframe(df_display, use_container_width=True)

# Mostrar estadísticas básicas
st.subheader("Resumen estadístico")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total departamentos con datos", len(df_display))
with col2:
    st.metric("Valor promedio nacional", f"{df_display['Valor Promedio'].mean():.2f}")
with col3:
    st.metric("Rango de valores", f"{df_display['Valor Promedio'].min():.2f} - {df_display['Valor Promedio'].max():.2f}")

