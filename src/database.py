import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime, timedelta

def conectar_planilha():
    """
    Estabelece a conexão com o Google Sheets.
    Certifique-se de que o link está no seu .streamlit/secrets.toml
    """
    try:
        return st.connection("gsheets", type=GSheetsConnection)
    except Exception as e:
        st.error(f"Erro de conexão: {e}")
        return None

def buscar_incidentes():
    """
    Lê os dados da planilha. Retorna um DataFrame vazio se houver erro.
    """
    conn = conectar_planilha()
    if conn:
        try:
            # ttl="0" evita que o Streamlit mostre dados antigos (cache)
            df = conn.read(ttl="0")
            return df if df is not None else pd.DataFrame()
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()

def salvar_incidente(lat, lng, categoria, descricao):
    """
    Adiciona um novo relato à planilha sem apagar o que já existe.
    """
    conn = conectar_planilha()
    if conn:
        try:
            # 1. Tenta ler os dados atuais
            try:
                df_atual = conn.read(ttl="0")
            except:
                df_atual = pd.DataFrame()
            
            # 2. Cria a nova linha com os dados do formulário
            data_hora_br = datetime.now() - timedelta(hours=3)
            
            novo_registro = pd.DataFrame([{
                "DataHora": data_hora_br.strftime("%d/%m/%Y %H:%M"),
                "Categoria": categoria,
                "Descricao": descricao,
                "Latitude": float(lat),
                "Longitude": float(lng)
            }])
            
            # 3. Une os dados (se df_atual estiver vazio, ele cria a primeira linha)
            df_final = pd.concat([df_atual, novo_registro], ignore_index=True)
            
            # 4. Atualiza a planilha online
            conn.update(data=df_final)
            return True
        except Exception as e:
            st.error(f"Erro técnico ao salvar: {e}")
            return False
    return False
