import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# =======================
# Configuración de la página
# =======================
st.set_page_config(
    page_title="Dashboard Deporte Físico - Colombia",
    page_icon="🏃",
    layout="wide"
)

# =======================
# Cargar datos
# =======================
csv_url = "https://raw.githubusercontent.com/Kalbam/Datos_DATAVIZ/refs/heads/main/deporte_fisico.csv"
df = pd.read_csv(csv_url)

# Renombrar columnas
df.rename(columns={
    "Departamento": "DPTO_CNMBR",
    "Categoría": "categoria",
    "Valor": "porcentaje"
}, inplace=True)

# =======================
# Procesamiento de datos
# =======================
# Calcular métricas principales
df_mean = df.groupby("DPTO_CNMBR")["porcentaje"].mean().reset_index()
df_categoria_mean = df.groupby("categoria")["porcentaje"].mean().reset_index()
total_registros = len(df)
promedio_nacional = df['porcentaje'].mean()

# Ordenar departamentos por promedio (de mayor a menor)
df_mean_sorted = df_mean.sort_values('porcentaje', ascending=False)
df_mean_sorted = df_mean_sorted.reset_index(drop=True)
df_mean_sorted['Ranking'] = df_mean_sorted.index + 1

top5_deptos = df_mean_sorted.head(5)
bottom5_deptos = df_mean_sorted.tail(5)

# =======================
# HEADER EJECUTIVO
# =======================
st.title("Dashboard Ejecutivo - Práctica de Deporte Físico en Colombia")
st.markdown("---")

# =======================
# KPI PRINCIPALES
# =======================
st.subheader("Métricas Clave Nacionales")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Promedio Nacional", 
        value=f"{promedio_nacional:.1%}",
        delta=f"Base: {total_registros} registros"
    )

with col2:
    mejor_depto = df_mean_sorted.iloc[0]
    st.metric(
        label="Mejor Departamento", 
        value=mejor_depto['DPTO_CNMBR'],
        delta=f"{mejor_depto['porcentaje']:.1%}"
    )

with col3:
    peor_depto = df_mean_sorted.iloc[-1]
    st.metric(
        label="Departamento a Mejorar", 
        value=peor_depto['DPTO_CNMBR'],
        delta=f"{peor_depto['porcentaje']:.1%}",
        delta_color="inverse"
    )

with col4:
    variabilidad = df['porcentaje'].std()
    st.metric(
        label="Variabilidad Nacional", 
        value=f"{variabilidad:.3f}",
        help="Desviación estándar - Mide la dispersión de los datos"
    )

st.markdown("---")

# =======================
# PRIMERA FILA: VISIÓN NACIONAL
# =======================
col1, col2 = st.columns([2, 1])

with col1:
    # Mapa de calor por departamento
    st.subheader("Mapa de Calor por Departamento")
    
    # Crear tabla pivot para heatmap
    heatmap_data = df.pivot_table(
        index='DPTO_CNMBR', 
        columns='categoria', 
        values='porcentaje', 
        aggfunc='mean'
    ).fillna(0)
    
    fig_heatmap = px.imshow(
        heatmap_data,
        title="Promedio por Departamento y Categoría",
        color_continuous_scale="Viridis",
        aspect="auto",
        labels=dict(x="Categoría", y="Departamento", color="Porcentaje")
    )
    fig_heatmap.update_layout(height=400)
    st.plotly_chart(fig_heatmap, use_container_width=True)

