from pathlib import Path
import pandas as pd

TRANSPORTE = ['sigla_uf', 'id_municipio', 'id_municipio_nome']
MODAIS = ['tipo_veiculo', 'quantidade']

def carregar():
    origem = Path(__file__).parent / 'numero_veiculos.csv'
    tabela = pd.read_excel(origem, sheet_name='BR GR UF MU', header=None, skiprows=3, engine='calamine')
    blocos = []
    for i, tipoveiculo in enumerate(TRANSPORTE):
        bloco = tabela.iloc[:, [0] + list(range(1 + 6*i, 7 + 6*i))].copy()
        bloco.columns = ['Local'] + MODAIS
        bloco['Tipo do veiculo'] = tipoveiculo 
        blocos.append(bloco.melt(id_vars=['Local', 'Tipo do veiculo'], var_name='Transporte', value_name='Percentual'))
    dados = pd.concat(blocos, ignore_index=True)
    dados['Percentual'] = pd.to_numeric(dados['Percentual'], errors='coerce')
    dados['UF'] = dados['Local'].str.extract(r'\(([A-Z]{2})\)$')
    return dados

def agrupar(tabela):
    valores = tabela.set_index('Transporte')['Percentual']
    grupos = {'TRANSPORTE': ['Transporte coletivo'], 'tipo_veiculo': MODAIS[:1], 'quantidade': MODAIS[:2]}
    return pd.DataFrame([{'Categoria': nome, 'Percentual': valores.reindex(modais).sum(min_count=len(modais))} for nome, modais in grupos.items()])