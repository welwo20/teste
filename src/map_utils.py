import folium
from folium.plugins import HeatMap
import json

def criar_mapa(dados):
    """
    Recebe uma lista de dados da planilha: [[lat, lng, tipo], ...]
    Retorna um objeto folium.Map configurado.
    """
    
    # Configuração inicial do Mapa
    centro = dados[0][:2] if dados else [-21.1986, -41.8904]
    
    mapa = folium.Map(
        location=centro,
        zoom_start=15,
        tiles="CartoDB positron", 
        control_scale=True
    )

    #  Procesamento das camadas quando existem dados
    if dados:
        coordenadas_apenas = [item[:2] for item in dados]
        
        # Adiciona a Camada de Calor
        HeatMap(coordenadas_apenas, radius=25, blur=15, min_opacity=0.5).add_to(mapa)

        # Adiciona Marcadores
        for item in dados:
            lat, lng, tipo = item
            folium.Marker(
                location=[lat, lng],
                popup=f"<b>Ocorrência:</b> {tipo}",
                icon=folium.Icon(color="red", icon="info-sign")
            ).add_to(mapa)

    # Camadas Adicionais
    folium.TileLayer('OpenStreetMap', name='Mapa de Ruas').add_to(mapa)
    folium.LayerControl().add_to(mapa)

  
    return mapa

def adicionar_limites_municipais(mapa):

    try:
        caminho_geojson = 'data/municipios.json'
        with open(caminho_geojson, 'r', encoding='utf-8') as f:
            geo_data = json.load(f)
            
        folium.GeoJson(
            geo_data,
            name='Limites de Itaperuna',
            style_function=lambda x: {
                'fillColor': '#002d54', 
                'color': '#002d54',
                'weight': 2,
                'fillOpacity': 0.1
            }
        ).add_to(mapa)
    except FileNotFoundError:
        print("Aviso: Arquivo GeoJSON não encontrado. Pulando limites municipais.")
        
    return mapa
