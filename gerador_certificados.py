"""
GERADOR DE CERTIFICADOS DIGITAIS - ESCAPE ROOM ODS
Sistema automático de certificação para atividade gamificada
"""

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm, inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Table, TableStyle
from datetime import datetime
import os

# Cores oficiais das ODS da ONU
CORES_ODS = {
    1: HexColor('#E5243B'),   # Erradicação da pobreza
    2: HexColor('#DDA63A'),   # Fome zero
    3: HexColor('#4C9F38'),   # Saúde e bem-estar
    4: HexColor('#C5192D'),   # Educação de qualidade
    5: HexColor('#FF3A21'),   # Igualdade de gênero
    6: HexColor('#26BDE2'),   # Água potável
    7: HexColor('#FCC30B'),   # Energia limpa
    8: HexColor('#A21942'),   # Trabalho decente
    9: HexColor('#FD6925'),   # Indústria e inovação
    10: HexColor('#DD1367'),  # Redução das desigualdades
    11: HexColor('#FD9D24'),  # Cidades sustentáveis
    12: HexColor('#BF8B2E'),  # Consumo responsável
    13: HexColor('#3F7E44'),  # Ação contra mudança climática
    14: HexColor('#0A97D9'),  # Vida na água
    15: HexColor('#56C02B'),  # Vida terrestre
    16: HexColor('#00689D'),  # Paz e justiça
    17: HexColor('#19486A'),  # Parcerias
}

