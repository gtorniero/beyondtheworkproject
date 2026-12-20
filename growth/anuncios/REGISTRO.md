# Registro de anúncios (operação do ChatGPT)

O que quem opera as campanhas informou. O Claude só registra; não altera campanhas.

## 15/11/2026
- **Retrozap (Meta):** publicado, com orçamento autorizado pelo Gui de R$ 542,37 até 31/12.
  - Exclusão: "Retrozap · Compradores 180d (excluir)" (120252048496070642).
  - Sugestões de público: RZ visitantes 30d (120252067065870642), RZ viu o resultado 30d (120252067067100642), RZ viu a oferta 14d (120252067068490642).
  - RZ-03 e RZ-06 foram desligados por autorização do Gui, com base no alerta de preço. O alerta foi corrigido depois: os dois não mostram preço e podem voltar.
- **RACKET (Meta):** ainda em rascunho, com RK-02-v2, RK-04-v1, RK-06-v1 e RK-08-v2 em montagem. A publicação será confirmada à parte.
- **Pedido ao Conteúdo:** estáticos 1:1 e 1,91:1 de RZ-01-v5, RZ-02-v3, SF-03-v1, QD-01-v6, QD-03-v4 e QD-04-v5, para aprovação na Mesa. Depois entram na biblioteca e na fila.
- **RACKET (Meta), confirmado pelo operador:**
  - Campanha e conjunto publicados com orçamento total de R$ 535,31, até 31/12 às 23:59 (horário de Brasília).
  - O RK-05 segue ligado, com 4 proporções, UTM paid_social e CTA "Saiba mais".
  - Publicados DESLIGADOS, aguardando o Gui para ativar sem aumentar o orçamento: RK-02-v2 (120252067103930642), RK-04-v1 (120252067103940642), RK-06-v1 (120252067103950642) e RK-08-v2 (120252067103960642).
- **RZ-03 e RZ-06:** o operador confirmou visualmente que estão sem preço.
- **Biblioteca:** 35 imagens estão na biblioteca com outro nome, porque a Meta reaproveitou uma imagem idêntica já subida ou acrescentou "_105". Exemplos: o 1:1 do RZ-09 é "RZ09-1x1.png" e o do RZ-08 é "RZ08-1x1.png". A fila agora mostra o nome real e o hash.

## 16/12/2026 · Growth (Claude) criou, pela API, a cópia diária da campanha de compra (tudo PAUSADO)
- Pedido do Gui (16/12): duplicar a campanha que performa ("RACKET DNA | Compra | Escolher raquete", orçamento total R$ 1.285 até 31/12) com orçamento diário, para depois pausar a antiga.
- Criado PAUSADO: campanha `120252564659410642` "RACKET DNA | Compra | Diário (cópia 16/12)" (OUTCOME_SALES, orçamento no conjunto), com 2 conjuntos: `120252564659550642` Brasil aberto · Reels+Stories · R$ 25/dia e `120252564659760642` Brasil · interesses de tênis · R$ 15/dia (mesma segmentação, pixel e exclusão de compradores 180d dos conjuntos originais).
- Anúncios NÃO criados: a API recusou (subcode 1885183, "app em modo de desenvolvimento"). Falta o Gui colocar o app da Meta em modo público (developers.facebook.com → app → modo Live). Lista prevista: RK-20-A v1/v2 (oferta), RK-20-C v1/v2, RK-20-B no conjunto Reels; RK-02-v2, RK-02-v3 (dor), RK-19, RK-05-v1 no aberto. UTM `racket_diario_1612`.
- Painel: SPORT DNA · Meta Ads (artifact https://claude.ai/artifact/Fzo2GEcbsBUJNSu13uYPXC), retrato de 16/11 a 15/12.

## 17/12/2026 · RACKET v3 (RK-33 a RK-44) aprovados na Mesa

- O Gui aprovou os 12 anúncios v3 (vídeos de 22,5 s com música, 6 estáticos). Arquivos em `ads/aprovados/sportdna/` no branch `social`; prompt pronto para o agente de anúncios em `ads/PROMPT-GPT-SUBIR-ADS-1712.md` (o Gui pediu "manda pro ChatGPT meter marcha").
- Growth acrescentou as 12 linhas em `fila.csv` com status PAUSADO, conjunto sugerido "v3 · prévia nova · 17/12" na campanha de compra. Orçamento e ativação: só com ok do Gui. v1 e v2 nunca foram aprovadas: não usar.
- Pela API daqui continua travado (app BTW Painel de Negócios em modo de desenvolvimento); quando destravar, o Growth sobe os mesmos 12 PAUSADOS se o ChatGPT ainda não tiver subido (conferir pelo nome `ADC-RK-NN-v3` antes, para não duplicar).

## 17/12/2026 · "Compra do relatório" (RK-45/46/47, P e S) aprovados

- O Gui aprovou os 6 anúncios do briefing de 16/12: ADC-RK-45-P/S-v1 (estático "A quadra decide"), ADC-RK-46-P/S-v1 (vídeo 15 s) e ADC-RK-47-P/S-v1 (vídeo 12 s). P = com preço, S = sem preço. Arquivos em `ads/aprovados/sportdna/`; prompt para o ChatGPT em `ads/PROMPT-GPT-SUBIR-ADS-RELATORIO-1712.md` (um par por vez contra o RK-20-A, CPA alvo R$ 15,62, verba e status para o Gui preencher).
- Growth acrescentou as 6 linhas em `fila.csv` como PAUSADO. Ativação e verba só com ok do Gui.


## 18/12/2026 · Fila: ADs dos briefs B1–B4
- Gui aprovou na Mesa (17/12, noite) os 5 ADs dos briefs da revisão de 17/12: ADC-RK-20-D-v1, ADC-RK-20-E-v1 (variações de gancho do RK-20-A, vídeo 15 s), ADC-RK-20-F-v1 (estático 1:1, Feed vs Reels), ADC-RK-02-v3 (substitui o v2, números de hoje) e ADC-SF-13-v3 (com oferta, só quando o SURF tiver verba). Entraram na `fila.csv` como PAUSADO. ADC-RK-02-v2 e ADC-SF-13-v2 viraram NÃO USAR (substituídos). Prompt do Estúdio: `ads/PROMPT-GPT-SUBIR-ADS-GROWTH-1712.md` (branch social).


## 20/12/2026 · Ads em inglês (EUA) em espera
- Análise: RACKET DNA em inglês no ar desde 18/11 a US$ 9,99; 0 vendas nos EUA. Projeção de custo por venda US$ 40 a 70, contra receita de US$ 9,40; retorno de 0,15 a 0,25 por dólar. Teste sugerido: preço US$ 19,99, 3 ou 4 criativos adaptados, teto de US$ 150 em janeiro.
- Gui, 20/12: não fazer por enquanto. Não criar campanha nem criativo em inglês até ele pedir.
