# Aplicación geoespacial de ejemplo — Felinos de Costa Rica

Aplicación [Streamlit](https://streamlit.io/) de ejemplo para el curso **TPB708 - Programación en SIG** (maestría de la Universidad Nacional y la Universidad de Costa Rica).

La aplicación combina los tres tipos de salida desarrollados en las tareas del curso, en una sola interfaz web interactiva:

- una **tabla** de datos (pandas),
- un **gráfico** de cantidad de registros por especie (Plotly),
- un **mapa** de registros de presencia (folium + streamlit-folium).

Sirve como base para el proyecto final del curso.

## Datos

- Registros de presencia de felinos (Felidae) de Costa Rica: [GBIF](https://www.gbif.org/) (`datos/felidos.csv`).
- Provincias de Costa Rica: [Instituto Geográfico Nacional (IGN)](https://www.snitcr.go.cr/) (`datos/provincias.gpkg`).

## Ejecución en la computadora local

Clone o descargue el repositorio y, desde un ambiente con las bibliotecas de `requirements.txt` instaladas, ejecute:

```bash
streamlit run app.py
```

Este comando inicia un servidor web de desarrollo y abre la aplicación en el navegador.

## Publicación en Streamlit Cloud

1. Asegúrese de que el repositorio incluya el archivo `requirements.txt` con las bibliotecas que usa la aplicación.
2. Ingrese a [Streamlit Cloud](https://streamlit.io/cloud), inicie sesión con su cuenta de GitHub y seleccione este repositorio para publicar la aplicación.
