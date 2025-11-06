# 🎨 SISTEMA DE CERTIFICADOS DIGITAIS - ESCAPE ROOM ODS

## 📋 Visão Geral

Sistema completo de certificação digital para premiar as equipes participantes da atividade **Escape Room - Operação Resgate ODS**. Gera certificados profissionais em PDF prontos para impressão ou envio digital.

---

## 🏆 Tipos de Certificados

### 1️⃣ Certificado de 1º Lugar (Ouro) 🥇
**Para:** Equipe vencedora que recebe a caixa de bombom

**Características:**
- ✨ Bordas douradas elegantes
- 🏆 Título: "CERTIFICADO DE EXCELÊNCIA"
- 🌟 Design premium com destaque
- 📊 Estatísticas completas de desempenho
- 🏅 Todos os badges conquistados
- 📍 Países críticos identificados

**Critérios para ganhar:**
- Primeira equipe a completar os 5 níveis
- Pontuação mínima: 400 pontos
- Passar pela validação do professor
- Dashboard com análise coerente

---

### 2️⃣ Certificado de 2º Lugar (Prata) 🥈
**Para:** Segunda equipe a concluir com qualidade

**Características:**
- 🥈 Bordas e elementos em prata
- 🏆 Título: "CERTIFICADO DE CONQUISTA - MEDALHA DE PRATA"
- 📊 Estatísticas de desempenho
- 🏅 Badges conquistados

---

### 3️⃣ Certificado de 3º Lugar (Bronze) 🥉
**Para:** Terceira equipe a concluir com qualidade

**Características:**
- 🥉 Bordas e elementos em bronze
- 🏆 Título: "CERTIFICADO DE CONQUISTA - MEDALHA DE BRONZE"
- 📊 Estatísticas de desempenho
- 🏅 Badges conquistados

---

### 4️⃣ Certificado de Participação 📜
**Para:** Todas as equipes que concluíram a atividade

**Características:**
- 📜 Design clean e profissional
- ✅ Reconhece participação e esforço
- 📊 Estatísticas básicas
- 🏅 Badges (se houver)

---

## 🎨 Design e Elementos Visuais

### Paleta de Cores
- **Cores oficiais das ODS da ONU** (varia conforme a ODS analisada)
- **Dourado:** #D4AF37 (detalhes premium)
- **Azul ONU:** #1F4788 (institucional)
- **Prata:** #C0C0C0 (2º lugar)
- **Bronze:** #CD7F32 (3º lugar)

### Elementos Incluídos
1. 🎯 Logo ONU/ODS estilizado
2. 🖼️ Bordas decorativas elegantes
3. 📊 Box de desempenho com estatísticas
4. 🏅 Badges visuais em formato circular
5. 📝 Espaço para assinatura do professor
6. 🌍 Identificação dos países críticos analisados
7. 📅 Data de emissão
8. 🎓 Identificação do curso e metodologia

---

## 💾 Arquivos do Sistema

### 📄 `gerador_certificados.py`
Script Python principal que contém:
- Classe `GeradorCertificados`
- Funções para cada tipo de certificado
- Sistema de cores das ODS
- Layouts profissionais
- Função interativa para uso direto

**Como usar:**
```python
python gerador_certificados.py
# Segue as instruções na tela
```

### 📓 `gerador_certificados_notebook.ipynb`
Notebook Jupyter/Colab para uso fácil pelo professor:
- Interface amigável
- Células separadas por tipo de certificado
- Exemplos pré-preenchidos
- Download automático
- Opção de geração em lote

### 📊 Certificados de Exemplo
- `certificado_1lugar_Data_Warriors.pdf` - Exemplo de 1º lugar
- `certificado_2lugar_Analytics_Crew.pdf` - Exemplo de 2º lugar
- `certificado_3lugar_Data_Explorers.pdf` - Exemplo de 3º lugar
- `certificado_participacao_Code_Breakers.pdf` - Exemplo de participação

---

## 🚀 Como Usar

### OPÇÃO 1: Notebook (Recomendado para professores)

1. **Abra o Google Colab:**
   - Faça upload do `gerador_certificados_notebook.ipynb`

2. **Execute as células de configuração:**
   ```python
   !pip install reportlab -q
   ```

3. **Faça upload do gerador:**
   - Upload do arquivo `gerador_certificados.py`

4. **Escolha o tipo de certificado:**
   - Execute a célula correspondente (1º, 2º, 3º ou participação)

5. **Preencha os dados:**
   - Edite o dicionário `dados` com as informações da equipe

6. **Execute e baixe:**
   - O certificado será gerado e baixado automaticamente

### OPÇÃO 2: Script Python

```python
from gerador_certificados import GeradorCertificados

# Preparar dados
dados = {
    'nome_squad': 'Data Warriors',
    'integrantes': ['Ana Silva', 'Bruno Costa', 'Carlos Mendes'],
    'ods_numero': 13,
    'ods_nome': 'Ação contra a mudança global do clima',
    'pontuacao': 620,
    'tempo_minutos': 48,
    'badges': ['🥇 Data Ninja', '⚡ Speed Runner'],
    'paises_criticos': ['Somália', 'Sudão do Sul', 'República Centro-Africana'],
    'data': '04 de novembro de 2025',
    'classificacao': 'Elite - Analista Excepcional'
}

# Gerar certificado
gerador = GeradorCertificados()
arquivo = gerador.gerar_certificado_vencedor(dados)
print(f"Certificado gerado: {arquivo}")
```

---

## 📊 Sistema de Classificação

