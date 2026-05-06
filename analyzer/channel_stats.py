class ChannelStats:
    """
    Classe para coletar estatísticas gerais do canal.
    """
    
    def __init__(self, youtube_service):
        self.youtube = youtube_service
    
    def get_channel_stats(self, channel_id):
        """
        Obtém estatísticas do canal.
        
        Args:
            channel_id (str): ID do canal
        
        Returns:
            dict: Estatísticas do canal
        """
        try:
            request = self.youtube.channels().list(
                part="statistics,snippet,contentDetails",
                id=channel_id
            )
            response = request.execute()
            
            if not response["items"]:
                raise ValueError(f"Canal {channel_id} não encontrado")
            
            channel = response["items"][0]
            
            stats = {
                "id": channel_id,
                "nome": channel["snippet"]["title"],
                "descricao": channel["snippet"]["description"],
                "inscritos": int(channel["statistics"].get("subscriberCount", 0)),
                "total_visualizacoes": int(channel["statistics"].get("viewCount", 0)),
                "total_videos": int(channel["statistics"].get("videoCount", 0)),
                "url_imagem": channel["snippet"]["thumbnails"]["high"]["url"],
                "upload_playlist": channel["contentDetails"]["relatedPlaylists"]["uploads"]
            }
            
            return stats
        
        except Exception as e:
            print(f"Erro ao coletar estatísticas do canal: {e}")
            return {}
