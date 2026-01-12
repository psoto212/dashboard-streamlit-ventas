
import os
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import gdown

st.set_page_config(page_title="Dashboard de Ventas", layout="wide")

@st.cache_data(show_spinner=False)
def load_data():
    FILE_ID_1 = "15ATUqIbO48YdjkHF20F0E0QJLLueDvT5"
    FILE_ID_2 = "1slAuUH1ltUyaf8IXDeyEOgtrhlBNS1VI"

    url1 = f"https://drive.google.com/uc?id={FILE_ID_1}"
    url2 = f"https://drive.google.com/uc?id={FILE_ID_2}"

    os.makedirs("data", exist_ok=True)
    path1 = "data/parte_1.csv"
    path2 = "data/parte_2.csv"

    if not os.path.exists(path1):
        gdown.download(url1, path1, quiet=False)
    if not os.path.exists(path2):
        gdown.download(url2, path2, quiet=False)

    df1 = pd.read_csv(path1, low_memory=False)
    df2 = pd.read_csv(path2, low_memory=False)
    df = pd.concat([df1, df2], ignore_index=True)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce").fillna(0.0)
    df["onpromotion"] = pd.to_numeric(df["onpromotion"], errors="coerce").fillna(0).astype(int)

    tx = (
        df[["date", "store_nbr", "state", "year", "transactions"]]
        .drop_duplicates(subset=["date", "store_nbr"])
        .copy()
    )
    tx["transactions"] = pd.to_numeric(tx["transactions"], errors="coerce").fillna(0.0)

    return df, tx

df, tx = load_data()

st.title("📊 Dashboard de Ventas")
st.write("Aplicación desplegable en Streamlit Cloud")
