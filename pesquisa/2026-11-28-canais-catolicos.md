# Pesquisa de canais católicos: PT + EN, vídeo curto, 2026-11-28

Mapeamento de canais que publicam vídeos curtos (YouTube Shorts e TikTok) com temática católica, escolhidos pelo **múltiplo sobre a mediana do próprio canal** (views do vídeo viral / mediana dos ~20–40 últimos curtos da conta). Isso separa "o vídeo que funcionou" de "o canal que é grande".

Como foi feito: `yt-dlp` via `ranquear.py` (metadados, sem login), extração de 5 frames (`folha.jpg`) + subtítulos/transcrição para vídeos selecionados, pesquisa web para complementar dados de canais bloqueados pelo yt-dlp. Vídeos apagados após extração. Limitações: TikTok PT bloqueia muitos perfis via `secondary user ID`; nesses casos os dados vieram de pesquisa web ou de handles que funcionaram (`artepiedosa`, `pocketterco`, `lucasrlancaster`, `cancaonovaoficial`). Múltiplos muito altos em contas com histórico longo (ex.: `legadocatolico` com 236x) podem refletir acúmulo de views antigo + viralização recente — interpretar como teto atingível, não mediana.

---

## Os canais

### YouTube Shorts

#### PT — canais faceless (referência para nosso projeto)

| Múltiplo | Views | Canal | Handle YT | Duração típica | Frequência | Formato visual | Gancho (vídeo top) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 64x | 16k | Frei Gilson | @freigilsonoficial | 60–90s | Raro em Shorts | Corte de pregação + legenda dramática | "Se você está ansioso..." |
| 18x | 20k | Legado Católico | @legadocatolico | 60–90s | Raro em Shorts | Pinturas clássicas + narração | "Santo Antônio casamenteiro" (história) |
| 10x | 10k | Legado Católico | @legadocatolico | 60–90s | Raro em Shorts | Pinturas clássicas + narração | Fátima — fato histórico |
| 10.5x | 78k | Pe. Leonardo Wagner | @PadreLeonardoWagner | 30–60s | Esporádico | Rosto + B-roll | "Perdi 5 mil seguidores" |
| 10.2x | 63k | Pe. Reginaldo Manzotti | @PadreReginaldoManzotti | 30–60s | Esporádico | Rosto + oração | Oração em inglês |
| 9.5x | 18k | Lumine TV | @LumineTV | 30–60s | Esporádico | Pinturas históricas + texto | Momentos históricos da Igreja |
| 6.4x | 15k | Pocket Terço | @EnsinoCatolico | 45–90s | Semanal | Pinturas clássicas + legenda discreta | "Salve Regina" gregoriano |
| 6.4x | 14k | Arte Piedosa | @ArtePiedosa | 28–114s | Semanal (domingos) | Animação 2D Frei Gilsinho + legenda | "Pentecostes" — discípulos trancados |
| 6.2x | 30k | Arautos do Evangelho | @CanalArautosdoEvangelho | 60–120s | Esporádico | Rosto + texto drama vermelho | "Padre tentou destruir a fé" |
| 5.9x | 37k | Lucas R. Lancaster | @LucasRLancaster | 60–120s | Semanal | Rosto + imagens históricas | "Homem moderno = homem medieval invertido" |
| 4.4x | 55k | Padre Paulo Ricardo | @padrepauloricardo | 31–157s | Diário | Rosto + legenda animada | "A arma de Nossa Senhora" |
| 3.8x | 6.2k | Canção Nova | @cancaonova | 30–60s | Esporádico | Imagens devocionais + rosto | "Chiara Corbella" |

> **Nota:** `@ocatolico.animado` não aparece nesta tabela porque publica 2x/dia no YouTube, o que eleva a mediana e dilui os múltiplos individuais — mas é o canal a ser monitorado (ver abaixo).

