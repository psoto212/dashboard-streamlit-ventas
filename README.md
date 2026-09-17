# Dashboard de ventas

Base de una aplicación de ventas desarrollada en Python y Streamlit.

## Estado actual

Descarga dos CSV desde Google Drive si faltan en `data/`, los combina, normaliza fechas y ventas y prepara transacciones por fecha y tienda. La interfaz actual muestra un título y un mensaje introductorio; todavía no incluye gráficos ni filtros.

## Ejecutar

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## Estructura

- `app.py`: carga de datos y aplicación Streamlit.
- `requirements.txt`: dependencias.
- `data/`: CSV descargados al ejecutar.

## Datos

Columnas necesarias: `date`, `sales`, `onpromotion`, `store_nbr`, `state`, `year` y `transactions`. La descarga requiere que los archivos configurados en Google Drive sigan disponibles. También pueden colocarse como `data/parte_1.csv` y `data/parte_2.csv`.

Documentación basada en la lectura del código. Ejecución y disponibilidad de datos externos no verificadas.