with col2:
    # Top 5 departamentos
    st.subheader("Mejores 5 Departamentos")
    
    fig_top = px.bar(
        top5_deptos,
        y='DPTO_CNMBR',
        x='porcentaje',
        orientation='h',
        color='porcentaje',
        color_continuous_scale="greens"
    )
    fig_top.update_layout(
        height=200, 
        showlegend=False,
        yaxis={'categoryorder': 'total ascending'},
        margin=dict(t=30, b=30)
    )
    fig_top.update_xaxes(title_text="Porcentaje")
    fig_top.update_yaxes(title_text="Departamento")
    st.plotly_chart(fig_top, use_container_width=True)
    
    # Bottom 5 departamentos
    st.subheader("Departamentos con Oportunidad")
    
    fig_bottom = px.bar(
        bottom5_deptos,
        y='DPTO_CNMBR',
        x='porcentaje',
        orientation='h',
        color='porcentaje',
        color_continuous_scale="reds"
    )
    fig_bottom.update_layout(
        height=200, 
        showlegend=False,
        yaxis={'categoryorder': 'total descending'},
        margin=dict(t=30, b=30)
    )
    fig_bottom.update_xaxes(title_text="Porcentaje")
    fig_bottom.update_yaxes(title_text="Departamento")
    st.plotly_chart(fig_bottom, use_container_width=True)

# =======================
# SEGUNDA FILA: ANÁLISIS POR CATEGORÍA
# =======================
st.subheader("Análisis por Categoría")
col1, col2 = st.columns(2)

with col1:
    # Performance por categoría
    fig_categoria = px.bar(
        df_categoria_mean.sort_values('porcentaje', ascending=False),
        x='categoria',
        y='porcentaje',
        title="Performance Promedio por Categoría",
        color='porcentaje',
        color_continuous_scale="blues"
    )
    fig_categoria.update_traces(
        texttemplate='%{y:.1%}',
        textposition='outside'
    )
    fig_categoria.update_layout(height=400)
    st.plotly_chart(fig_categoria, use_container_width=True)

with col2:
    # Scatter plot por categoría y departamento
    st.subheader("Relación Categoría vs Departamento")
    
    # Promedio por departamento y categoría
    scatter_data = df.groupby(['DPTO_CNMBR', 'categoria'])['porcentaje'].mean().reset_index()
    
    fig_scatter = px.scatter(
        scatter_data,
        x='DPTO_CNMBR',
        y='porcentaje',
        color='categoria',
        size='porcentaje',
        title="Distribución por Departamento y Categoría",
        height=400
    )
    fig_scatter.update_layout(xaxis_tickangle=45)
    st.plotly_chart(fig_scatter, use_container_width=True)

# =======================
# TERCERA FILA: ANÁLISIS DETALLADO POR DEPARTAMENTO
# =======================
st.markdown("---")
st.subheader("Análisis Detallado por Departamento")

# Selector de departamento
depto_seleccionado = st.selectbox(
    "Seleccione un departamento para análisis detallado:",
    sorted(df["DPTO_CNMBR"].unique()),
    key="depto_selector"
)

if depto_seleccionado:
    # Datos del departamento seleccionado
    depto_data = df[df["DPTO_CNMBR"] == depto_seleccionado]
    promedio_depto = depto_data['porcentaje'].mean()
    categorias_depto = depto_data.groupby('categoria')['porcentaje'].mean().reset_index()
    
    # CORRECCIÓN: Obtener la posición REAL del dataframe ordenado
    depto_info = df_mean_sorted[df_mean_sorted['DPTO_CNMBR'] == depto_seleccionado]
    if not depto_info.empty:
        posicion_real = depto_info['Ranking'].iloc[0]
        total_deptos = len(df_mean_sorted)
    else:
        posicion_real = len(df_mean_sorted) + 1
        total_deptos = len(df_mean_sorted)
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        # Gráfico de barras por categoría
        fig_depto = px.bar(
            categorias_depto.sort_values('porcentaje', ascending=False),
            x='categoria',
            y='porcentaje',
            title=f"Performance por Categoría - {depto_seleccionado}",
            color='porcentaje',
            color_continuous_scale="purples"
        )
        fig_depto.update_traces(
            texttemplate='%{y:.1%}',
            textposition='outside'
        )
        st.plotly_chart(fig_depto, use_container_width=True)
    
    with col2:
        # KPI del departamento
        st.metric(
            label=f"Promedio {depto_seleccionado}",
            value=f"{promedio_depto:.1%}",
            delta=f"vs Nacional: {promedio_depto - promedio_nacional:+.1%}",
            delta_color="normal" if promedio_depto > promedio_nacional else "inverse"
        )
        
        # Posición en ranking CORREGIDA
        st.metric(
            label="Posición Nacional",
            value=f"{posicion_real}° de {total_deptos}",
            delta=f"Top {int((posicion_real/total_deptos)*100)}%"
        )
    
    with col3:
        # Comparativa con benchmarks
        st.info("Comparativa con Benchmarks")
        mejor_cat = categorias_depto.loc[categorias_depto['porcentaje'].idxmax()]
        peor_cat = categorias_depto.loc[categorias_depto['porcentaje'].idxmin()]
        
        st.write(f"**Mejor categoría:** {mejor_cat['categoria']} ({mejor_cat['porcentaje']:.1%})")
        st.write(f"**Categoría con mayor oportunidad:** {peor_cat['categoria']} ({peor_cat['porcentaje']:.1%})")

