from datetime import datetime

class VideoAnalysis:
    """
    Classe para análise de vídeos do canal.
    """
    
    def __init__(self, youtube_service):
        self.youtube = youtube_service
    
    def get_videos_data(self, channel_id, max_results=100):
        """
        Obtém dados dos vídeos do canal.
        
        Args:
            channel_id (str): ID do canal
            max_results (int): Número máximo de vídeos
        
        Returns:
            list: Lista de vídeos com dados
        """
        try:
            videos = []
            
            # Get uploads playlist
            request = self.youtube.channels().list(
                part="contentDetails",
                id=channel_id
            )
            response = request.execute()
            upload_playlist = response["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
            
            # Get videos from playlist
            next_page_token = None
            while len(videos) < max_results:
                request = self.youtube.playlistItems().list(
                    part="snippet",
                    playlistId=upload_playlist,
                    maxResults=min(50, max_results - len(videos)),
                    pageToken=next_page_token
                )
                response = request.execute()
                
                for item in response["items"]:
                    video_id = item["snippet"]["resourceId"]["videoId"]
                    video_data = self._get_video_details(video_id)
                    videos.append(video_data)
                
                next_page_token = response.get("nextPageToken")
                if not next_page_token:
                    break
            
            return videos
        
        except Exception as e:
            print(f"Erro ao coletar dados dos vídeos: {e}")
            return []
    
    def _get_video_details(self, video_id):
        """
        Obtém detalhes de um vídeo específico.
        
        Args:
            video_id (str): ID do vídeo
        
        Returns:
            dict: Detalhes do vídeo
        """
        try:
            request = self.youtube.videos().list(
                part="statistics,snippet,contentDetails",
                id=video_id
            )
            response = request.execute()
            
            if not response["items"]:
                return {}
            
            video = response["items"][0]
            
            # Extrair duração
            duration = video["contentDetails"]["duration"]
            duration_seconds = self._parse_duration(duration)
            
            return {
                "id": video_id,
                "titulo": video["snippet"]["title"],
                "descricao": video["snippet"]["description"],
                "publicado_em": video["snippet"]["publishedAt"],
                "visualizacoes": int(video["statistics"].get("viewCount", 0)),
                "curtidas": int(video["statistics"].get("likeCount", 0)),
                "comentarios": int(video["statistics"].get("commentCount", 0)),
                "duracao_segundos": duration_seconds,
                "url": f"https://www.youtube.com/watch?v={video_id}"
            }
        
        except Exception as e:
            print(f"Erro ao obter detalhes do vídeo {video_id}: {e}")
            return {}
    
    @staticmethod
    def _parse_duration(duration):
        """
        Converte duração ISO 8601 para segundos.
        
        Args:
            duration (str): Duração em formato ISO 8601 (ex: PT10M30S)
        
        Returns:
            int: Duração em segundos
        """
        import re
        pattern = r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?'
        match = re.match(pattern, duration)
        
        if not match:
            return 0
        
        hours, minutes, seconds = match.groups()
        total_seconds = 0
        total_seconds += int(hours or 0) * 3600
        total_seconds += int(minutes or 0) * 60
        total_seconds += int(seconds or 0)
        
        return total_seconds
