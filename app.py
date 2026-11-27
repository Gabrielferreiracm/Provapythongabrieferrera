import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from dados import MODAIS, TRANSPORTE, agrupar, carregar


st.set_page_config(page_title="Transporte no Brasil", layout="wide")


@st.cache_data
def carregar_dados() -> pd.DataFrame:
    """Carrega a base uma vez por sessão para evitar leituras repetidas."""
    return carregar()


def formatar_percentual(valor: float | None) -> str:
    """Converte um percentual para o padrão brasileiro ou indica falta de dado."""
    return "Sem dados" if valor is None or pd.isna(valor) else f"{valor:.2f}%".replace(".", ",")


def criar_grafico_rosca(dados: pd.DataFrame):
    """Monta o gráfico de participação dos meios de transporte."""
    fig = px.pie(dados, names="Transporte", values="Percentual", hole=0.5,
                 category_orders={"Transporte": MODAIS})
    fig.update_traces(texttemplate="%{value:.1f}%",
                      hovertemplate="%{label}: %{value:.1f}%<extra></extra>")
    return fig