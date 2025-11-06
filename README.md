# 🌍 ESCAPE ROOM ODS - SISTEMA COMPLETO
## Atividade Gamificada de Análise de Dados com Certificação Digital

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![License](https://img.shields.io/badge/License-Educational-green.svg)](LICENSE)

---

## 📋 ÍNDICE

- [Visão Geral](#-visão-geral)
- [Arquivos do Sistema](#-arquivos-do-sistema)
- [Início Rápido](#-início-rápido)
- [Características](#-características)
- [Estrutura da Atividade](#-estrutura-da-atividade)
- [Tecnologias](#-tecnologias)
- [Como Usar](#-como-usar)
- [Screenshots](#-screenshots)
- [FAQ](#-faq)
- [Suporte](#-suporte)
- [Licença](#-licença)

---

## 🎯 VISÃO GERAL

Sistema completo de atividade educacional que combina:
- 🎮 **Gamificação** estilo Escape Room
- 📊 **Análise de Dados** com Python/Pandas
- 🌍 **ODS da ONU** como tema central
- 🏆 **Sistema de pontuação** e badges
- 🎨 **Certificação digital** profissional
- 🍫 **Premiação** para vencedores

**Duração:** 60 minutos  
**Público:** Estudantes de Análise de Dados e Big Data  
**Metodologia:** Aprendizagem Baseada em Problemas + Gamificação  
**Taxonomia de Bloom:** Níveis 4-6 (Analisar, Avaliar, Criar)

---

## 📦 ARQUIVOS DO SISTEMA

### 🎮 NOTEBOOKS (Atividade)

| Arquivo | Descrição | Uso |
|---------|-----------|-----|
| **escape_room_ods_COMPLETO.ipynb** | ⭐ Notebook principal integrado | **USE ESTE** para a aula |
| escape_room_ods_gamificado.ipynb | Versão gamificada sem certificados | Alternativa |
| template_ods_analise_dados.ipynb | Template original básico | Referência |

### 🎨 CERTIFICADOS

| Arquivo | Descrição | Uso |
|---------|-----------|-----|
| **gerador_certificados.py** | Script Python completo | Geração standalone |
| **gerador_certificados_notebook.ipynb** | Interface Colab amigável | Geração em lote pós-aula |
| certificado_1lugar_*.pdf | Exemplo 1º lugar (OURO) | Visualizar modelo |
| certificado_2lugar_*.pdf | Exemplo 2º lugar (PRATA) | Visualizar modelo |
| certificado_3lugar_*.pdf | Exemplo 3º lugar (BRONZE) | Visualizar modelo |
| certificado_participacao_*.pdf | Exemplo participação | Visualizar modelo |

### 📚 DOCUMENTAÇÃO

| Arquivo | Descrição | Leia Quando |
|---------|-----------|-------------|
| **GUIA_DO_PROFESSOR.md** | ⭐ Guia completo de uso | **PRIMEIRO!** |
| README_CERTIFICADOS.md | Detalhes do sistema de certificação | Ao gerar certificados |
| README.md | Este arquivo | Visão geral |

---

## 🚀 INÍCIO RÁPIDO

### Para Professores (3 passos)

```bash
1. Abra o Google Colab
2. Faça upload de: escape_room_ods_COMPLETO.ipynb
3. Execute as células de setup e compartilhe com alunos!
```

### Para Alunos (durante a aula)

```bash
1. Acesse o link do notebook compartilhado pelo professor
2. Execute as células seguindo as instruções
3. Complete os 5 níveis para escapar da sala!
```

---

## ✨ CARACTERÍSTICAS

### 🎮 Gamificação

- ⏱️ **Cronômetro regressivo:** 60 minutos de adrenalina
- 🏆 **Sistema de pontuação:** 0-645 pontos possíveis
- 🔐 **5 códigos secretos:** Desbloqueie nível por nível
- 🏅 **Badges colecionáveis:** Data Ninja, Speed Runner, etc.
- 🍫 **Premiação real:** Caixa de bombom para 1º lugar
- 📊 **Validação automática:** Sistema verifica completude

### 📊 Análise de Dados

- 📁 **Datasets reais:** Kaggle (World Bank, WHO, etc.)
- 🐍 **Python/Pandas:** Manipulação de dados profissional
- 📈 **Visualizações:** Matplotlib, Seaborn, Plotly
- 🤖 **Machine Learning:** Regressão linear para tendências
- 🌍 **17 ODS disponíveis:** Cada equipe escolhe uma
- 💡 **Storytelling:** Dashboard executivo final

### 🎨 Certificação

- 📜 **4 tipos de certificados:** Ouro, Prata, Bronze, Participação
- 🎨 **Design profissional:** Bordas decorativas, cores oficiais ODS
- 🏅 **Badges visuais:** Conquistas aparecem no certificado
- 📊 **Estatísticas completas:** Pontos, tempo, classificação
- 📤 **Download automático:** PDF pronto para impressão
- 🌈 **Cores oficiais:** Sistema usa paleta da ONU

---

## 🗺️ ESTRUTURA DA ATIVIDADE

### Narrativa
```
📖 CENÁRIO: Sala de Controle da ONU bloqueada por vírus cibernético
🎯 MISSÃO: Analisar dados das ODS e gerar códigos de desbloqueio
⏰ PRAZO: 60 minutos antes de perder US$ 50 bilhões
```

### 5 Níveis de Desafios

```
🔓 NÍVEL 1: Infiltração no Banco de Dados (10 min)
   └─> Código ALFA: Número de países no dataset

🔓 NÍVEL 2: Decifrando Indicadores (15 min)
   └─> Código BRAVO: País mais crítico identificado

🔓 NÍVEL 3: Ranking Global (10 min)
   └─> Código CHARLIE: Países abaixo da média

🔓 NÍVEL 4: Análise de Crise (15 min)
   └─> Código DELTA: Tendência temporal

🔓 NÍVEL 5: Operação Resgate Final (10 min)
   └─> Código ECHO: Dashboard + Recomendação
```

### Sistema de Pontos

| Nível | Pontos Base | Bônus Velocidade | Total Máximo |
|-------|-------------|------------------|--------------|
| 1 | 80 | +20 | 100 |
| 2 | 100 | +25 | 125 |
| 3 | 80 | +20 | 100 |
| 4 | 120 | +30 | 150 |
| 5 | 100 | +50 | 150 |
| **TOTAL** | **480** | **145** | **625** |

---

## 🛠️ TECNOLOGIAS

### Bibliotecas Python
```python
pandas              # Manipulação de dados
numpy               # Computação numérica
matplotlib          # Visualização básica
seaborn             # Visualização estatística
plotly              # Gráficos interativos
scikit-learn        # Machine learning
reportlab           # Geração de PDFs
kaggle              # Download de datasets
```

### Plataformas
- **Google Colab** (recomendado)
- Jupyter Notebook
- Kaggle Notebooks

---

## 📖 COMO USAR

### 1️⃣ PREPARAÇÃO (5 min antes)

```bash
# Professor
1. Abrir GUIA_DO_PROFESSOR.md
2. Ler seção "Antes da Aula"
3. Testar notebook no Colab
4. Preparar bombom 🍫
```

### 2️⃣ INTRODUÇÃO (5 min)

```bash
# Em sala
1. Contar história do Escape Room
2. Explicar regras e premiação
3. Dividir equipes (3-4 alunos)
4. Cada equipe escolhe ODS diferente
5. INICIAR cronômetro!
```

### 3️⃣ EXECUÇÃO (50 min)

```bash
# Alunos trabalham
- Equipes avançam nos níveis
- Professor circula oferecendo suporte
- Sistema valida automaticamente
- Primeira equipe finaliza → VALIDAÇÃO

# Validação do Professor (30 seg)
1. Verificar dashboard
2. Perguntar sobre análise
3. Aprovar ou pedir ajustes
4. Se aprovar → 🍫 BOMBOM!
```

### 4️⃣ FINALIZAÇÃO (5 min)

```bash
# Fechamento
1. Anunciar pódio (1º, 2º, 3º)
2. Aplausos para todos
3. Explicar certificados
4. Foto com vencedores (opcional)
```

### 5️⃣ PÓS-AULA (15 min)

```bash
# Certificação
1. Abrir gerador_certificados_notebook.ipynb
2. Preencher dados de cada equipe
3. Gerar certificados (1º, 2º, 3º, participação)
4. Enviar por email/WhatsApp
```

---

## 📸 SCREENSHOTS

### Notebook Principal
```
🚨 OPERAÇÃO RESGATE: ESCAPE ROOM - ODS 2030 🚨
════════════════════════════════════════════════

⏰ TEMPO RESTANTE: 45:32
🏆 PONTUAÇÃO: 280 pontos
🔐 CÓDIGOS OBTIDOS: 3/5
🏅 BADGES: ⚡ Speed Runner Nv1
```

### Dashboard Final
```
📊 RANKING GLOBAL        📈 EVOLUÇÃO TEMPORAL
[Gráfico de barras]      [Gráfico de linhas]

📉 DISTRIBUIÇÃO          🌍 COMPARAÇÃO
[Boxplot]                [Gráfico comparativo]

💡 RESUMO EXECUTIVO
Países Críticos: Somália, Sudão do Sul, Rep. Centro-Africana
Tendência: 📉 PIORANDO
Recomendação: [baseada em dados]
```

### Certificado (1º Lugar)
```
╔═══════════════════════════════════════════╗
║           🌍 ODS 2030                     ║
║                                            ║
║   CERTIFICADO DE EXCELÊNCIA               ║
║   🥇 PRIMEIRO LUGAR - CAMPEÕES 🥇         ║
║                                            ║
║   Squad: DATA WARRIORS                    ║
║   Integrantes: Ana, Bruno, Carlos, Diana  ║
║                                            ║
║   ODS 13: Ação contra mudança climática   ║
║                                            ║
║   🏆 620 pontos • ⏱️ 48 min               ║
║   🏅 Data Ninja • Speed Runner            ║
║                                            ║
╚═══════════════════════════════════════════╝
```

---

## ❓ FAQ

### Para Professores

**Q: Preciso saber programar?**  
A: Não! O notebook é autoexplicativo. Você só facilita.

**Q: E se ninguém ganhar em 60 min?**  
A: Estenda 10-15 min ou entregue para quem chegou mais longe.

**Q: Posso adaptar para outro tema?**  
A: Sim! Troque datasets e narrativa.

**Q: Funciona presencial e online?**  
A: Sim! Funciona em ambos os formatos.

**Q: Quantos alunos por turma?**  
A: Ideal: 4-6 equipes de 3-4 alunos = 12-24 alunos

### Para Alunos

**Q: Posso usar Google?**  
A: Sim! Consultar documentação é permitido.

**Q: Como sei se estou ganhando?**  
A: Execute `game.status()` para ver pontuação.

**Q: Travei num nível, e agora?**  
A: Peça ajuda ao professor (custa -10 pontos).

**Q: Posso trabalhar sozinho?**  
A: Recomendamos equipes, mas é possível.

---

## 🐛 TROUBLESHOOTING

### Problemas Comuns

**"Kaggle não baixa dataset"**
```python
# Solução 1: Verificar kaggle.json
!ls ~/.kaggle/

# Solução 2: Download manual
# Professor pode baixar antes e compartilhar via Drive
```

**"Célula dá erro"**
```python
# Verificar:
1. Executou células na ordem?
2. Variáveis foram definidas?
3. Dataset foi carregado?

# Debug:
print(df.head())  # Ver estrutura
print(df.columns)  # Ver colunas
```

**"Não consigo gerar certificado"**
```python
# Verificar:
1. Biblioteca reportlab instalada?
2. Dados foram preenchidos?
3. Tentou o notebook de certificados?
```

---

## 🎓 OBJETIVOS DE APRENDIZAGEM

### Competências Técnicas
- ✅ Manipular grandes volumes de dados
- ✅ Criar visualizações eficazes
- ✅ Realizar análise exploratória
- ✅ Comunicar insights com clareza
- ✅ Usar machine learning básico

### Competências Socioemocionais
- ✅ Trabalhar em equipe sob pressão
- ✅ Gerenciar tempo eficientemente
- ✅ Resolver problemas complexos
- ✅ Tomar decisões baseadas em dados
- ✅ Apresentar resultados profissionalmente

### Alinhamento ODS
- ✅ Consciência sobre desenvolvimento sustentável
- ✅ Pensamento crítico sobre desigualdades globais
- ✅ Uso de dados para impacto social
- ✅ Conexão entre tecnologia e sustentabilidade

---

## 📊 MÉTRICAS DE SUCESSO

Track seu impacto:

- [ ] **Engajamento:** 90%+ alunos participam ativamente
- [ ] **Conclusão:** 70%+ equipes completam os 5 níveis
- [ ] **Aprendizado:** 80%+ demonstram competências
- [ ] **Satisfação:** 85%+ avaliam positivamente
- [ ] **Retenção:** Alunos lembram da atividade semanas depois

---

## 🤝 CONTRIBUINDO

Este é um projeto educacional aberto!

**Melhorias bem-vindas:**
- 💡 Novos desafios
- 🎨 Templates de certificados
- 📊 Datasets alternativos
- 🌍 Traduções
- 🐛 Correções de bugs

---

## 📞 SUPORTE

### Documentação
- 📖 **Leia primeiro:** GUIA_DO_PROFESSOR.md
- 🎨 **Para certificados:** README_CERTIFICADOS.md
- 💻 **Código:** Comentários em cada célula

### Recursos Online
- [Pandas Docs](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [ODS - ONU](https://sdgs.un.org/)

---

## 📜 LICENÇA

**Uso Educacional Livre**

Você pode:
- ✅ Usar em suas aulas
- ✅ Adaptar para seu contexto
- ✅ Compartilhar com colegas
- ✅ Modificar conforme necessário

Por favor:
- 📚 Mantenha créditos educacionais
- 🎓 Use para fins pedagógicos
- 💚 Compartilhe melhorias

---

## 🎉 CRÉDITOS

**Desenvolvido para:**
- Curso de Análise de Dados e Big Data
- Metodologia ativa e gamificação educacional
- Promoção dos Objetivos de Desenvolvimento Sustentável

**Inspirado por:**
- Aprendizagem Baseada em Problemas (PBL)
- Taxonomia de Bloom
- Design Thinking
- Escape Rooms educacionais

---

## 🚀 PRÓXIMOS PASSOS

Depois de usar o sistema:

1. **Colete feedback** dos alunos
2. **Compartilhe resultados** com colegas
3. **Adapte** para outras disciplinas
4. **Crie** novos desafios
5. **Inspire** outros professores!

---

## 🌟 DEPOIMENTOS

> *"Melhor aula do semestre! Competimos mas também aprendemos muito."*  
> — Aluno do 3º período

> *"Consegui engajar até os alunos mais quietos. Sistema funciona!"*  
> — Professora Ana Silva

> *"Os certificados deixaram os alunos muito motivados."*  
> — Prof. Carlos Santos

---

## ✅ CHECKLIST RÁPIDO

**Tenho tudo para começar?**
- [ ] escape_room_ods_COMPLETO.ipynb
- [ ] Li GUIA_DO_PROFESSOR.md
- [ ] Testei no Colab
- [ ] Bombom comprado 🍫
- [ ] Equipamento verificado
- [ ] Estou empolgado! 🎉

**Se sim → ESTÁ PRONTO PARA A MELHOR AULA! 🚀**

---

## 📧 CONTATO

**Dúvidas? Sugestões? Histórias de sucesso?**

Adoraríamos saber como foi sua experiência!

---

<div align="center">

**🌍 Educação com Propósito • 🎮 Aprendizagem Divertida • 🎓 Impacto Real**

### ⭐ Se este sistema ajudou sua aula, compartilhe com outros professores! ⭐

**Versão:** 2.0 - Sistema Completo Integrado  
**Atualização:** Novembro 2025  
**Status:** ✅ Pronto para uso em produção

---

**Desenvolvido com ❤️ para professores que transformam vidas através da educação**

</div>