class GeradorCertificados:
    def __init__(self):
        self.largura, self.altura = landscape(A4)
        
    def criar_bordas_decorativas(self, c):
        """Cria bordas elegantes no certificado"""
        # Borda externa dourada
        c.setStrokeColor(HexColor('#D4AF37'))
        c.setLineWidth(3)
        c.rect(0.5*cm, 0.5*cm, self.largura-1*cm, self.altura-1*cm)
        
        # Borda interna
        c.setStrokeColor(HexColor('#1F4788'))
        c.setLineWidth(1)
        c.rect(0.8*cm, 0.8*cm, self.largura-1.6*cm, self.altura-1.6*cm)
        
        # Detalhes decorativos nos cantos
        c.setFillColor(HexColor('#D4AF37'))
        tamanho_detalhe = 0.3*cm
        
        # Cantos (pequenos quadrados dourados)
        cantos = [
            (0.6*cm, 0.6*cm),
            (self.largura-0.6*cm-tamanho_detalhe, 0.6*cm),
            (0.6*cm, self.altura-0.6*cm-tamanho_detalhe),
            (self.largura-0.6*cm-tamanho_detalhe, self.altura-0.6*cm-tamanho_detalhe)
        ]
        
        for x, y in cantos:
            c.rect(x, y, tamanho_detalhe, tamanho_detalhe, fill=1)
    
    def adicionar_logo_onu(self, c):
        """Adiciona emblema estilizado da ONU/ODS"""
        # Círculo azul ONU
        c.setFillColor(HexColor('#1F4788'))
        c.circle(self.largura/2, self.altura-2.5*cm, 1.2*cm, fill=1)
        
        # Círculo branco interno
        c.setFillColor(colors.white)
        c.circle(self.largura/2, self.altura-2.5*cm, 1*cm, fill=1)
        
        # Texto ODS
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(self.largura/2, self.altura-2.8*cm, "ODS")
        c.setFont("Helvetica", 8)
        c.drawCentredString(self.largura/2, self.altura-3.2*cm, "2030")
    
    def adicionar_badges(self, c, badges, posicao_y):
        """Adiciona badges conquistados"""
        if not badges:
            return
            
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(HexColor('#1F4788'))
        c.drawCentredString(self.largura/2, posicao_y, "CONQUISTAS DESBLOQUEADAS:")
        
        # Espaçamento entre badges
        num_badges = len(badges)
        espacamento = 3.5*cm
        inicio_x = (self.largura - (num_badges * espacamento)) / 2
        
        for i, badge in enumerate(badges):
            x = inicio_x + (i * espacamento)
            y = posicao_y - 1*cm
            
            # Círculo do badge
            c.setFillColor(HexColor('#FFD700'))
            c.circle(x, y, 0.6*cm, fill=1)
            
            # Borda do badge
            c.setStrokeColor(HexColor('#D4AF37'))
            c.setLineWidth(2)
            c.circle(x, y, 0.6*cm, fill=0)
            
            # Emoji/Ícone do badge
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 14)
            
            # Extrair emoji do badge
            emoji = badge.split()[0] if badge else "🏅"
            c.drawCentredString(x, y-0.15*cm, emoji)
            
            # Nome do badge abaixo
            c.setFillColor(HexColor('#333333'))
            c.setFont("Helvetica", 7)
            nome_badge = ' '.join(badge.split()[1:]) if len(badge.split()) > 1 else badge
            c.drawCentredString(x, y-1.2*cm, nome_badge[:15])
    
    def gerar_certificado_vencedor(self, dados):
        """
        Gera certificado para 1º lugar (OURO)
        
        dados = {
            'nome_squad': str,
            'integrantes': list,
            'ods_numero': int,
            'ods_nome': str,
            'pontuacao': int,
            'tempo_minutos': int,
            'badges': list,
            'data': str,
            'classificacao': str,
            'paises_criticos': list
        }
        """
        arquivo = f"certificado_1lugar_{dados['nome_squad'].replace(' ', '_')}.pdf"
        c = canvas.Canvas(arquivo, pagesize=landscape(A4))
        
        # Fundo com gradiente simulado (listras sutis)
        c.setFillColor(HexColor('#FFF9E6'))
        c.rect(0, 0, self.largura, self.altura, fill=1)
        
        # Bordas decorativas
        self.criar_bordas_decorativas(c)
        
        # Logo ONU/ODS
        self.adicionar_logo_onu(c)
        
        # TÍTULO PRINCIPAL
        c.setFillColor(HexColor('#D4AF37'))  # Dourado
        c.setFont("Helvetica-Bold", 36)
        c.drawCentredString(self.largura/2, self.altura-5*cm, "CERTIFICADO DE EXCELÊNCIA")
        
        # Subtítulo
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(self.largura/2, self.altura-5.8*cm, "🥇 PRIMEIRO LUGAR - CAMPEÕES 🥇")
        
        # Linha decorativa
        c.setStrokeColor(HexColor('#D4AF37'))
        c.setLineWidth(2)
        c.line(self.largura/2-8*cm, self.altura-6.2*cm, self.largura/2+8*cm, self.altura-6.2*cm)
        
        # TEXTO PRINCIPAL
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 12)
        c.drawCentredString(self.largura/2, self.altura-7*cm, "Certificamos que o Squad")
        
        # Nome do Squad (destaque)
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 20)
        c.drawCentredString(self.largura/2, self.altura-8*cm, dados['nome_squad'].upper())
        
        # Integrantes
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 10)
        c.drawCentredString(self.largura/2, self.altura-8.8*cm, "Integrantes: " + ", ".join(dados['integrantes']))
        
        # Texto de conquista
        c.setFont("Helvetica", 12)
        texto1 = f"conquistou o PRIMEIRO LUGAR na missão"
        c.drawCentredString(self.largura/2, self.altura-9.8*cm, texto1)
        
        # ODS analisada (com cor específica)
        cor_ods = CORES_ODS.get(dados['ods_numero'], HexColor('#1F4788'))
        c.setFillColor(cor_ods)
        c.setFont("Helvetica-Bold", 14)
        texto_ods = f"OPERAÇÃO RESGATE - ODS {dados['ods_numero']}: {dados['ods_nome']}"
        c.drawCentredString(self.largura/2, self.altura-10.6*cm, texto_ods)
        
        # Texto descritivo
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 11)
        c.drawCentredString(self.largura/2, self.altura-11.6*cm, 
                          "demonstrando excelência em análise de dados, pensamento estratégico")
        c.drawCentredString(self.largura/2, self.altura-12.1*cm,
                          "e compromisso com o desenvolvimento sustentável global.")
        
        # Box de desempenho
        y_box = self.altura-14.5*cm
        
        # Fundo do box
        c.setFillColor(HexColor('#F0F0F0'))
        c.roundRect(self.largura/2-7*cm, y_box-0.5*cm, 14*cm, 2*cm, 0.3*cm, fill=1)
        
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(self.largura/2, y_box+0.8*cm, "DESEMPENHO EXCEPCIONAL")
        
        # Estatísticas em três colunas
        c.setFont("Helvetica", 9)
        col1_x = self.largura/2 - 4.5*cm
        col2_x = self.largura/2
        col3_x = self.largura/2 + 4.5*cm
        
        c.drawCentredString(col1_x, y_box+0.2*cm, f"⏱️ Tempo: {dados['tempo_minutos']} min")
        c.drawCentredString(col2_x, y_box+0.2*cm, f"🏆 Pontos: {dados['pontuacao']}")
        c.drawCentredString(col3_x, y_box+0.2*cm, f"🎯 {dados['classificacao']}")
        
        # Países críticos identificados
        c.drawCentredString(self.largura/2, y_box-0.3*cm, 
                          f"Países críticos identificados: {', '.join(dados['paises_criticos'][:3])}")
        
        # Badges
        self.adicionar_badges(c, dados['badges'], self.altura-16.5*cm)
        
        # Linha decorativa inferior
        c.setStrokeColor(HexColor('#D4AF37'))
        c.setLineWidth(2)
        c.line(self.largura/2-8*cm, 3*cm, self.largura/2+8*cm, 3*cm)
        
        # Data e assinatura
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 9)
        c.drawCentredString(self.largura/2, 2.3*cm, dados['data'])
        
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(self.largura/2, 1.8*cm, "Curso de Análise de Dados e Big Data")
        c.drawCentredString(self.largura/2, 1.4*cm, "Metodologia: Aprendizagem Baseada em Problemas + Gamificação")
        
        # Linha de assinatura
        c.setStrokeColor(HexColor('#666666'))
        c.setLineWidth(0.5)
        c.line(self.largura/2-4*cm, 1*cm, self.largura/2+4*cm, 1*cm)
        c.setFont("Helvetica", 8)
        c.drawCentredString(self.largura/2, 0.6*cm, "Professor(a) Responsável")
        
        c.save()
        return arquivo
    
    def gerar_certificado_podio(self, dados, posicao):
        """
        Gera certificados para 2º e 3º lugar
        posicao: 2 ou 3
        """
        cores_podio = {
            2: {'cor': HexColor('#C0C0C0'), 'nome': 'PRATA', 'emoji': '🥈'},
            3: {'cor': HexColor('#CD7F32'), 'nome': 'BRONZE', 'emoji': '🥉'}
        }
        
        info = cores_podio[posicao]
        arquivo = f"certificado_{posicao}lugar_{dados['nome_squad'].replace(' ', '_')}.pdf"
        c = canvas.Canvas(arquivo, pagesize=landscape(A4))
        
        # Fundo
        c.setFillColor(HexColor('#FFFEF9'))
        c.rect(0, 0, self.largura, self.altura, fill=1)
        
        # Bordas
        self.criar_bordas_decorativas(c)
        self.adicionar_logo_onu(c)
        
        # Título
        c.setFillColor(info['cor'])
        c.setFont("Helvetica-Bold", 32)
        c.drawCentredString(self.largura/2, self.altura-5*cm, "CERTIFICADO DE CONQUISTA")
        
        # Posição
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(self.largura/2, self.altura-5.8*cm, 
                          f"{info['emoji']} {posicao}º LUGAR - MEDALHA DE {info['nome']} {info['emoji']}")
        
        # Linha
        c.setStrokeColor(info['cor'])
        c.setLineWidth(2)
        c.line(self.largura/2-8*cm, self.altura-6.2*cm, self.largura/2+8*cm, self.altura-6.2*cm)
        
        # Texto principal
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 12)
        c.drawCentredString(self.largura/2, self.altura-7*cm, "Certificamos que o Squad")
        
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(self.largura/2, self.altura-7.8*cm, dados['nome_squad'].upper())
        
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 10)
        c.drawCentredString(self.largura/2, self.altura-8.5*cm, "Integrantes: " + ", ".join(dados['integrantes']))
        
        c.setFont("Helvetica", 11)
        c.drawCentredString(self.largura/2, self.altura-9.5*cm, 
                          f"conquistou o {posicao}º lugar na missão")
        
        cor_ods = CORES_ODS.get(dados['ods_numero'], HexColor('#1F4788'))
        c.setFillColor(cor_ods)
        c.setFont("Helvetica-Bold", 13)
        c.drawCentredString(self.largura/2, self.altura-10.3*cm, 
                          f"OPERAÇÃO RESGATE - ODS {dados['ods_numero']}: {dados['ods_nome']}")
        
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 11)
        c.drawCentredString(self.largura/2, self.altura-11.3*cm,
                          "demonstrando competência em análise de dados e")
        c.drawCentredString(self.largura/2, self.altura-11.8*cm,
                          "compromisso com os Objetivos de Desenvolvimento Sustentável.")
        
        # Box desempenho
        y_box = self.altura-13.5*cm
        c.setFillColor(HexColor('#F0F0F0'))
        c.roundRect(self.largura/2-6*cm, y_box-0.5*cm, 12*cm, 1.8*cm, 0.3*cm, fill=1)
        
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(self.largura/2, y_box+0.6*cm, "DESEMPENHO DESTACADO")
        
        c.setFont("Helvetica", 9)
        c.drawCentredString(self.largura/2, y_box, 
                          f"⏱️ {dados['tempo_minutos']} min  •  🏆 {dados['pontuacao']} pontos  •  🎯 {dados['classificacao']}")
        
        # Badges
        self.adicionar_badges(c, dados['badges'], self.altura-15.5*cm)
        
        # Rodapé
        c.setStrokeColor(info['cor'])
        c.setLineWidth(2)
        c.line(self.largura/2-8*cm, 3*cm, self.largura/2+8*cm, 3*cm)
        
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 9)
        c.drawCentredString(self.largura/2, 2.3*cm, dados['data'])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(self.largura/2, 1.8*cm, "Curso de Análise de Dados e Big Data")
        
        c.setStrokeColor(HexColor('#666666'))
        c.setLineWidth(0.5)
        c.line(self.largura/2-4*cm, 1*cm, self.largura/2+4*cm, 1*cm)
        c.setFont("Helvetica", 8)
        c.drawCentredString(self.largura/2, 0.6*cm, "Professor(a) Responsável")
        
        c.save()
        return arquivo
    
    def gerar_certificado_participacao(self, dados):
        """Gera certificado de participação para todas as equipes que concluíram"""
        arquivo = f"certificado_participacao_{dados['nome_squad'].replace(' ', '_')}.pdf"
        c = canvas.Canvas(arquivo, pagesize=landscape(A4))
        
        # Fundo
        c.setFillColor(HexColor('#FFFFFF'))
        c.rect(0, 0, self.largura, self.altura, fill=1)
        
        # Bordas simples
        c.setStrokeColor(HexColor('#1F4788'))
        c.setLineWidth(2)
        c.rect(1*cm, 1*cm, self.largura-2*cm, self.altura-2*cm)
        
        # Logo
        self.adicionar_logo_onu(c)
        
        # Título
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 28)
        c.drawCentredString(self.largura/2, self.altura-5*cm, "CERTIFICADO DE PARTICIPAÇÃO")
        
        # Linha
        c.setStrokeColor(HexColor('#1F4788'))
        c.setLineWidth(1)
        c.line(self.largura/2-7*cm, self.altura-5.5*cm, self.largura/2+7*cm, self.altura-5.5*cm)
        
        # Texto
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 11)
        c.drawCentredString(self.largura/2, self.altura-6.5*cm, "Certificamos que o Squad")
        
        c.setFillColor(HexColor('#1F4788'))
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(self.largura/2, self.altura-7.3*cm, dados['nome_squad'].upper())
        
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 9)
        c.drawCentredString(self.largura/2, self.altura-8*cm, "Integrantes: " + ", ".join(dados['integrantes']))
        
        c.setFont("Helvetica", 11)
        c.drawCentredString(self.largura/2, self.altura-9*cm,
                          "participou com dedicação da atividade")
        
        cor_ods = CORES_ODS.get(dados['ods_numero'], HexColor('#1F4788'))
        c.setFillColor(cor_ods)
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(self.largura/2, self.altura-9.8*cm,
                          f"ESCAPE ROOM - ODS {dados['ods_numero']}: {dados['ods_nome']}")
        
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 10)
        c.drawCentredString(self.largura/2, self.altura-10.8*cm,
                          "desenvolvendo competências em análise de dados, trabalho em equipe")
        c.drawCentredString(self.largura/2, self.altura-11.3*cm,
                          "e compromisso com o desenvolvimento sustentável.")
        
        # Box desempenho
        y_box = self.altura-13*cm
        c.setFillColor(HexColor('#F5F5F5'))
        c.roundRect(self.largura/2-5*cm, y_box-0.4*cm, 10*cm, 1.5*cm, 0.2*cm, fill=1)
        
        c.setFillColor(HexColor('#666666'))
        c.setFont("Helvetica", 9)
        c.drawCentredString(self.largura/2, y_box+0.3*cm,
                          f"⏱️ {dados['tempo_minutos']} min  •  🏆 {dados['pontuacao']} pontos")
        c.drawCentredString(self.largura/2, y_box-0.2*cm,
                          f"Classificação: {dados['classificacao']}")
        
        # Badges (se houver)
        if dados.get('badges'):
            self.adicionar_badges(c, dados['badges'], self.altura-15*cm)
        
        # Rodapé
        c.setFillColor(HexColor('#333333'))
        c.setFont("Helvetica", 9)
        c.drawCentredString(self.largura/2, 2.5*cm, dados['data'])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(self.largura/2, 2*cm, "Curso de Análise de Dados e Big Data")
        
        c.setStrokeColor(HexColor('#666666'))
        c.setLineWidth(0.5)
        c.line(self.largura/2-4*cm, 1.3*cm, self.largura/2+4*cm, 1.3*cm)
        c.setFont("Helvetica", 8)
        c.drawCentredString(self.largura/2, 0.9*cm, "Professor(a) Responsável")
        
        c.save()
        return arquivo


