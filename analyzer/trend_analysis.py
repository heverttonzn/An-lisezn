from datetime import datetime
from collections import defaultdict

class TrendAnalysis:
    """
    Classe para análise de tendências.
    """
    
    def __init__(self, youtube_service):
        self.youtube = youtube_service
    
    def analyze_trends(self, videos):
        """
        Analisa tendências nos vídeos.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            dict: Análise de tendências
        """
        if not videos:
            return {}
        
        # Análise temporal
        timeline = self._analyze_timeline(videos)
        
        # Padrão de upload
        upload_pattern = self._analyze_upload_pattern(videos)
        
        # Vídeos com maior crescimento
        top_growing = self._get_top_growing_videos(videos, 5)
        
        return {
            "timeline": timeline,
            "padrao_upload": upload_pattern,
            "videos_crescimento": top_growing,
            "total_videos_analisados": len(videos)
        }
    
    def _analyze_timeline(self, videos):
        """
        Analisa evolução temporal dos vídeos.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            dict: Timeline
        """
        timeline = defaultdict(lambda: {"videos": 0, "visualizacoes": 0})
        
        for video in videos:
            if "publicado_em" in video:
                data = video["publicado_em"][:7]  # Ano-Mês
                timeline[data]["videos"] += 1
                timeline[data]["visualizacoes"] += video.get("visualizacoes", 0)
        
        return dict(sorted(timeline.items(), reverse=True))
    
    def _analyze_upload_pattern(self, videos):
        """
        Analisa padrão de upload (dia da semana e hora).
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            dict: Padrão de upload
        """
        dias_semana = defaultdict(int)
        horas_dia = defaultdict(int)
        
        for video in videos:
            if "publicado_em" in video:
                try:
                    data = datetime.fromisoformat(video["publicado_em"].replace('Z', '+00:00'))
                    dias_semana[data.strftime("%A")] += 1
                    horas_dia[data.hour] += 1
                except:
                    pass
        
        return {
            "dias_semana": dict(dias_semana),
            "horas_dia": dict(horas_dia),
            "melhor_dia": max(dias_semana, key=dias_semana.get) if dias_semana else None,
            "melhor_hora": max(horas_dia, key=horas_dia.get) if horas_dia else None
        }
    
    def _get_top_growing_videos(self, videos, limit=5):
        """
        Retorna vídeos com maior crescimento.
        
        Args:
            videos (list): Lista de vídeos
            limit (int): Número de vídeos a retornar
        
        Returns:
            list: Vídeos com maior crescimento
        """
        videos_ordenados = sorted(
            videos,
            key=lambda x: x.get("visualizacoes", 0),
            reverse=True
        )[:limit]
        
        return [
            {
                "titulo": v.get("titulo"),
                "url": v.get("url"),
                "visualizacoes": v.get("visualizacoes"),
                "publicado_em": v.get("publicado_em")
            }
            for v in videos_ordenados
        ]