**Destaque especial — O Católico Animado (`@ocatolico.animado`):**
- Mediana: ~1.3k views. Publica **2× por dia** no YouTube Shorts (ritmo excepcional).
- Formato: animação 3D flat/low-poly — cardeais como cones coloridos, papa em branco simplificado, cenários estilizados, cenas de 3–4s, legenda grande branca no topo.
- Temas: Conclave, Exorcista, Cor da Roupa do Padre, Guarda Suíça — curiosidades institucionais da Igreja.
- Duração: 60–89s.
- Prova de que animação 3D faceless funciona no nicho, mesmo com mediana modesta, pela consistência e frequência.

---

#### EN — canais faceless / animação (arquitetura visual relevante)

| Múltiplo | Views | Canal | Handle YT | Duração típica | Frequência | Formato visual | Gancho (vídeo top) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60.9x | 399k | Messages of Christ | @messagesofChrist | 33–95s | 2–3x/semana | 3D archaeology fotorrealista + locações reais | "Temple Mount entrance" — Jerusalém 3D |
| 14.5x | 64k | Openlight Media | @OpenlightMedia | 30–60s | Esporádico | Conversa pastoral / rosto | "Irmã explica Harry Potter" |
| 14.7x | 81k | EWTN | @EWTN | 20–55s | Esporádico | Misto (rosto + clipes) | Humor/reflexão litúrgica |
| 13.8x | 3.4k | Claritas Studios | @ClaritasStudios | 30–60s | ~Mensal | Animação 2D familiar (adolescentes+anjos) | "Act of Contrition" oração animada |
| 9.2x | 211k | Counsel of Trent | @TheCounselofTrent | 60–95s | Semanal | Rosto + B-roll | "Por que não me ofendo com Wes Huff" |
| — | ~1–5k | 3nity Studios | @3nity-studios | 7–38s | 2x/semana | CGI 3D (Coming of the Messiah) | Série de WIPs bíblicos em 3D |
| — | ~300–2k | BibleToons 3D | @BibleToons3D | 30–60s | Irregular | Animação 3D bíblica | Histórias do NT em 3D |
| 5.3x | 603k | The Catholic Crusade | @TheCatholicCrusade | 30–60s | Semanal | Rosto + imagens de santos | Guardian Angel Prayer |

**Destaque especial — Messages of Christ (`@messagesofChrist`):**
- Único canal EN que faz **3D archaeology** sério: reconstruções tridimensionais de Jerusalém, Monte do Templo, caminhos bíblicos + locações reais filmadas in loco.
- 60.9x de múltiplo — o maior entre faceless/animação EN.
- Publica 2–3x/semana. Prova de que a aposta em qualidade visual bíblica (não humor) tem teto alto.

---

#### EN — canais com rosto (referência de formato e gancho)

| Múltiplo | Views | Canal | Handle YT | Frequência | Formato | Gancho (vídeo top) |
| --- | --- | --- | --- | --- | --- | --- |
| 49x | 1.5M | Breaking in the Habit | @BreakingInTheHabit | 1–2x/semana | Vlog de frade (57–178s) | "Day in the Life of a Friar" |
| 39x | 585k | Pints with Aquinas | @PintsWithAquinas | Diário | Apologética + cultura pop (21–71s) | "Lord of the Rings and Religion" |
| 18.7x | 440k | Pe. Chrystian Shankar | @PadreChrystianShankar | Esporádico | Humor + eventos litúrgicos | "Mãe que chama filho na missa" |
| 15.7x | 5.6M | Fr. David Michael | @FatherDavidMichael | Diário | Humor de padre POV (5–49s) | "POV: answering wedding requests" |
| 9.2x | 211k | Counsel of Trent | @TheCounselofTrent | Semanal | Apologética resposta (60–95s) | "Por que não me ofendo c/ Wes Huff" |
| 9x | 203k | Bishop Barron | @BishopBarron | Diário | Homilia + teologia (30–60s) | Debate com TheoVon |
| — | ~24k | Ascension Presents | @AscensionPresents | Diário | Liturgia / Fr. Mike Schmitz (14–56s) | Clips devocionais diários |