def gerar_certificados_automatico():
    """
    Função para ser chamada no notebook - gera certificados automaticamente
    """
    print("🎨 SISTEMA DE CERTIFICAÇÃO DIGITAL")
    print("="*60)
    
    # Coletar dados da equipe
    print("\n📋 DADOS DO SQUAD:\n")
    
    nome_squad = input("Nome do Squad: ")
    num_integrantes = int(input("Quantos integrantes? "))
    
    integrantes = []
    for i in range(num_integrantes):
        nome = input(f"  Integrante {i+1}: ")
        integrantes.append(nome)
    
    ods_numero = int(input("\nNúmero da ODS analisada (1-17): "))
    ods_nome = input("Nome da ODS: ")
    
    pontuacao = int(input("\nPontuação final: "))
    tempo_minutos = int(input("Tempo total (minutos): "))
    
    print("\nBadges conquistados (deixe vazio para terminar):")
    badges = []
    while True:
        badge = input("  Badge: ")
        if not badge:
            break
        badges.append(badge)
    
    print("\nPaíses críticos identificados (digite 3):")
    paises_criticos = []
    for i in range(3):
        pais = input(f"  País {i+1}: ")
        paises_criticos.append(pais)
    
    posicao = input("\nPosição (1, 2, 3 ou 'participacao'): ")
    
    # Determinar classificação
    if pontuacao >= 600:
        classificacao = "Elite - Analista Excepcional"
    elif pontuacao >= 500:
        classificacao = "Expert - Analista Avançado"
    elif pontuacao >= 400:
        classificacao = "Proficient - Analista Competente"
    else:
        classificacao = "Competent - Analista em Desenvolvimento"
    
    # Montar dados
    dados = {
        'nome_squad': nome_squad,
        'integrantes': integrantes,
        'ods_numero': ods_numero,
        'ods_nome': ods_nome,
        'pontuacao': pontuacao,
        'tempo_minutos': tempo_minutos,
        'badges': badges,
        'data': datetime.now().strftime("%d de %B de %Y"),
        'classificacao': classificacao,
        'paises_criticos': paises_criticos
    }
    
    # Gerar certificado
    gerador = GeradorCertificados()
    
    print("\n🎨 Gerando certificado...")
    
    if posicao == '1':
        arquivo = gerador.gerar_certificado_vencedor(dados)
        print(f"✅ Certificado de 1º LUGAR gerado: {arquivo}")
    elif posicao == '2':
        arquivo = gerador.gerar_certificado_podio(dados, 2)
        print(f"✅ Certificado de 2º LUGAR gerado: {arquivo}")
    elif posicao == '3':
        arquivo = gerador.gerar_certificado_podio(dados, 3)
        print(f"✅ Certificado de 3º LUGAR gerado: {arquivo}")
    else:
        arquivo = gerador.gerar_certificado_participacao(dados)
        print(f"✅ Certificado de PARTICIPAÇÃO gerado: {arquivo}")
    
    print("\n🎉 Certificado pronto para impressão ou envio digital!")
    return arquivo