| Pontuação | Classificação | Descrição |
|-----------|---------------|-----------|
| 600+ | 🌟 Elite - Analista Excepcional | Desempenho extraordinário |
| 500-599 | 🥇 Expert - Analista Avançado | Excelente domínio |
| 400-499 | 🥈 Proficient - Analista Competente | Bom desempenho |
| < 400 | 🥉 Competent - Analista em Desenvolvimento | Participação válida |

---

## 🏅 Badges Disponíveis

- 🥇 **Data Ninja** - Complete todos os 5 níveis
- ⚡ **Speed Runner** - Termine em menos de 50 minutos
- 🎯 **Perfect Score** - Obtenha 500+ pontos
- 🌟 **Master Analyst** - Complete desafios extras
- 🦸 **World Saver** - Apresente recomendações viáveis

---

## ⚙️ Requisitos Técnicos

### Bibliotecas Python
```bash
pip install reportlab
```

### Versão Python
- Python 3.7 ou superior

### Formato de Saída
- PDF em formato A4 paisagem (29.7 x 21 cm)
- Resolução: 300 DPI (pronto para impressão)
- Tamanho médio: 4 KB por certificado

---

## 🎯 Fluxo de Certificação Recomendado

### Durante a Aula (Real-time)

1. **Equipe completa a missão** 
   - Sistema exibe "MISSÃO COMPLETA"
   - Equipe levanta a mão

2. **Validação rápida (30 segundos)**
   - Professor verifica dashboard
   - Pergunta sobre país crítico
   - Confirma análise coerente

3. **Premiação imediata**
   - 🍫 Entrega bombom (1º lugar)
   - 📢 Anuncia para turma
   - ✍️ Anota dados para certificado

### Após a Aula (Batch)

4. **Geração em lote**
   - Abre notebook de certificados
   - Preenche dados de todas as equipes
   - Gera certificados de podio e participação

5. **Distribuição**
   - Envia por email
   - Compartilha em grupo de WhatsApp
   - Imprime para entrega física

---

## 📝 Checklist de Dados Necessários

Para cada certificado, você precisará:

- [ ] Nome do Squad
- [ ] Lista de integrantes (nomes completos)
- [ ] ODS analisada (número e nome)
- [ ] Pontuação final
- [ ] Tempo total (minutos)
- [ ] Badges conquistados
- [ ] Top 3 países críticos identificados
- [ ] Posição (1º, 2º, 3º ou participação)

---

## 🎨 Personalização

### Cores das ODS

O sistema usa automaticamente as cores oficiais:

```python
CORES_ODS = {
    1: '#E5243B',   # Vermelho - Erradicação da pobreza
    2: '#DDA63A',   # Amarelo escuro - Fome zero
    3: '#4C9F38',   # Verde - Saúde e bem-estar
    7: '#FCC30B',   # Amarelo - Energia limpa
    13: '#3F7E44',  # Verde escuro - Clima
    # ... todas as 17 ODS
}
```

### Modificar Design

Edite o arquivo `gerador_certificados.py`:

- **Bordas:** Método `criar_bordas_decorativas()`
- **Logo:** Método `adicionar_logo_onu()`
- **Badges:** Método `adicionar_badges()`
- **Fontes:** Use `c.setFont()` com fontes Helvetica
- **Cores:** Use `HexColor('#CODIGO')`

---

## 💡 Dicas e Boas Práticas

### ✅ Recomendações

1. **Valide dados antes de gerar**
   - Verifique ortografia dos nomes
   - Confirme pontuações corretas
   - Revise badges conquistados

2. **Mantenha consistência**
   - Use mesma ODS para toda a turma
   - Data uniforme para todos
   - Formato padronizado de nomes

3. **Organize arquivos**
   - Crie pasta por turma/data
   - Nomeie arquivos claramente
   - Mantenha backup

4. **Impressão de qualidade**
   - Papel A4 de boa gramatura (180g+)
   - Impressora colorida
   - Modo de alta qualidade

### ⚠️ Evite

1. **Não** gere certificados com dados incompletos
2. **Não** misture dados de diferentes atividades
3. **Não** altere classificação sem base na pontuação
4. **Não** esqueça de validar antes de imprimir

---

## 🐛 Troubleshooting

### Problema: "KeyError: 'Helvetica-Italic'"
**Solução:** Use 'Helvetica-Oblique' ao invés de 'Helvetica-Italic'

### Problema: Certificado não baixa no Colab
**Solução:** 
```python
from google.colab import files
files.download('nome_arquivo.pdf')
```

### Problema: Emojis não aparecem
**Solução:** Emojis podem não renderizar em todos os PDFs. Use símbolos alternativos.

### Problema: Layout desconfigura
**Solução:** Verifique se está usando tamanho A4 paisagem:
```python
pagesize=landscape(A4)
```

---

## 📞 Suporte

Para dúvidas sobre o sistema:

1. Verifique os certificados de exemplo
2. Consulte este README
3. Revise o código com comentários
4. Teste com dados de exemplo primeiro

---

## 🎓 Créditos

**Desenvolvido para:** Curso de Análise de Dados e Big Data

**Metodologia:** Aprendizagem Baseada em Problemas + Gamificação

**Atividade:** Escape Room - Operação Resgate ODS

**Alinhamento:** Taxonomia de Bloom (níveis 4-6: Analisar, Avaliar, Criar)

---

## 📄 Licença

Este sistema foi desenvolvido para uso educacional no contexto da atividade Escape Room ODS.

---

## 🚀 Próximos Passos

Após gerar os certificados:

1. ✅ Valide visualmente cada PDF
2. 📧 Envie para os alunos (digital)
3. 🖨️ Imprima para entrega física (opcional)
4. 📸 Tire foto para redes sociais (com permissão)
5. 💾 Archive os arquivos para registro acadêmico

---

**Última atualização:** Novembro 2025

**Versão:** 1.0

**Status:** ✅ Pronto para uso