---

### TikTok

#### PT — faceless / misto

| Múltiplo | Views | Conta | Duração | Frequência | Formato visual | Gancho |
| --- | --- | --- | --- | --- | --- | --- |
| 236x | 174k | @legadocatolico | 60–90s | Raro | Pinturas clássicas renascentistas + narração IA | "São Jorge guerreiro" — história dramática |
| 183x | 135k | @legadocatolico | 60–90s | Raro | Foto da Tilma + OpusClip verde/branco | "Milagre nos olhos de N. Sra. de Guadalupe" |
| 23x | 17k | @legadocatolico | 60–90s | Raro | Pinturas históricas + locações | "História da Basílica de São Pedro" |
| 52x | 65k | @artepiedosa | 30–90s | Quase diário | Animação 2D Frei Gilsinho + legenda branca | "Frei Gilsinho nos momentos de sofrimento" |
| 29x | 14k | @ocatolico.animado | 60–89s | Raro no TikTok | Animação 3D flat — Conclave explicado | "Como surgiu o Conclave" |
| 17.5x | 55k | @cancaonovaoficial | 30–90s | Esporádico | Misto institucional | Apoio / missão Canção Nova |
| 13.7x | 45k | @lucasrlancaster | 60–120s | Semanal | Rosto + imagens históricas | "Malafaia vs. Reforma Protestante" |
| 12.2x | 32k | @institutohesed | 30–60s | Esporádico | Devoção mariana + imagens | "Convide Maria para sua casa" |
| 6.2x | 20k | @pocketterco | 51–86s | Diário | Pinturas históricas + legenda discreta | "Por que a Missa se chama Missa?" |

**Destaque especial — Legado Católico (`@legadocatolico`):**
- Formato: colagem de pinturas renascentistas/barrocas de São Jorge (Uccello, Raphael, outros) + locações históricas reais de Roma filmadas pelo criador. Narração IA em PT. Legendas OpusClip em verde/branco.
- 236x de múltiplo é o maior entre todos os canais PT mapeados.
- Padrão replicável: domínio público (pinturas) + narração dramatizada + história de santo guerreiro.

---

#### EN — faceless / misto

| Múltiplo | Views | Conta | Duração | Frequência | Formato visual | Gancho |
| --- | --- | --- | --- | --- | --- | --- |
| 41.5x | 10M | @fatherdavidmichael | 5–47s | Quase diário | Humor de padre / vlog POV | "chill guy priest" |
| 38.2x | 89k | @pintswithaquinas | 21–83s | Diário | Cultura pop + fé (rosto/misto) | Silmarillion e catolicismo |
| 26.4x | 122k | @catholicanswers | 57–132s | Diário | Rosto + B-roll P&B | "Was Mother Teresa evil?" |
| 16.3x | 5.6k | @claritasstudios | 30–60s | Esporádico | Animação 2D soft (Daisy & Sheep) | Personagem ovelhinha aprendendo virtudes |
| 12.6x | 34k | @counseloftrent | 60–90s | Semanal | Rosto + B-roll | Jerusalém Cross explicado |
| 12.3x | 64k | @hallowapp | 30–60s | Esporádico | Misto (testemunho + imagens) | "Baby bento" / devoção cotidiana |
| 9.8x | 10.8k | @thecatholiccrusade | 30–60s | Semanal | Rosto + imagens de santos | St. Michael Prayer |
| 7.8x | 12.5k | @catholicsaints | ~9s | Diário | Foto P&B + texto Wikipedia superposto | St. Faustina — formato mínimo |

**Destaque especial — Catholic Saints (`@catholicsaints`):**
- Formato mais minimalista mapeado: foto P&B da santa, texto da Wikipedia superposto no topo, **9 segundos**, sem narração, sem música.
- Mediana: 1.6k views. 7.8x de múltiplo. Prova de que "fact dump" ultra-rápido funciona no TikTok EN.

