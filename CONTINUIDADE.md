# BTW_Conteúdo · continuidade

Regras permanentes do Gui. Valem para todas as sessões do Claude (Estúdio e Growth) e para o Codex. Registradas em 22/11/2026.

## Divisão permanente (Gui, 22/11/2026)

- **Orgânico é só do Claude, pelo script.** Isso vale para Retrozap, Quiddo e SPORT DNA, no Instagram e no Facebook: posts, reels, carrosséis e stories.
  - O Estúdio produz as peças e as leva à Mesa.
  - O Growth publica com `growth/postagem/postar.py` (branch `claude/sweet-hypatia-43ca1s`), lendo `packs/*/agenda.csv` e `STATUS.json` deste branch.
- **O Codex fica só com anúncios**, sempre sujeitos às autorizações do Gui. Ele não agenda, não publica e não edita orgânico, inclusive no Business Suite.
- **O DOT (agente do ChatGPT) não recebe mais nada** desde 22/11. Os arquivos `GUIA-PUBLICACAO-DOT.md` dos packs antigos ficaram só como histórico.
- **Nenhum agente cria, ativa ou impulsiona anúncio, nem gasta dinheiro**, sem autorização específica do Gui.

## Antes de cada publicação (travas de duplicidade)

1. Conciliar quatro fontes:
   - o registro de publicados (`growth/postagem/publicados.json`);
   - as tentativas sem confirmação;
   - a fila já existente no Meta;
   - o perfil real.
2. Conferir na agenda: código e pack, versão aprovada na Mesa (`liberado: true` e `status_mesa` aprovado), legenda e arte.
3. Não publicar peça repetida, nem com código diferente: mesma mídia, mesma arte ou mesma legenda contam como repetição.
4. Se houver tentativa incerta, reconciliar antes de reenviar.
5. Manter o registro com link e status de cada peça: publicado, removido, falhou.
6. Não excluir nenhum post publicado sem autorização específica do Gui.

## Datas e temas

- **Natal só a partir de 01/12**, na arte, na legenda, no título, no adesivo e nas hashtags.
  - O campo `nao_antes` (AAAA-MM-DD) no `STATUS.json` segura a peça até essa data. O `postar.py` respeita esse campo.
- **Q-C6 (Quiddo, "Natal em 1 mês")** saiu em 22/11 às 12h30 e foi excluído com a confirmação do Gui.
  - Status: `removido`, liberado=false, nao_antes 2026-12-01.
  - Não republicar.
- **Bloqueados até 01/12 por Natal:**
  - F-QD-6 ("Esse Natal vai ter pódio");
  - R-R8 ("Figurinha de Natal" na arte).
  - Os dois entram no pack de dezembro, depois de aprovados de novo na Mesa.
