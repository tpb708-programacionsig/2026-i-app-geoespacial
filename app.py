# Aplicación Streamlit de ejemplo: registros de presencia de felinos (Felidae)
# de Costa Rica. Combina una tabla (pandas), un gráfico (Plotly) y un mapa
# (folium + streamlit-folium), siguiendo el patrón de las tareas del curso
# TPB708 - Programación en SIG.

import pandas as pd
import geopandas as gpd
import plotly.express as px
import folium
import streamlit as st
from streamlit_folium import st_folium


# ----- Fuentes de datos -----

# Registros de presencia de felinos de Costa Rica (GBIF, formato TSV)
URL_REGISTROS = "datos/felidos.csv"

# Capa de provincias de Costa Rica (Instituto Geográfico Nacional)
URL_PROVINCIAS = "datos/provincias.gpkg"


# ----- Funciones para recuperar los datos (en caché) -----

# El decorador @st.cache_data evita recargar los datos en cada interacción
@st.cache_data
def cargar_registros():
    columnas = [
        "species",
        "stateProvince",
        "locality",
        "year",
        "decimalLatitude",
        "decimalLongitude",
    ]
    registros = pd.read_csv(URL_REGISTROS, sep="\t")[columnas]
    # Se conservan únicamente los registros con especie y coordenadas
    registros = registros.dropna(
        subset=["species", "decimalLatitude", "decimalLongitude"]
    )
    return registros


@st.cache_data
def cargar_provincias():
    provincias = gpd.read_file(URL_PROVINCIAS)
    return provincias.to_crs(4326)


# ----- Configuración de la página -----

st.set_page_config(page_title="Felinos de Costa Rica", layout="wide")

st.title("Registros de presencia de felinos (Felidae) de Costa Rica")
st.markdown(
    "Esta aplicación de ejemplo muestra registros de presencia de felinos "
    "silvestres de Costa Rica. Los datos provienen de "
    "[GBIF](https://www.gbif.org/) y la capa de provincias del "
    "[Instituto Geográfico Nacional (IGN)](https://www.snitcr.go.cr/)."
)


# ----- Carga de los datos -----

registros = cargar_registros()
provincias = cargar_provincias()


# ----- Control de selección en la barra lateral -----

especies = sorted(registros["species"].unique())
especie_seleccionada = st.sidebar.selectbox(
    "Especie", options=["(Todas las especies)"] + especies
)

if especie_seleccionada == "(Todas las especies)":
    registros_filtrados = registros
else:
    registros_filtrados = registros[registros["species"] == especie_seleccionada]

st.sidebar.metric("Registros mostrados", len(registros_filtrados))


# ----- Tabla -----

st.header("Tabla de registros")
st.dataframe(registros_filtrados, use_container_width=True, hide_index=True)


# ----- Gráfico (Plotly) -----

st.header("Cantidad de registros por especie")
conteo = registros_filtrados["species"].value_counts().reset_index()
conteo.columns = ["species", "cantidad"]
grafico = px.bar(
    conteo,
    x="cantidad",
    y="species",
    orientation="h",
    labels={"cantidad": "Cantidad de registros", "species": "Especie"},
)
grafico.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(grafico, use_container_width=True)


# ----- Mapa (folium + streamlit-folium) -----

st.header("Mapa de registros")
mapa = folium.Map(location=[9.8, -84.0], zoom_start=7, tiles="CartoDB positron")

# Capa de provincias
folium.GeoJson(
    data=provincias,
    name="Provincias",
    style_function=lambda _: {
        "color": "#3186cc",
        "weight": 1,
        "fillOpacity": 0.05,
    },
).add_to(mapa)

# Capa de registros de presencia
capa_registros = folium.FeatureGroup(name="Registros de felinos")
for _, registro in registros_filtrados.iterrows():
    folium.CircleMarker(
        location=[registro["decimalLatitude"], registro["decimalLongitude"]],
        radius=3,
        color="#cc3131",
        fill=True,
        fill_opacity=0.7,
        popup=f"{registro['species']} ({registro['year']:.0f})",
    ).add_to(capa_registros)
capa_registros.add_to(mapa)

folium.LayerControl().add_to(mapa)

st_folium(mapa, use_container_width=True, height=600)