---

## Estilos visuais e formatos

### 1. Animação 2D familiar
**Exemplos:** ClaritasStudios (EN), ArtePiedosa (PT)
- Personagens: frades, anjos, ovelhinhas, adolescentes em cores pastel suaves
- Frei Gilsinho (ArtePiedosa) **não tem boca** — peculiaridade estética que humaniza sem humanizar demais
- Legenda branca simples sobre a cena; sem vinheta agressiva
- Duração: 30–90s
- Publica esporadicamente (Claritas ~mensal; ArtePiedosa diário no TikTok, semanal no YT)
- **Risco:** estilo mais trabalhoso; ClaritasStudios tem mediana de 245 views no YT — pequeno mas consistente

### 2. Animação 3D flat / low-poly
**Exemplo:** O Católico Animado (`@ocatolico.animado`, PT)
- Personagens geométricos simples: cardeais como cones coloridos, papa em branco, cenários estilizados
- Cenas de 3–4s cada; narrativa rápida por blocos; legenda grande branca no topo
- Temas: curiosidades institucionais (Conclave, Exorcista, Cor da Roupa)
- 2× por dia no YouTube — escalabilidade altíssima
- **Referência direta para nosso Remotion/Three.js**

### 3. Galeria de pinturas clássicas + narração
**Exemplos:** Legado Católico (TikTok PT), Pocket Terço (TikTok PT), Lumine TV (YT PT)
- Pinturas renascentistas e barrocas de domínio público montadas em sequência
- Narração IA ou gravada sobre as imagens; legendas OpusClip (verde/branco) ou neutras (branco discreto na base)
- Locações históricas reais filmadas complementam quando disponíveis
- **Formato mais seguro para representação de santos**: usa obras já canonizadas pela tradição

### 4. Foto P&B + text overlay (minimalista)
**Exemplo:** @catholicsaints (TikTok EN)
- Foto em preto e branco do santo
- Texto Wikipedia superposto no topo da tela
- 9 segundos; sem narração; sem música
- Mediana modesta, mas múltiplo de 7.8x — funciona como "curiosidade rápida"

### 5. Teologia visual com pinturas históricas
**Exemplo:** @pocketterco (TikTok PT), @LumineTV (YT PT)
- Pinturas históricas de missas medievais, papas, Bento XVI
- Legendas discretas brancas na base; foco em fatos litúrgicos precisos
- Publica diariamente; formato escalável; duração 51–86s
- Engajamento alto entre fiéis praticantes

### 6. 3D Archaeology fotorrealista
**Exemplo:** @messagesofChrist (YT EN)
- Reconstruções 3D de Jerusalém e locações bíblicas + tomadas reais de drones/câmera no local
- Produção mais cara, mas **60.9x de múltiplo** — maior entre todos os faceless EN
- Publica 2–3x/semana
- Formato aspiracional para nosso pipeline; viável com assets 3D de domínio público (Sketchfab) + Blender

### 7. Rosto com drama textual
**Exemplos:** Arautos do Evangelho (YT PT), @catholicanswers (TikTok EN)
- Primeiro plano de rosto + B-roll + texto com destaque de cor (vermelho/branco em Arautos; B&W stock em CatholicAnswers)
- Palavras-chave emocionais em destaque: "ÓDIO CONTRA A FÉ", "evil?", "destroy"
- Funciona para apologética e resposta a controvérsias — exige rosto, não replicável faceless diretamente

---

## O que viraliza no católico curto

1. **Santo guerreiro/patrono com história dramática.** São Jorge, Santa Rita, São Miguel, São Sebastião. O padrão: começa com o contexto histórico, entra na batalha ou milagre, termina com devoção atual. `@legadocatolico` chegou a 236x assim. Funciona com pinturas clássicas (sem gerar rosto por IA).

