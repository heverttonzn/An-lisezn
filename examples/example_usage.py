#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo de uso do YouTube Analyzer.

Como usar:
1. Configure sua API Key do YouTube em um arquivo .env
2. Execute este script com o ID de um canal do YouTube

Exemplo:
    python example_usage.py
"""

import sys
import os

# Adiciona o diretório pai ao caminho
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analyzer import YouTubeAnalyzer

def main():
    """
    Função principal.
    """
    try:
        # Inicializa o analisador
        print("🚀 Inicializando YouTube Analyzer...\n")
        analyzer = YouTubeAnalyzer()
        
        # ID do canal a ser analisado
        # Substitua pelo ID do canal que deseja analisar
        # Para obter o ID de um canal:
        # 1. Abra o canal no YouTube
        # 2. O ID está na URL: youtube.com/@seu_canal ou youtube.com/c/seu_canal/featured
        # 3. Ou procure em "Sobre o canal" > "Compartilhar"
        
        channel_id = input("Digite o ID do canal do YouTube para analisar: ").strip()
        
        if not channel_id:
            print("❌ ID do canal não fornecido!")
            print("\nComo obter o ID do seu canal:")
            print("1. Acesse https://www.youtube.com/@seu_canal")
            print("2. O ID está na URL ou em Sobre > Compartilhar")
            return
        
        # Realiza a análise
        print(f"\n📊 Analisando canal: {channel_id}...\n")
        results = analyzer.analyze_channel(channel_id)
        
        # Exibe resumo dos resultados
        print("\n" + "="*60)
        print("📈 RESUMO DA ANÁLISE")
        print("="*60)
        
        canal = results.get("canal", {})
        print(f"\n📺 Canal: {canal.get('nome', 'N/A')}")
        print(f"   👥 Inscritos: {canal.get('inscritos', 0):,}")
        print(f"   👁️  Total de Visualizações: {canal.get('total_visualizacoes', 0):,}")
        print(f"   📹 Total de Vídeos: {canal.get('total_videos', 0)}")
        
        engajamento = results.get("engajamento", {})
        print(f"\n💬 Engajamento:")
        print(f"   ❤️  Taxa de Curtida: {engajamento.get('taxa_curtida_percentual', 0):.2f}%")
        print(f"   💭 Taxa de Comentário: {engajamento.get('taxa_comentario_percentual', 0):.2f}%")
        print(f"   📊 Taxa Geral: {engajamento.get('taxa_engajamento_geral', 0):.2f}%")
        
        conteudo = results.get("conteudo", {})
        print(f"\n🎯 Conteúdo:")
        print(f"   ⏱️  Duração Média: {conteudo.get('duracao_media_minutos', 0):.1f} minutos")
        
        palavras_chave = conteudo.get("palavras_chave_mais_frequentes", [])
        if palavras_chave:
            print(f"\n   Palavras-chave mais frequentes:")
            for i, palavra in enumerate(palavras_chave[:5], 1):
                print(f"      {i}. {palavra['palavra']} ({palavra['frequencia']}x)")
        
        tendencias = results.get("tendencias", {})
        upload_pattern = tendencias.get("padrao_upload", {})
        if upload_pattern:
            print(f"\n📅 Padrão de Upload:")
            print(f"   🌅 Melhor dia: {upload_pattern.get('melhor_dia', 'N/A')}")
            print(f"   🕐 Melhor hora: {upload_pattern.get('melhor_hora', 'N/A')}:00")
        
        # Oferece opções de exportação
        print("\n" + "="*60)
        print("📄 EXPORTAR RELATÓRIOS")
        print("="*60)
        
        opcoes = input("""
Deseja exportar relatórios? (Digite as opções desejadas separadas por vírgula)
1 - JSON
2 - CSV
3 - Dashboard HTML
4 - Todas as opções

Opção (ou 'não'): """).strip()
        
        if opcoes.lower() in ['não', 'n']:
            print("\n✅ Análise concluída!")
            return
        
        if '1' in opcoes or '4' in opcoes:
            analyzer.export_json(results, f"{channel_id}_relatorio.json")
        
        if '2' in opcoes or '4' in opcoes:
            analyzer.export_csv(results, f"{channel_id}_relatorio.csv")
        
        if '3' in opcoes or '4' in opcoes:
            analyzer.generate_html_dashboard(results, f"{channel_id}_dashboard.html")
        
        print("\n✅ Análise concluída com sucesso!")
    
    except ValueError as e:
        print(f"\n❌ Erro: {e}")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
