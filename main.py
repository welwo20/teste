import streamlit as st
from streamlit_js_eval import get_geolocation
from streamlit_folium import st_folium
import pandas as pd
from src.database import buscar_incidentes, salvar_incidente
from src.map_utils import criar_mapa
from src.auth import pode_enviar

# Configurações da Página
st.set_page_config(
    page_title="Voz Urbana - ODS 16",
    page_icon="🛡️",
    layout="wide"
)

# CSS para o visual
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #002d54;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Título e Introdução
st.title("📢 Voz Urbana")
st.markdown("""
    Este mapa colaborativo georreferencia pontos de insegurança e infraestrutura em **Itaperuna**, 
    promovendo uma gestão pública mais eficaz e transparente (**ODS 16**).
""")

# --- CAPTURA DE GEOLOCALIZAÇÃO ---
# Solicita a localização ao navegador
loc = get_geolocation()

lat_auto, lng_auto = -21.1986, -41.8904

if loc and 'coords' in loc:
    try:
        lat_auto = float(loc['coords']['latitude'])
        lng_auto = float(loc['coords']['longitude'])
        st.success(f"📍 Localização capturada: {lat_auto}, {lng_auto}")
    except (KeyError, TypeError):
        st.info("Ajustando precisão do GPS...")
else:
    st.info("💡 Clique em 'Permitir' no navegador para capturar sua localização ou use os campos abaixo.")

# Barra Lateral (Sidebar) para Captura de Dados
with st.sidebar:
    st.header("📢 Novo Relato")
    
    categoria = st.selectbox(
        "Selecione a Categoria:",
        ["Falta de Iluminação", "Mato Alto / Terreno Abandonado", "Descarte de Lixo", "Ponto de Insegurança", "Outros"]
    )
    
    descricao = st.text_area("Descrição do Problema (Opcional):", placeholder="Ex: Poste queimado há 2 semanas...")
    
    st.divider()
    st.info("📍 Coordenadas do Relato:")
    
    # Os campos recebem o valor automático capturado pelo GPS
    lat = st.number_input("Latitude", format="%.6f", value=lat_auto)
    lng = st.number_input("Longitude", format="%.6f", value=lng_auto)

    if st.button("Enviar para a Nuvem"):
        if pode_enviar():
            sucesso = salvar_incidente(lat, lng, categoria, descricao)
            if sucesso:
                st.success("✅ Dados salvos com sucesso!")
                st.balloons()
                st.rerun() 
            else:
                st.error("❌ Erro ao acessar a Planilha Google.")
        else:
            st.warning("⚠️ Aguarde o tempo de segurança para reportar novamente.")

# Exibição do Mapa de Calor

# Busca os dados da Planilha
@st.cache_data(ttl=60)
def obter_dados_seguros():
    try:
        df = buscar_incidentes()
        if df is not None and not df.empty:
            # Padroniza colunas para evitar erros de busca
            df.columns = [c.lower().strip() for c in df.columns]
            return df
        return None
    except Exception:
        return None

dados_incidentes = obter_dados_seguros()

# --- EXIBIÇÃO DO MAPA ---
st.subheader("🗺️ Diagnóstico Geográfico de Itaperuna")

if dados_incidentes is not None and not dados_incidentes.empty:
    try:
        # Tratamento das colunas
        dados_incidentes.columns = [c.lower().strip() for c in dados_incidentes.columns]
        colunas_alvo = ['latitude', 'longitude', 'categoria']
        
        # Renderização do Mapa
        if all(col in dados_incidentes.columns for col in colunas_alvo):
            lista_mapa = dados_incidentes[colunas_alvo].values.tolist()
            mapa_objeto = criar_mapa(lista_mapa)
            
            if mapa_objeto:
                st_folium(
                    mapa_objeto, 
                    width="stretch", 
                    height=550, 
                    key="mapa_itaperuna_final"
                )
        else:
            st.warning("⚠️ Colunas esperadas não encontradas na planilha.")

        # Visualização da Tabela
        with st.expander("📊 Visualizar Tabela de Dados"):
            st.dataframe(dados_incidentes, width="stretch")

    except Exception as e:
        st.error(f"Erro ao renderizar o mapa: {e}")

else:
    # Este else cobre tanto o caso de erro na conexão quanto o de planilha vazia
    st.info("📡 Aguardando conexão ou primeiros relatos para gerar o mapa de calor.")
    st.caption("Se houver demora, tente atualizar a página ou verifique a conexão com o Google Sheets.")

# Rodapé
st.divider()
st.caption("Projeto de Extensão - Engenharia da Computação - Foco em Cidades Inteligentes e ODS 16.")