2. **Curiosidade científica ou histórica sobre o sagrado.** "Cientistas provaram que nos olhos da tilma de Guadalupe há reflexos de pessoas presentes em 1531." "O Conclave durou 3 anos porque estavam trancados com chave (cum clave)." `@legadocatolico` (183x Guadalupe) e `@ocatolico.animado` (29x Conclave) provam o formato.

3. **Liturgia cotidiana explicada.** "Por que a Missa se chama Missa?" (6.2x pocketterco). "Por que o padre usa essa cor?" (ocatolico.animado). "O que é o exorcista da diocese?" (ocatolico.animado). Fiel praticante compartilha porque aprende algo que usa.

4. **Oração poderosa + intercessão de santo.** Guardian Angel Prayer (5.3x @TheCatholicCrusade YT; 603k views). Santa Rita (16.4x @PadreAlexNogueira; 828k views). São Bento. O vídeo entrega a oração, não só fala sobre ela — fiel compartilha para "rezar junto".

5. **Apologética que defende a Igreja contra um ataque real.** "Was Mother Teresa evil?" (26x @catholicanswers TikTok). "Padre tentou destruir a fé" (6.2x @CanalArautos). O título é a acusação, o vídeo é a resposta — fiel se sente representado e compartilha.

6. **Momento humano de frade/padre** (exige rosto). "Day in the Life of a Friar" (49x, 1.5M @BreakingInTheHabit). "POV answering wedding requests" (15.7x, 5.6M @fatherdavidmichael). Formato de humor/humanidade — não replicável faceless, mas dita o que o público quer de *voz*.

7. **"Fact dump" litúrgico diário.** `@pocketterco` publica diariamente no TikTok: fatos precisos sobre a Missa, o Rosário, a liturgia, sempre com pinturas clássicas. Baixo múltiplo individual mas **alto alcance acumulado** — a consistência constrói audiência fiel.

---

## Riscos doutrinários e de representação

### Jesus

- **CCC 2131:** a Encarnação autoriza representações visuais de Cristo; iconoclastas foram condenados (Niceia II, 787 d.C.). A representação é legítima, mas deve seguir a tradição iconográfica.
- **Risco principal:** "AI Jesus slop" — TikTok viral (2024–2025) de Jesus genérico hiper-sentimental em 3D fotorrealista gerou backlash severo de fiéis e de críticos seculares. Associação com conteúdo manipulativo e fraudes (vídeos virais com Jesus pedindo clique/like).
- **Regra prática:** nunca gerar rosto de Jesus por IA generativa sem curadoria. Usar obras canonizadas pela tradição: pinturas clássicas (da Vinci, El Greco, Murillo), ícones ortodoxos/orientais, mosaicos históricos. IA para cenário/ambiente, não para rosto.
- **POV Jesus (TikTok):** formato viral controverso ("você está sendo batizado", "você está na última ceia") — atrai views mas divide fiéis e gera denúncias por desrespeito. Não recomendado.

### Nossa Senhora

- **Aparições:** mencionar apenas aparições reconhecidas oficialmente pela Igreja (Guadalupe, Fátima, Lourdes, Aparecida, Knock, Banneux, Beauraing, Akita). Tratar como dogma aparições em análise (Medjugorje) é erro frequente nos comentários.
- **Representação visual:** IA gera Imaculado Coração sem os detalhes teológicos corretos (chamas, espinhos, proporção do terço, coroa de doze estrelas). Usar imagens oficiais: tilma de Guadalupe, fotos reais de santuários, pinturas clássicas reconhecidas.
- **Regra prática:** não gerar rosto de Maria por IA. Para vídeos sobre Guadalupe, usar a tilma real (imagem de domínio público). Para Fátima, usar fotos históricas e as estátuas do santuário.

### Eucaristia

