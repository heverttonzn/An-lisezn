import json
import csv
from datetime import datetime

class ReportGenerator:
    """
    Classe para gerar relatórios em diferentes formatos.
    """
    
    def export_json(self, results, filename="relatorio.json"):
        """
        Exporta resultados em JSON.
        
        Args:
            results (dict): Dados da análise
            filename (str): Nome do arquivo
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2, default=str)
        except Exception as e:
            print(f"Erro ao exportar JSON: {e}")
    
    def export_csv(self, results, filename="relatorio.csv"):
        """
        Exporta resumo dos resultados em CSV.
        
        Args:
            results (dict): Dados da análise
            filename (str): Nome do arquivo
        """
        try:
            data = []
            
            # Adiciona dados do canal
            canal = results.get("canal", {})
            data.append({
                "Tipo": "Canal",
                "Métrica": "Nome",
                "Valor": canal.get("nome", "N/A")
            })
            data.append({
                "Tipo": "Canal",
                "Métrica": "Inscritos",
                "Valor": canal.get("inscritos", "N/A")
            })
            data.append({
                "Tipo": "Canal",
                "Métrica": "Total de Visualizações",
                "Valor": canal.get("total_visualizacoes", "N/A")
            })
            data.append({
                "Tipo": "Canal",
                "Métrica": "Total de Vídeos",
                "Valor": canal.get("total_videos", "N/A")
            })
            
            # Adiciona dados de engajamento
            engajamento = results.get("engajamento", {})
            data.append({
                "Tipo": "Engajamento",
                "Métrica": "Taxa de Curtida (%)",
                "Valor": engajamento.get("taxa_curtida_percentual", "N/A")
            })
            data.append({
                "Tipo": "Engajamento",
                "Métrica": "Taxa de Comentário (%)",
                "Valor": engajamento.get("taxa_comentario_percentual", "N/A")
            })
            data.append({
                "Tipo": "Engajamento",
                "Métrica": "Taxa Geral (%)",
                "Valor": engajamento.get("taxa_engajamento_geral", "N/A")
            })
            
            # Adiciona dados de conteúdo
            conteudo = results.get("conteudo", {})
            data.append({
                "Tipo": "Conteúdo",
                "Métrica": "Duração Média (minutos)",
                "Valor": conteudo.get("duracao_media_minutos", "N/A")
            })
            
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=["Tipo", "Métrica", "Valor"])
                writer.writeheader()
                writer.writerows(data)
        
        except Exception as e:
            print(f"Erro ao exportar CSV: {e}")
    
    def generate_html_dashboard(self, results, filename="dashboard.html"):
        """
        Gera um dashboard HTML interativo.
        
        Args:
            results (dict): Dados da análise
            filename (str): Nome do arquivo
        """
        try:
            canal = results.get("canal", {})
            engajamento = results.get("engajamento", {})
            conteudo = results.get("conteudo", {})
            tendencias = results.get("tendencias", {})
            
            html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YouTube Analyzer - Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        header {{
            text-align: center;
            color: white;
            margin-bottom: 40px;
        }}
        
        h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .subtitle {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        
        .card {{
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s, box-shadow 0.3s;
        }}
        
        .card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.3);
        }}
        
        .card h3 {{
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.1em;
        }}
        
        .stat {{
            margin: 10px 0;
            padding: 10px;
            background: #f5f5f5;
            border-left: 4px solid #667eea;
            border-radius: 4px;
        }}
        
        .stat-label {{
            color: #666;
            font-size: 0.9em;
            margin-bottom: 5px;
        }}
        
        .stat-value {{
            color: #333;
            font-size: 1.8em;
            font-weight: bold;
        }}
        
        .section-title {{
            color: white;
            font-size: 1.8em;
            margin-top: 40px;
            margin-bottom: 20px;
        }}
        
        .timestamp {{
            color: white;
            text-align: center;
            margin-top: 40px;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📊 YouTube Analyzer Dashboard</h1>
            <p class="subtitle">Análise Completa do Canal: {canal.get('nome', 'N/A')}</p>
        </header>
        
        <div class="grid">
            <div class="card">
                <h3>📈 Estatísticas do Canal</h3>
                <div class="stat">
                    <div class="stat-label">Inscritos</div>
                    <div class="stat-value">{canal.get('inscritos', 0):,}</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Total de Visualizações</div>
                    <div class="stat-value">{canal.get('total_visualizacoes', 0):,}</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Total de Vídeos</div>
                    <div class="stat-value">{canal.get('total_videos', 0)}</div>
                </div>
            </div>
            
            <div class="card">
                <h3>💬 Engajamento Geral</h3>
                <div class="stat">
                    <div class="stat-label">Taxa de Curtida</div>
                    <div class="stat-value">{engajamento.get('taxa_curtida_percentual', 0):.2f}%</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Taxa de Comentário</div>
                    <div class="stat-value">{engajamento.get('taxa_comentario_percentual', 0):.2f}%</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Taxa Total</div>
                    <div class="stat-value">{engajamento.get('taxa_engajamento_geral', 0):.2f}%</div>
                </div>
            </div>
            
            <div class="card">
                <h3>🎯 Conteúdo</h3>
                <div class="stat">
                    <div class="stat-label">Duração Média</div>
                    <div class="stat-value">{conteudo.get('duracao_media_minutos', 0):.1f} min</div>
                </div>
            </div>
        </div>
        
        <div class="section-title">📹 Vídeos com Melhor Engajamento</div>
        <div class="grid">
            {self._generate_video_cards(engajamento.get('videos_melhor_engajamento', []))}
        </div>
        
        <div class="timestamp">
            <p>Relatório gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
"""
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html)
        
        except Exception as e:
            print(f"Erro ao gerar dashboard HTML: {e}")
    
    def _generate_video_cards(self, videos):
        """
        Gera cards HTML para vídeos.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            str: HTML dos cards
        """
        cards = ""
        for video in videos:
            card = f"""
            <div class="card">
                <h3>{video.get('titulo', 'N/A')[:40]}...</h3>
                <div class="stat">
                    <div class="stat-label">Taxa de Engajamento</div>
                    <div class="stat-value">{video.get('taxa_engajamento', 0):.2f}%</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Visualizações</div>
                    <div class="stat-value">{video.get('visualizacoes', 0):,}</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Curtidas</div>
                    <div class="stat-value">{video.get('curtidas', 0):,}</div>
                </div>
                <div class="stat">
                    <div class="stat-label">Comentários</div>
                    <div class="stat-value">{video.get('comentarios', 0):,}</div>
                </div>
            </div>
            """
            cards += card
        
        return cards