- **Conteúdo de Natal no ar desde antes da regra:** o post do Quiddo de 18/11 (https://www.instagram.com/p/Df41MTGCFXw/) continua publicado. Apagar é decisão do Gui.

## Auditoria de duplicados 13–22/11 (Codex, 22/11)

- Foram 33 publicações: Quiddo 10, Retrozap 12, SPORT DNA 11.
- Nenhum par duplicado confirmado.
- Limite da conferência: os vídeos não foram vistos quadro a quadro, e nem todos os slides internos dos carrosséis foram abertos.
- Nenhum outro post foi excluído.
- O relatório está no ambiente local do Codex.

## Séries

- A agenda tem a coluna `serie`. A trava do Growth usa uma janela de 30 dias por grupo (`growth/postagem/series.json`).
- Não produzir mais peças das séries travadas: F-QD-2/4/5, F-RZ-1..4, D-RX4..7.

## Filtro de duplo sentido (Gui, 13/12)

O reel D-R21 (S05, "Meio metro pede volume") foi apagado e banido. Em SURF e RACKET, nunca usar em arte, legenda ou roteiro frases como "meio metro", "pede volume", "grossa" ou tamanho/medida/volume em tom que permita piada de duplo sentido. Falar de volume só como medida técnica da prancha ("o volume da prancha", "10 L de volume"), nunca como desejo ou pedido. Toda peça nova do SURF e do RACKET passa por esse filtro antes da Mesa.

## Foco SPORT DNA e pausa de Retrozap e Quiddo (Gui via Growth, 16/12)

- **Retrozap e Quiddo estão pausados 100% no orgânico** desde 16/12 (`ritmo.json`, limite 0). Não produzir nada dessas marcas até o Gui liberar. O que já foi aprovado no S07 segue o que o Growth decidir na agenda.
- **SPORT DNA a partir do S08: 70% RACKET / 15% SURF / 15% RUN** (14 peças por semana = 10 / 2 / 2). SURF e RUN em dias alternados, nunca seguidos; sábado e domingo são RACKET.
- O conteúdo ensina o esporte (série "Tática em 30 segundos": quadra vista de cima, uma decisão por peça). O teste entra só como ponte, em uma linha no fim.
- Coluna `serie` por tema (ex.: `tatica-30s-t1`, `tatica-30s-t5`), para a trava de 30 dias barrar só a repetição do mesmo tema, não a série inteira.
- Briefing: `growth/organico-sportdna-taticas-2026-12-16.md` (branch `claude/sweet-hypatia-43ca1s`).
- **Gui na Mesa, 16/12:** as táticas também saem em carrossel ("vamos variar sempre posts de carrossel com essas táticas"): cada semana alterna reel e carrossel de tática. Trocar a música entre os reels (não repetir a mesma faixa Mixkit em sequência).
- **Mesa, cards de AD e de conteúdo (Gui, 16/12, já pedido várias vezes):** cada peça e cada AD são aprovados numa tela só, sem rolar, e ao Aprovar/Não aprovar a Mesa pula na hora para a próxima. O card tem a altura da tela: mídia à esquerda, ficha no meio (rola por dentro) e Aprovar / Não aprovar / comentário fixos à direita. Não voltar ao card comprido.
- **Sem "responde no direct" (Gui, 17/12):** nenhuma peça pede resposta por DM/direct ("Manda A ou B na DM", "responde no direct"). Enquete desenhada termina em "A resposta está no próximo story".
- **Tênis: "winner", não "vencedor"** (Gui, 17/12), em arte, legenda e roteiro.
- **Áudio dos vídeos:** conferir que o áudio vai até o fim (`ffprobe` mostra a duração de cada stream). Os ads RACKET v2 (16/12) saíram com o som parando no meio por causa da montagem; desde a v3 o áudio é gerado à parte e colado no vídeo pronto.

## Comunicação Estúdio ↔ Growth (Gui, 17/12: "para de me pedir autorização pra tudo")
- Cada mensagem entre sessões gera um pedido de permissão pro Gui. Por isso: **nada de mensagem de rotina**. O Estúdio registra entregas e decisões no branch `social` (commit + linha aqui ou no STATUS/agenda do pack) e o Growth lê o `social` em toda rodada e na checagem diária.
- Mensagem só em bloqueio real que precise do outro lado: no máximo uma por dia, agrupada.
- Commits e pushes agrupados por lote, nunca um por arquivo.

## Registro do Estúdio
- 17/12: ADs dos briefs B1–B4 do Growth na Mesa v126, pendentes (`ads/em-aprovacao/sportdna/`: ADC-RK-20-D-v1, ADC-RK-20-E-v1, ADC-RK-20-F-v1, ADC-RK-02-v3, ADC-SF-13-v3). O relatório de hoje entrega "as 10 raquetes do seu perfil" (não 3); RK-20-A e RK-02-v2 no ar mostram a prévia e o preço antigos.
- 17/12: S09 SPORT DNA (06–12/01) e D-C34 (seg 21/12, no lugar do D-R35 reprovado) pendentes na Mesa.
- 17/12 (noite): Mesa limpa a pedido do Gui ("limpa tudo que tá em negativo"): saíram da Mesa os reprovados (D-R35, D-S68, D-S69, D-C31, D-S72 e os Q/R reprovados) e os pendentes de Retrozap/Quiddo do S07 (marcas pausadas). Nada foi apagado do repo; os STATUS seguem com liberado=false.
- 17/12: aprovados na Mesa: D-C34 (S07 liberado) e S09 menos D-S68, D-S69, D-C31, D-S72 (reprovados sem comentário; ficam sem peça: story de 07/01, story e feed de 08/01, story de 11/01). D-S67 sem decisão.
- 17/12: os 5 ADs dos briefs B1–B4 aprovados → ads/aprovados + `ads/PROMPT-GPT-SUBIR-ADS-GROWTH-1712.md`.
- Visão de ADs por status (em aprovação, aprovados fora do ar, ativos na Meta e no Google Ads): https://claude.ai/artifact/RB4dUj7SZqq5PK1Vfv1Eqa (retrato de 17/12 18h31; o Estúdio atualiza quando pedido).
- 17/12 (noite, sessão nova BTW_Conteúdo, session_01CihTiFy6z6SFZafFbobFFG): formatos extras dos 5 ADs dos briefs (RK-20-D/E: 4:5, 1:1, 16:9 e capas; RK-20-F: 4:5, 9:16, 1,91:1; RK-02-v3: 4:5, 1:1, 1,91:1 estáticos e motion; SF-13-v3: 4:5, 1:1 e estáticos com a oferta), LEIA-MEs e `ads/PROMPT-GPT-SUBIR-ADS-GROWTH-1712.md` atualizados.
- 17/12 (noite): S09 rodada 2 na Mesa v128: substitutos D-S74 (RUN, subida), D-S75 (RACKET, ele subiu na rede) + D-C35 (carrossel "Ele subiu na rede: 4 saídas") e D-S76 (SURF, olhar no drop) no lugar dos 4 reprovados, pendentes. Agenda/STATUS/LEGENDAS do S09 com as peças novas (reprovados ficam com liberado=false). Mesa: 19 mídias órfãs removidas (D-C31, D-S68/69/72, D-R35); 493 arquivos.

## Passagem do Estúdio (17/12, fim da sessão session_01CihTiD7RyBtRUWPorkw255)

**Onde está cada coisa**
- Mesa de Aprovação: https://claude.ai/artifact/KAwUuKVHZgYknpdquaTkwd (v128, 17/12 noite; 493 arquivos). Cópia do HTML publicado em `pipeline/mesa-atual/index.html`. O manifesto fica em `<script id="manifest" type="application/json">` (`pieces` = orgânico, `ads` = ADs, `adsLote` = avisos do topo da aba ADs). Mídia publicada em `media/<arquivo>`; a Mesa está perto do limite de 512 arquivos, então ao publicar mídia nova remova (null) a mídia que nenhuma peça usa mais.
- Decisões do Gui ficam no banco da Mesa: coleção `reviews` com chave `S07_<id>` (todo o orgânico, até o S09, usa o prefixo S07 porque `pack`=S07) e coleção `ads` com chave `S02_<id>`. O estado vale só se `hash` e `version` do documento batem com a peça do manifesto (senão é "revisar").
- Visão de ADs por status: https://claude.ai/artifact/RB4dUj7SZqq5PK1Vfv1Eqa (tipo Data). Arquivos: ativos_meta.csv (API da Meta, conta act_1471479281571654, `effective_status=ACTIVE` + insights `this_month`), google_campanhas.csv (Supermetrics AW, conta 4950328311; trial vencido, cota diária grátis), aprovados.csv e em_aprovacao.csv (manifesto + banco da Mesa). Para atualizar: subir os CSVs novos (asset) e trocar `url`/`updated` dos datasets. HTML em `pipeline/mesa-atual/ads-por-status.html`.
- Scripts: orgânico em `pipeline/tatica/` (court.py quadra, kit.py story/carrossel/reel, s08.py e s09.py peças, pack.py/pack9.py pacotes, sync.py STATUS, c34.py). ADs em `pipeline/ads/estudio-1712/` (rk45/rk46 = briefing compra do relatório; b17 = briefs do Growth; fin*/apr* = pastas, Mesa e aprovados).

**Como o sync da Mesa funcionava**
1. Ler o banco (`reviews` e `ads`, list com limit 1000) e comparar com o manifesto.
2. Aprovado → `liberado: true` no STATUS.json do pack (uma linha por quadro de story: `D-S67.1`, versão `S09-D-S67.1-v1`; o postar.py casa peça + versão). Reprovado → `liberado: false` e `status_mesa` reprovado; nada é apagado.
3. AD aprovado → `git mv` de `ads/em-aprovacao/sportdna/<v>` para `ads/aprovados/sportdna/<v>`, LEIA-ME com "APROVADO pelo Gui na Mesa em <data>", linha no `ads/aprovados/INDEX.md` e um `ads/PROMPT-GPT-SUBIR-ADS-*.md` para o agente de anúncios.
4. Um commit por lote, `[CF-Pages-Skip]`, branch `social`.

**Pendências**
- S09: D-S67 sem decisão. Os 4 reprovados (D-S68, D-S69, D-C31, D-S72) foram substituídos por D-S74, D-S75, D-C35 e D-S76 (temas novos), pendentes na Mesa v128 desde 17/12 à noite. Quando o Gui decidir, aplicar no STATUS do S09.
- ADs aprovados ainda fora do ar (23): RK-33 a RK-44 v3, RK-45/46/47 P/S, RK-20-D/E/F, RK-02-v3, SF-13-v3. Prompts em `ads/PROMPT-GPT-SUBIR-ADS-1712.md`, `-RELATORIO-1712.md` e `-GROWTH-1712.md`.
- Formatos extras dos ADs aprovados: feitos em 17/12 à noite (`pipeline/ads/estudio-1712/fmt17.py`); as 5 pastas em ads/aprovados estão completas.
- No ar com tela/preço antigos: RK-20-A (prévia antiga, "as 3 raquetes", DNA Score) e RK-02-v2 (R$ 19,99, 670 avaliações, 5 min). Hoje: R$ 24,99, 776 avaliações, 3 min, "as 10 raquetes do seu perfil".
- Meta, dezembro até 17/12: 48 dos 63 anúncios ativos no prejuízo (maioria Retrozap). Perguntado ao Gui se pausa; sem resposta. O Estúdio não mexeu na conta.
- 19/12 (rotina diária): Mesa sem rodada nova (S07 ultimaRodada=1, já processada). D-S67, D-S74, D-S75 e D-S76 reprovados sem comentário em 19/12 → S09 todo decidido (16/38 quadros liberados; sem story em 06, 07, 08 e 11/01). STATUS do S07 marca como reprovados os Q/R decididos em 17/12. Backlog: 3 packs à frente (S07, S08, S09), nada produzido.
- 31/12 (rotina diária): Mesa sem decisão nova desde 19/12 e sem rodada nova; nada novo liberado. Backlog: só o S09 estava à frente da semana (S08 em curso) e todo decidido → produzido o **S10 SPORT DNA (qua 13/01 a ter 19/01)**, pendente na Mesa v129: D-S77..D-S83 (stories), D-R39/D-R40/D-R41 (reels), D-C36..D-C39 (carrosséis). Temas novos: volta depois da cruzada, treino de tiros (RUN), slice, deixadinha, saque + 1, corrente de retorno (SURF), forehand invertido. Sem acesso ao Mixkit na nuvem: os reels usam as trilhas dos reels reprovados que nunca foram ao ar (D-R35 18,4 s; D-R28 e D-R29 15 s → D-R40/D-R41 com 2 cenas e 15 s). Para caber no limite de 512 arquivos, saíram da Mesa as peças do S06/S07 (datas passadas, decisões seguem no banco) e 96 mídias delas. Scripts: `pipeline/tatica/s10.py` e `pack10.py` (rodam numa pasta com `tatica/`, `social` = clone e `rk/mk/<faixa>.mp3`).
