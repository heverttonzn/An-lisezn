import os
from dotenv import load_dotenv
from googleapiclient.discovery import build
from .channel_stats import ChannelStats
from .video_analysis import VideoAnalysis
from .engagement_analysis import EngagementAnalysis
from .trend_analysis import TrendAnalysis
from .content_analysis import ContentAnalysis
from .report_generator import ReportGenerator

load_dotenv()

class YouTubeAnalyzer:
    """
    Classe principal para análise completa de canais do YouTube.
    """
    
    def __init__(self, api_key=None):
        """
        Inicializa o analisador do YouTube.
        
        Args:
            api_key (str): Chave da API do YouTube. Se não fornecida, busca em .env
        """
        self.api_key = api_key or os.getenv("YOUTUBE_API_KEY")
        if not self.api_key:
            raise ValueError("API Key do YouTube não encontrada. Configure em .env ou passe como parâmetro.")
        
        self.youtube = build("youtube", "v3", developerKey=self.api_key)
        self.channel_stats = ChannelStats(self.youtube)
        self.video_analysis = VideoAnalysis(self.youtube)
        self.engagement_analysis = EngagementAnalysis(self.youtube)
        self.trend_analysis = TrendAnalysis(self.youtube)
        self.content_analysis = ContentAnalysis(self.youtube)
        self.report_generator = ReportGenerator()
    
    def analyze_channel(self, channel_id):
        """
        Realiza análise completa de um canal do YouTube.
        
        Args:
            channel_id (str): ID do canal do YouTube
        
        Returns:
            dict: Dados completos da análise
        """
        print(f"Analisando canal: {channel_id}...")
        
        # Coleta dados básicos do canal
        print("📊 Coletando estatísticas do canal...")
        stats = self.channel_stats.get_channel_stats(channel_id)
        
        # Analisa vídeos
        print("📹 Analisando vídeos...")
        videos = self.video_analysis.get_videos_data(channel_id)
        
        # Calcula engajamento
        print("💬 Calculando engajamento...")
        engagement = self.engagement_analysis.calculate_engagement(videos)
        
        # Analisa tendências
        print("📈 Analisando tendências...")
        trends = self.trend_analysis.analyze_trends(videos)
        
        # Analisa conteúdo
        print("🎯 Analisando conteúdo...")
        content = self.content_analysis.analyze_content(videos)
        
        # Compila resultados
        results = {
            "canal": stats,
            "videos": videos,
            "engajamento": engagement,
            "tendencias": trends,
            "conteudo": content
        }
        
        print("✅ Análise concluída com sucesso!")
        return results
    
    def export_json(self, results, filename="relatorio.json"):
        """
        Exporta resultados em JSON.
        
        Args:
            results (dict): Dados da análise
            filename (str): Nome do arquivo
        """
        self.report_generator.export_json(results, filename)
        print(f"✅ Relatório JSON exportado: {filename}")
    
    def export_csv(self, results, filename="relatorio.csv"):
        """
        Exporta resultados em CSV.
        
        Args:
            results (dict): Dados da análise
            filename (str): Nome do arquivo
        """
        self.report_generator.export_csv(results, filename)
        print(f"✅ Relatório CSV exportado: {filename}")
    
    def generate_html_dashboard(self, results, filename="dashboard.html"):
        """
        Gera um dashboard HTML interativo.
        
        Args:
            results (dict): Dados da análise
            filename (str): Nome do arquivo
        """
        self.report_generator.generate_html_dashboard(results, filename)
        print(f"✅ Dashboard HTML gerado: {filename}")
