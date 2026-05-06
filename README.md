# YouTube Analyzer 📊

Sistema completo de análise de canais do YouTube com estatísticas, análise de vídeos, engajamento, tendências e conteúdo.

## Funcionalidades

- 📈 **Estatísticas do Canal**: Inscritos, visualizações, total de vídeos, crescimento
- 📹 **Análise de Vídeos**: Títulos, descrições, duração, palavras-chave mais frequentes
- 💬 **Análise de Engajamento**: Curtidas, comentários, taxa de engajamento
- 📊 **Análise de Tendências**: Padrões de upload, melhor horário, evolução temporal
- 🎯 **Análise de Conteúdo**: Categorias, tópicos frequentes, distribuição de conteúdo
- 📄 **Relatórios**: Exportação em JSON, CSV e Dashboard interativo

## Requisitos

- Python 3.8+
- API Key do YouTube Data API v3

## Instalação

```bash
git clone https://github.com/heverttonzn/youtube-analyzer.git
cd youtube-analyzer
pip install -r requirements.txt
```

## Configuração

1. Obtenha sua API Key do YouTube:
   - Acesse: https://console.cloud.google.com/
   - Crie um novo projeto
   - Ative a API do YouTube Data v3
   - Crie uma credencial (API Key)

2. Crie um arquivo `.env`:
```
YOUTUBE_API_KEY=sua_chave_aqui
```

## Uso

```python
from analyzer import YouTubeAnalyzer

analyzer = YouTubeAnalyzer(api_key="sua_chave")

# Analisar um canal
channel_id = "UCxxxxx"
results = analyzer.analyze_channel(channel_id)

# Gerar relatórios
analyzer.export_json(results, "relatorio.json")
analyzer.export_csv(results, "relatorio.csv")
```

## Estrutura do Projeto

```
youtube-analyzer/
├── analyzer/
│   ├── __init__.py
│   ├── main.py
│   ├── channel_stats.py
│   ├── video_analysis.py
│   ├── engagement_analysis.py
│   ├── trend_analysis.py
│   ├── content_analysis.py
│   └── report_generator.py
├── examples/
│   └── example_usage.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Licença

MIT

## Autor

heverttonzn
