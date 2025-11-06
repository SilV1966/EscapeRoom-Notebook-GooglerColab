# 📋 CHEAT SHEET - ESCAPE ROOM ODS
## Guia Rápido para Consulta Durante a Aula

---

## ⏰ CRONOGRAMA (60 MIN)

```
┌─────────────────────────────────────────────────────────┐
│ 00-05 min │ 🎬 Introdução + Divisão de Equipes         │
│ 05-55 min │ 🎮 Execução + Suporte                      │
│ 55-60 min │ 🏆 Fechamento + Anúncio do Pódio           │
└─────────────────────────────────────────────────────────┘
```

---

## 🍫 CRITÉRIOS PARA GANHAR O BOMBOM

### ✅ Validação Automática (notebook faz)
- [ ] 5 códigos obtidos
- [ ] Pontuação ≥ 400
- [ ] Tempo ≤ 60 min
- [ ] Dashboard salvo

### ✅ Validação Manual (você faz - 30 seg)
- [ ] Dashboard tem gráficos corretos?
- [ ] 3 países críticos fazem sentido?
- [ ] Aluno explica a análise?
- [ ] Recomendação é coerente?

**➡️ Se aprovar:** 🍫 ENTREGA BOMBOM + 📢 ANUNCIA

**➡️ Se reprovar:** "Corrijam [X]. Próxima equipe a validar ganha!"

---

## 💬 FRASES-CHAVE PARA A AULA

### 🎬 Introdução
> *"Vocês têm 60 minutos para salvar US$ 50 bilhões das ODS!"*

> *"Primeira equipe que escapar com qualidade ganha bombom! 🍫"*

> *"Trabalhem em equipe, usem Google, mas não copiem código!"*

### 🎮 Durante
> *"Qual coluna tem essa informação?"* (em vez de dar resposta)

> *"O que vocês já descobriram?"* (provocar reflexão)

> *"Me mostrem o código anterior antes de avançar"* (verificar progresso)

### 🏆 Validação
> *"Qual o país mais crítico e por quê?"* (pergunta-chave)

> *"Expliquem essa visualização"* (testar compreensão)

> *"Por que essa recomendação?"* (avaliar análise)

### 🎉 Fechamento
> *"Aplausos para [Squad]! Escaparam em [X] minutos!"*

> *"Todos recebem certificados digitais por email!"*

---

## 🆘 RESPOSTAS RÁPIDAS

**"Professor, não consigo baixar o dataset!"**
→ *"Fez upload do kaggle.json? Nome do dataset está certo?"*

**"Meu código não funciona!"**
→ *"Executou as células na ordem? Variáveis definidas?"*

**"Não sei qual indicador escolher!"**
→ *"Olhe df['IndicatorName'].unique() e busque por palavras-chave"*

**"Dashboard não salva!"**
→ *"Execute a célula plt.savefig() novamente"*

**"Estamos travados!"**
→ *"Custa -10 pontos, mas posso dar uma dica..."*

---

## 📊 5 NÍVEIS - RESUMO

```
Nível 1 [10min] → Código ALFA: Nº países
Nível 2 [15min] → Código BRAVO: País crítico  
Nível 3 [10min] → Código CHARLIE: Países < média
Nível 4 [15min] → Código DELTA: Tendência (-1/0/1)
Nível 5 [10min] → Código ECHO: Dashboard completo
```

---

## 🏅 BADGES

- 🥇 **Data Ninja** → Completar tudo
- ⚡ **Speed Runner** → < 50 min
- 🎯 **Perfect Score** → 500+ pontos
- 🦸 **World Saver** → Boa recomendação

---

## 📈 PONTUAÇÃO

| Nível | Pontos | Bônus | Total |
|-------|--------|-------|-------|
| 1 | 80 | +20 | 100 |
| 2 | 100 | +25 | 125 |
| 3 | 80 | +20 | 100 |
| 4 | 120 | +30 | 150 |
| 5 | 100 | +50 | 150 |

**TOTAL POSSÍVEL:** 625 pontos

---

## 🎨 CERTIFICADOS (pós-aula)

### Dados Necessários
- [ ] Nome do Squad
- [ ] Integrantes (nomes completos)
- [ ] ODS (nº e nome)
- [ ] Pontuação
- [ ] Tempo (min)
- [ ] Badges
- [ ] Top 3 países críticos
- [ ] Posição (1º/2º/3º/participação)