# =======================
# TABLA EJECUTIVA RESUMEN
# =======================
st.markdown("---")
st.subheader("Tabla Resumen Ejecutiva")

# Mostrar tabla con formato ejecutivo
resumen_display = df_mean_sorted[['Ranking', 'DPTO_CNMBR', 'porcentaje']].copy()
resumen_display['porcentaje'] = resumen_display['porcentaje'].round(3)
resumen_display = resumen_display.rename(columns={
    'DPTO_CNMBR': 'Departamento',
    'porcentaje': 'Score Promedio'
})

st.dataframe(
    resumen_display,
    use_container_width=True,
    hide_index=True
)

# =======================
# INSIGHTS Y RECOMENDACIONES
# =======================
st.markdown("---")
st.subheader("Insights y Recomendaciones Estratégicas")

col1, col2 = st.columns(2)

with col1:
    st.success("Fortalezas Identificadas:")
    st.write(f"- **{df_mean_sorted.iloc[0]['DPTO_CNMBR']}** lidera con {df_mean_sorted.iloc[0]['porcentaje']:.1%}")
    st.write(f"- **{df_categoria_mean.loc[df_categoria_mean['porcentaje'].idxmax()]['categoria']}** es la categoría más fuerte")
    st.write(f"- {len(df_mean_sorted[df_mean_sorted['porcentaje'] > promedio_nacional])} departamentos superan el promedio nacional")

with col2:
    st.warning("Oportunidades de Mejora:")
    st.write(f"- **{df_mean_sorted.iloc[-1]['DPTO_CNMBR']}** requiere atención inmediata ({df_mean_sorted.iloc[-1]['porcentaje']:.1%})")
    st.write(f"- **{df_categoria_mean.loc[df_categoria_mean['porcentaje'].idxmin()]['categoria']}** es la categoría con mayor oportunidad a nivel nacional")
    st.write(f"- {len(df_mean_sorted[df_mean_sorted['porcentaje'] < promedio_nacional])} departamentos están por debajo del promedio")

# =======================
# EXPLICACIÓN: "CATEGORÍA CON MAYOR OPORTUNIDAD"
# =======================
st.markdown("---")
st.subheader("Explicación Técnica")

st.write("""
**¿Qué significa 'Categoría con mayor oportunidad'?**

En el contexto de este análisis, se refiere a la categoría que presenta el **menor porcentaje de práctica deportiva** dentro de un departamento específico. 

**Interpretación:**
- Es la categoría donde hay **más espacio para mejorar**
- Representa la **oportunidad de crecimiento** más significativa
- Indica dónde enfocar **esfuerzos y recursos** para aumentar la práctica deportiva

**Ejemplo práctico:**
Si en Antioquia la categoría 'A' tiene 52.2% y es la más baja, significa que:
- Las intervenciones en categoría 'A' tendrían el mayor impacto potencial
- Existe una oportunidad clara de aumentar casi 8% vs la categoría líder (B: 59.4%)
- Es el área donde las estrategias de promoción podrían ser más efectivas
""")

# =======================
# FOOTER
# =======================
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "Reporte Ejecutivo - Práctica de Deporte Físico en Colombia | "
    f"Última actualización: {pd.Timestamp.now().strftime('%d/%m/%Y')}"
    "</div>",
    unsafe_allow_html=True
)