- **Milagres eucarísticos:** funcionam muito bem em views, mas exigem precisão total. Usar **apenas** milagres reconhecidos pela Igreja: Lanciano (750 d.C.), Buenos Aires (1992/1996, estudado por Zugibe), Legnica (2013), Tixtla (2006), Sokolka (2008). Não inventar.
- **Redemptionis Sacramentum (2004):** representações da Eucaristia devem manter sobriedade e reverência. Dramatizar a cena da consagração com 3D fotorrealista sem fundamento histórico viola esse princípio.
- **Regra prática:** para vídeos sobre milagres eucarísticos, usar imagens das relíquias (Lanciano tem fotos reais), relatórios científicos citados com precisão, e narração reverente — nunca dramatização fictícia da cena de consagração.

### Regras práticas consolidadas para nosso canal

| Elemento | Permitido | Evitar |
| --- | --- | --- |
| Rosto de Jesus | Pinturas clássicas, ícones históricos | Rosto gerado por IA, POV Jesus vlogger |
| Rosto de Maria | Tilma de Guadalupe, fotos de santuários, pinturas históricas | Rosto gerado por IA |
| Santos | Pinturas e esculturas históricas de domínio público | IA gerando feições de santo desconhecido |
| Eucaristia | Fotos reais de relíquias reconhecidas; linguagem reverente | Dramatização CGI da consagração |
| Aparições | Apenas aprovadas oficialmente | Medjugorje como dogma; mensagens não aprovadas |
| Milagres | Apenas reconhecidos pela Igreja | Milagres duvidosos ou inventados |
| IA para cenário/ambiente | ✅ Sim | — |
| IA para rosto de figuras sagradas | ❌ Não | — |

---

## Oportunidades de nicho

1. **"Santos guerreiros" em PT — faceless com pinturas clássicas.**
   São Jorge (legadocatolico: 236x), São Miguel, São Sebastião, São Bento. Há pinturas de domínio público abundantes (Uccello, Raphael, Caravaggio). Formato replicável com Remotion: galeria de pinturas + narração + legenda. Sem concorrência forte em PT faceless animado.

2. **Milagres eucarísticos com evidência científica.**
   Pouquíssimos canais PT faceless cobrem Lanciano (carne e sangue; tipo AB; nenhuma conservação por 1270 anos), Buenos Aires (Zugibe, Columbia), Sokolka ou Legnica. Padrão: fato histórico → análise científica → conclusão devocional. Muito compartilhável entre fiéis e curioso para não-crentes.

3. **Liturgia cotidiana explicada — série "Por que a Igreja faz isso?"**
   `@pocketterco` faz com pinturas planas, mas há espaço para formato mais visual com nosso Remotion/3D. "Por que o padre beija o altar?" "O que o diácono faz?" "Por que há incenso?" Publica diariamente, engajamento de fiel praticante.

4. **Conclave/Vaticano explicado — animação 3D flat.**
   `@ocatolico.animado` faz isso excepcionalmente (2x/dia, formato 3D flat) e tem 29x de múltiplo no TikTok. Formato replicável no nosso pipeline Three.js/Remotion. Temas: história dos papas, eleições históricas, estrutura da Cúria, Guarda Suíça.

5. **Apologética em PT — faceless animado.**
   `@lucasrlancaster` e `@legadocatolico` fazem apologética com rosto/narração, mas há lacuna de formato faceless animado em PT. Padrão EN: pergunta acusatória no título ("Era a Madre Teresa má?") → resposta com evidência em 60–90s.

6. **"Santo do dia" — série diária escalável.**
   Publicar 1 short/dia com o santo do dia: 30–45s, pinturas históricas, 1 fato surpreendente da vida, oração curta. `@catholicsaints` faz em EN (9s minimalista). Em PT animado com Remotion, pode diferenciar. Fácil de escalar com templates.

7. **Curiosidades que você não sabia sobre a Missa.**
   "O 'Ite missa est' deu nome à Missa." "O Gradual veio dos degraus do altar." "O Introito era cantado até 1970." Fiel compartilha porque aprende algo que usa toda semana. Engajamento devocional alto, risco doutrinário baixo.

---

