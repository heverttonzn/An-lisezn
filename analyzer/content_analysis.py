from collections import Counter
import re

class ContentAnalysis:
    """
    Classe para análise de conteúdo.
    """
    
    def __init__(self, youtube_service):
        self.youtube = youtube_service
    
    def analyze_content(self, videos):
        """
        Analisa padrões de conteúdo.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            dict: Análise de conteúdo
        """
        if not videos:
            return {}
        
        # Palavras-chave mais frequentes
        keywords = self._extract_keywords(videos)
        
        # Palavras em títulos
        title_words = self._analyze_titles(videos)
        
        # Comprimento médio dos vídeos
        avg_duration = self._calculate_avg_duration(videos)
        
        # Distribuição de conteúdo
        content_distribution = self._analyze_content_distribution(videos)
        
        return {
            "palavras_chave_mais_frequentes": keywords[:15],
            "palavras_titulos_frequentes": title_words[:15],
            "duracao_media_minutos": round(avg_duration / 60, 2),
            "distribuicao_conteudo": content_distribution
        }
    
    def _extract_keywords(self, videos):
        """
        Extrai palavras-chave dos títulos e descrições.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            list: Palavras-chave ordenadas por frequência
        """
        palavras = Counter()
        stop_words = {'o', 'a', 'de', 'e', 'é', 'em', 'para', 'com', 'por', 'um', 'uma', 'na', 'no', 'os', 'as', 'dos', 'das', 'ao', 'à', 'não', 'que', 'como', 'mais', 'se', 'ele', 'ela', 'eles', 'elas', 'nós', 'vós', 'meu', 'teu', 'seu', 'nosso', 'vosso'}
        
        for video in videos:
            texto = f"{video.get('titulo', '')} {video.get('descricao', '')}".lower()
            # Remove caracteres especiais
            texto = re.sub(r'[^a-záéíóúàâãôõ\s]', ' ', texto)
            palavras_video = [p for p in texto.split() if len(p) > 3 and p not in stop_words]
            palavras.update(palavras_video)
        
        return [{'palavra': p, 'frequencia': c} for p, c in palavras.most_common()]
    
    def _analyze_titles(self, videos):
        """
        Analisa palavras mais frequentes nos títulos.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            list: Palavras ordenadas por frequência
        """
        palavras = Counter()
        stop_words = {'o', 'a', 'de', 'e', 'é', 'em', 'para', 'com', 'por', 'um', 'uma', 'na', 'no', 'os', 'as', 'dos', 'das', 'ao', 'à'}
        
        for video in videos:
            titulo = video.get('titulo', '').lower()
            titulo = re.sub(r'[^a-záéíóúàâãôõ\s]', ' ', titulo)
            palavras_titulo = [p for p in titulo.split() if len(p) > 2 and p not in stop_words]
            palavras.update(palavras_titulo)
        
        return [{'palavra': p, 'frequencia': c} for p, c in palavras.most_common()]
    
    def _calculate_avg_duration(self, videos):
        """
        Calcula duração média dos vídeos.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            float: Duração média em segundos
        """
        if not videos:
            return 0
        
        total_duracao = sum(v.get('duracao_segundos', 0) for v in videos)
        return total_duracao / len(videos)
    
    def _analyze_content_distribution(self, videos):
        """
        Analisa distribuição de conteúdo.
        
        Args:
            videos (list): Lista de vídeos
        
        Returns:
            dict: Distribuição de conteúdo
        """
        duracao_categorias = {}
        
        for video in videos:
            duracao = video.get('duracao_segundos', 0)
            
            if duracao < 300:  # Menos de 5 minutos
                categoria = "Muito curto (< 5 min)"
            elif duracao < 600:  # 5-10 minutos
                categoria = "Curto (5-10 min)"
            elif duracao < 1800:  # 10-30 minutos
                categoria = "Médio (10-30 min)"
            elif duracao < 3600:  # 30-60 minutos
                categoria = "Longo (30-60 min)"
            else:
                categoria = "Muito longo (> 60 min)"
            
            duracao_categorias[categoria] = duracao_categorias.get(categoria, 0) + 1
        
        return duracao_categorias
