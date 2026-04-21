import streamlit as st
import time

def pode_enviar():

    # Verifica se o utilizador atual pode realizar um novo envio.
    # Retorna True se permitido, False caso contrário.
    
    # Definir o tempo de espera (Cooldown) entre envios
    # Para testes, usar 60s. Para produção, melhor usar 1h.
    TEMPO_ESPERA = 60 

    # Inicializar a variável de controle na sessão do utilizador
    if 'ultimo_envio' not in st.session_state:
        st.session_state.ultimo_envio = 0

    agora = time.time()
    tempo_passado = agora - st.session_state.ultimo_envio

    # Validar se o tempo de espera já passou
    if tempo_passado >= TEMPO_ESPERA:
        return True
    else:
        return False

def tempo_restante():
    # Retorna quantos segundos faltam para o próximo envio permitido.

    TEMPO_ESPERA = 60
    agora = time.time()
    restante = TEMPO_ESPERA - (agora - st.session_state.ultimo_envio)
    return int(restante) if restante > 0 else 0