## O que isso muda no nosso formato

- **Visual do nicho catolicismo já existe** (engenheiro criou `theme.ts`, `MediaScene.tsx` em 2026-11-28). O foco agora é **o gancho e o formato**: não "hoje é a festa de São Jorge", mas "São Jorge matou um dragão real — ou metafórico? A Igreja tem uma posição."
- **Pinturas clássicas de domínio público + narração IA** é o formato faceless PT de maior múltiplo (legadocatolico, 236x). Replicável com Remotion: array de imagens, transição suave, narração TTS, legenda OpusClip-style.
- **Animação 3D flat** (ocatolico.animado) é o formato PT que mais escala: 2x/dia, templates reutilizáveis, temas ilimitados em curiosidades institucionais. Alinha com nosso pipeline Three.js.
- **Duração-alvo:** 60–90s para curiosidade/história; 30–45s para oração ou fato rápido.
- **Sem gerar rosto de figuras sagradas** (Jesus, Maria, santos) por IA — usar pinturas clássicas ou fotos reais de obras reconhecidas.
- **Série antes de vídeo avulso:** "Santos Guerreiros #1 — São Jorge", "Por que a Igreja faz isso? #1 — O Introito", "Milagre Eucarístico #1 — Lanciano". Expectativa de continuidade fideliza.
- **Verificação teológica** em cada roteiro antes de publicar: aparições aprovadas, milagres reconhecidos, citações do Magistério com fonte.

---

## Horários (ponto de partida)

Mesmo que a pesquisa anterior (2026-11-26): não há estudo sério só do Brasil para catolicismo. Dados de canais religiosos PT sugerem pico de segunda a sábado fora do horário de missa. Ponto de partida, horário de Brasília:

- **Seg a sex:** 07:30 (antes da missa matinal), 12:30, 19:30 (após terço)
- **Sáb e dom:** 11:00 (antes da missa dominical), 15:00, 20:00

Para a conta em inglês: EUA 2–5h atrás. Reavaliar após 2 semanas com painéis do TikTok Studio e YouTube Studio.

> A maioria dos canais católicos PT relevantes publica **independente de horário** (esporádico ou diário sem padrão fixo), o que sugere que o algoritmo distribui por interesse declarado, não por horário. Consistência de frequência pesa mais que janela de publicação.

---

## O que mudou em relação à pesquisa anterior (2026-11-26)

| Dimensão | Programação (nov-26) | Catolicismo (nov-28) |
| --- | --- | --- |
| Canais com rosto vs. faceless | ~50/50 | Faceless (pinturas + animação) domina os maiores múltiplos em PT |
| Maior múltiplo PT | 148x (Filipe Deschamps TikTok) | 236x (@legadocatolico TikTok — São Jorge) |
| Maior múltiplo EN | 132x (ByteByteGo TikTok) | 60.9x (@messagesofChrist YT — 3D archaeology) |
| Formato visual dominante | Diagrama que se monta + código | Pinturas clássicas + narração (PT) / 3D flat (PT) / 3D archaeology (EN) |
| Duração ideal | 45–60s (conceito) / 20–30s (achado) | 60–90s (história/curiosidade) / 30–45s (oração/fato) |
| Risco específico | Erros técnicos, copyright de código | Erros doutrinários, representação de figuras sagradas por IA |
| Escalabilidade faceless | Alta (ByteByteGo: diagrama automatizável) | Alta para 3D flat e série de pinturas; menor para 3D archaeology |
| Série diária viável | Sim (bug de produção, algoritmo em 1 min) | Sim (santo do dia, liturgia cotidiana, curiosidades da Missa) |

---

*Fontes: yt-dlp (metadados), pesquisa web (canais sem acesso via yt-dlp), frames e subtítulos extraídos e apagados, CCC 2131/1159/1162, Redemptionis Sacramentum 2004, literatura sobre "AI Jesus slop" (The Atlantic, America Magazine, 2024–2025).*
