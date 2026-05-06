class EngagementAnalysis:
    """
    Classe para análise de engajamento.
    """
    
    def __init__(self, youtube_service):
        self.youtube = youtube_service
    
    def calculate_engagement(self, videos):
        """
        Calcula métricas de engajamento.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            dict: Métricas de engajamento
        """
        if not videos:
            return {}
        
        total_visualizacoes = sum(v.get("visualizacoes", 0) for v in videos)
        total_curtidas = sum(v.get("curtidas", 0) for v in videos)
        total_comentarios = sum(v.get("comentarios", 0) for v in videos)
        
        # Calcular taxas
        taxa_curtida = (total_curtidas / total_visualizacoes * 100) if total_visualizacoes > 0 else 0
        taxa_comentario = (total_comentarios / total_visualizacoes * 100) if total_visualizacoes > 0 else 0
        taxa_engajamento = taxa_curtida + taxa_comentario
        
        # Vídeos com melhor engajamento
        videos_melhor_engajamento = self._get_best_engagement_videos(videos, 5)
        
        return {
            "total_visualizacoes": total_visualizacoes,
            "total_curtidas": total_curtidas,
            "total_comentarios": total_comentarios,
            "taxa_curtida_percentual": round(taxa_curtida, 2),
            "taxa_comentario_percentual": round(taxa_comentario, 2),
            "taxa_engajamento_geral": round(taxa_engajamento, 2),
            "videos_melhor_engajamento": videos_melhor_engajamento
        }
    
    def _get_best_engagement_videos(self, videos, limit=5):
        """
        Retorna vídeos com melhor engajamento.
        
        Args:
            videos (list): Lista de vídeos
            limit (int): Número de vídeos a retornar
        
        Returns:
            list: Vídeos com melhor engajamento
        """
        videos_com_engajamento = []
        
        for video in videos:
            if video.get("visualizacoes", 0) > 0:
                taxa = (
                    (video.get("curtidas", 0) + video.get("comentarios", 0)) / 
                    video.get("visualizacoes", 1) * 100
                )
                videos_com_engajamento.append({
                    "titulo": video.get("titulo"),
                    "url": video.get("url"),
                    "taxa_engajamento": round(taxa, 2),
                    "visualizacoes": video.get("visualizacoes"),
                    "curtidas": video.get("curtidas"),
                    "comentarios": video.get("comentarios")
                })
        
        return sorted(videos_com_engajamento, key=lambda x: x["taxa_engajamento"], reverse=True)[:limit]
