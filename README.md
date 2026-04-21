# 📍 Voz urbana - Inteligência Urbana e Cidadania (ODS 16)

O **VOZ URBANA** é um WebApp colaborativo desenvolvido como projeto de extensão universitária por alunos de **Arquitetura, Engenharia civil, Engenharia da Computação**. O objetivo é mapear áreas com déficit de infraestrutura (iluminação pública, manutenção de vias e vigilância) que impactam diretamente na segurança e bem-estar da população de **Itaperuna-RJ**.

---

##  Objetivo e Impacto Social (ODS 16)
Alinhado com o Objetivo de Desenvolvimento Sustentável 16 da ONU (**Paz, Justiça e Instituições Eficazes**), este projeto visa:
- **Transparência:** Gerar dados reais sobre a infraestrutura urbana.
- **Participação Social:** Dar voz ao cidadão para reportar problemas em tempo real.
- **Eficácia Institucional:** Fornecer um "Mapa de Calor" georreferenciado que pode auxiliar órgãos públicos na tomada de decisão e priorização de manutenções.

---

## Funcionalidades Principais
- **Mapa Interativo:** Visualização de incidentes em tempo real utilizando a biblioteca Folium.
- **Mapa de Calor (HeatMap):** Identificação visual de zonas de maior risco ou abandono.
- **Reporte Geolocalizado:** Interface simples para o cidadão enviar denúncias de falta de luz, mato alto ou lixo.
- **Segurança de Dados:** Sistema de travas contra envios duplicados e proteção de banco de dados via Firebase.

---

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** [Python 3.x](https://www.python.org/)
- **Interface Web:** [Streamlit](https://streamlit.io/)
- **Geolocalização:** [Folium](https://python-visualization.github.io/folium/) & Leaflet.js
- **Armazenamento de Dados:** [Google Sheets](https://docs.google.com/spreadsheets/)
- **Controle de Versão:** Git & GitHub

---

## 📂 Estrutura do Projeto
```text
Voz-urbana/
├── main.py              # Interface principal do usuário
├── src/                 # Núcleo da lógica do sistema
│   ├── database.py      # Conexão e persistência (GoogleSheets)
│   ├── map_utils.py     # Processamento de mapas e calor
│   ├── auth.py          # Travas de segurança e validação
│   └── __init__.py      # Inicializador de pacote
├── .streamlit/          # Configurações de tema e UI
└── data/                # Arquivos auxiliares (GeoJSON)