if __name__ == "__main__":
    # Exemplo de uso direto
    exemplo_dados = {
        'nome_squad': 'Data Warriors',
        'integrantes': ['Ana Silva', 'Bruno Costa', 'Carlos Mendes', 'Diana Souza'],
        'ods_numero': 13,
        'ods_nome': 'Ação contra a mudança global do clima',
        'pontuacao': 620,
        'tempo_minutos': 48,
        'badges': ['🥇 Data Ninja', '⚡ Speed Runner', '🎯 Perfect Score', '🦸 World Saver'],
        'data': datetime.now().strftime("%d de novembro de %Y"),
        'classificacao': 'Elite - Analista Excepcional',
        'paises_criticos': ['Somália', 'Sudão do Sul', 'República Centro-Africana']
    }
    
    gerador = GeradorCertificados()
    
    print("🎨 Gerando certificados de exemplo...")
    print("\n1️⃣ Certificado de 1º lugar...")
    cert1 = gerador.gerar_certificado_vencedor(exemplo_dados)
    print(f"✅ Criado: {cert1}")
    
    exemplo_dados['nome_squad'] = 'Analytics Crew'
    exemplo_dados['pontuacao'] = 550
    exemplo_dados['tempo_minutos'] = 52
    print("\n2️⃣ Certificado de 2º lugar...")
    cert2 = gerador.gerar_certificado_podio(exemplo_dados, 2)
    print(f"✅ Criado: {cert2}")
    
    exemplo_dados['nome_squad'] = 'Data Explorers'
    exemplo_dados['pontuacao'] = 480
    exemplo_dados['tempo_minutos'] = 56
    print("\n3️⃣ Certificado de 3º lugar...")
    cert3 = gerador.gerar_certificado_podio(exemplo_dados, 3)
    print(f"✅ Criado: {cert3}")
    
    exemplo_dados['nome_squad'] = 'Code Breakers'
    exemplo_dados['pontuacao'] = 420
    exemplo_dados['tempo_minutos'] = 58
    print("\n4️⃣ Certificado de participação...")
    cert4 = gerador.gerar_certificado_participacao(exemplo_dados)
    print(f"✅ Criado: {cert4}")
    
    print("\n" + "="*60)
    print("🎉 Todos os certificados de exemplo foram gerados!")
    print("="*60)