### Como Gerar
1. Abrir `gerador_certificados_notebook.ipynb`
2. Preencher células por posição
3. Executar e baixar PDFs
4. Enviar por email/WhatsApp

---

## 🎯 PALAVRAS-CHAVE POR ODS

| ODS | Keywords |
|-----|----------|
| 1 | poverty, income, gini |
| 3 | mortality, health, life expectancy |
| 4 | education, literacy, school |
| 7 | energy, electricity, renewable |
| 13 | CO2, emissions, climate |

---

## 📱 COMANDOS ÚTEIS

```python
# Ver dados
df.head()
df.info()
df.columns

# Status do jogo
game.status()

# Validar premiação
game.validacao_premiacao()

# Ver indicadores
df['IndicatorName'].unique()
```

---

## ✅ CHECKLIST VISUAL

### Antes da Aula
- [ ] Notebook aberto e testado
- [ ] Bombom 🍫 na mesa
- [ ] Equipamento verificado
- [ ] Timer preparado

### Durante - Primeira Equipe Termina
- [ ] Vai até a equipe
- [ ] Olha dashboard (5 seg)
- [ ] Pergunta sobre país crítico (10 seg)
- [ ] Verifica códigos (5 seg)
- [ ] Aprova/Reprova (10 seg)
- [ ] Se aprova → 🍫 + 📢

### Durante - Circulando
- [ ] Não dê respostas diretas
- [ ] Faça perguntas guia
- [ ] Incentive colaboração
- [ ] Observe quem trava onde

### Fechamento
- [ ] Anuncia 1º, 2º, 3º
- [ ] Aplausos
- [ ] Foto (opcional)
- [ ] Explica certificados

### Pós-Aula
- [ ] Gera certificados
- [ ] Envia para alunos
- [ ] Coleta feedback
- [ ] Anota melhorias

---

## 🚨 EMERGÊNCIAS

**Sistema travou tudo?**
→ Kernel > Restart, re-executar células

**Internet caiu?**
→ Use dados baixados previamente

**Tempo acabou, ninguém terminou?**
→ Estenda 10-15 min OU premie quem foi mais longe

**Conflito entre equipes?**
→ "Cada equipe compete consigo mesma!"

**Aluno desengajado?**
→ "Você pode ser o diferencial da equipe!"

---

## 💡 DICAS DE OURO

✅ Circule pela sala constantemente  
✅ Elogie progresso, não só resultado  
✅ Mantenha energia alta  
✅ Use o timer como tensão positiva  
✅ Celebre todas as conquistas  
✅ Tire fotos para memória  
✅ Divulgue nas redes sociais (com permissão)  

---

## 📞 SOS

**Problema técnico grave?**
1. Mantenha calma
2. Explique situação
3. Adapte atividade
4. Resolva depois

**Lembre-se:**
- Aprendizado > Tecnologia
- Processo > Produto
- Esforço > Resultado

---

## 🎉 CELEBRAÇÃO

Quando equipe termina:
1. 🎊 "Parabéns!"
2. 👏 Peça aplausos da turma
3. ⏱️ Anuncia tempo
4. 🏆 Registra pontuação
5. 📸 Oferece foto

---

## 📊 SINAIS DE SUCESSO

✅ Alunos conversando animados  
✅ Perguntas técnicas aumentam  
✅ Energia na sala é alta  
✅ Ninguém olha celular (só para trabalho)  
✅ Querem continuar após o tempo  

---

## 🔄 ADAPTAÇÕES RÁPIDAS

**Turma avançada?**
→ Remove dicas, exige mais profundidade

**Turma iniciante?**
→ Dê código template, reduza complexidade

**Mais tempo?**
→ Adicione apresentação oral

**Menos tempo?**
→ Faça só 3 níveis (1, 2, 5)

---

## 📝 ANOTE DURANTE A AULA

**Equipes que terminam:**
| Squad | Tempo | Pontos | Posição |
|-------|-------|--------|---------|
| | | | |
| | | | |
| | | | |

**Melhorias para próxima vez:**
-
-
-

**Momentos memoráveis:**
-
-
-

---

<div align="center">

## 🌟 VOCÊ VAI ARRASAR! 🌟

**Lembre-se:**  
Sua energia contagia os alunos.  
Se você se divertir, eles também!

**BOA AULA! 🚀**

</div>

---

**📌 Mantenha este arquivo aberto numa aba durante a aula!**
