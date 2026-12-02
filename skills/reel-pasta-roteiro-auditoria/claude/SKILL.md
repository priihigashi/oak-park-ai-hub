---
name: "reel-pasta-roteiro-auditoria"
description: "Ciclo de todo reel: pasta + TRANSCRIÇÕES + ROTEIRO, auditoria e regras de ritmo/tela, vale para todos os skills de reel."
---

> Esta skill existe em 3 lugares (Mac, Drive "Tools, Skills & Flows > Skills > Skills de Reels e Carrosséis > Pasta, roteiro e auditoria", GitHub priihigashi/oak-park-ai-hub skills/reel-pasta-roteiro-auditoria/claude/). Toda mudança vai nos 3 e ganha linha no Skills Tracker. Última mudança: 02/12/2026, seção S (storyboard + shotlist).

# Roteiro (história primeiro) + pasta do reel + prompt de auditoria

Vale para TODOS os skills de reel (reel-motion-limpo, reel-colagem-jornalistica, reel-pontilhado-cinetico, reel-timeline-jornalistica, reel-placar-checagem, reel-desabafos-notinhas, reel-3d-historinha, reel-split-caderno-3d, reel-opc-split, quem-tem-culpa, reel-opc-dica-pontilhado).

## Roda sozinho (regra dela, 7/nov/2026)
Quando qualquer skill de formato de reel começa (split, pontilhado, colagem, timeline, motion, 3D, placar, desabafos, OPC, quem-tem-culpa), este ciclo inteiro vem junto sem ela pedir: pasta, TRANSCRIÇÕES, ROTEIRO, tracker, prompt de auditoria do ChatGPT, checagem de zona segura e a REVISÃO VISUAL abaixo antes de mostrar qualquer prévia. Ela ter que pedir auditoria ou revisão é erro. O pedido separado ("/reel-pasta-roteiro-auditoria") existe só pra quando ela quiser usar fora de um reel.

**Revisão e feedback: como as skills se encaixam (regra dela, 12/nov/2026).** Ela não precisa saber qual chamar: ela fala normal e eu escolho. Todas continuam funcionando sozinhas (standalone) também.
- **Rodam sozinhas em todo reel:** esta skill (pasta, ROTEIRO, prompt do ChatGPT), roteiro-storytelling (com as sementinhas), auditoria-dissonancia (político), reel-zona-segura.
- **Recados na tela (auditoria-na-tela, modo leve):** toda prévia pode ter poucos recados vermelhos removíveis (✂️ 🔁 💬 📏 ⚠️ 🌱), botão "Com recados / Sem recados", nunca no MP4. Imagem temporária sempre ganha recado.
- **Ela manda feedback:** pequeno, eu corrijo direto e conto em 1 linha; grande ou "não gostei de nada", vira card de antes e depois (cards-feedback).
- **Ela pede auditoria, revisão ou diz que tá zoado:** auditoria-na-tela completa. O que a auditoria acha de pequeno vira recado; cena que ela sugere trocar inteira vira card na aba Feedback (cards-feedback).
- A antiga recados-na-tela foi absorvida pela auditoria-na-tela (modo leve).

## Planejar a entrega no Drive ANTES de começar (todos os skills, 15/nov/2026)
Todo arquivo final (MP4, PNG, PDF) tem que chegar sozinho na pasta certa do Drive. Antes de produzir, escolher o caminho que permite isso, nesta ordem:
1. Mac conectado (Claude no app do Mac): trabalhar com os arquivos lá e gravar o final direto na pasta sincronizada do Google Drive para desktop (Shared drives/<drive>/...). Se o Mac não estiver ligado à conversa, pedir no começo pra ela abrir a conversa no Mac, antes de gastar tempo.
2. Arquivo pequeno (texto, doc, imagem leve): conector do Drive.
3. Só nuvem (sem Mac): o conector não sobe vídeo grande. Avisar NO COMEÇO, não no fim, e combinar: ela salva pelo cartão do arquivo no celular (Compartilhar > Drive) ou abre a conversa no Mac.
Se escolher qualquer caminho que não termine no Drive, dizer por quê em uma frase, no começo. Fontes que vêm do Mac (álbum, pastas) também: preferir trabalhar no Mac, onde a saída vai pro Drive sincronizado.

## Pesquisa em pares antes do roteiro (todos os reels, regra dela 24/11/2026)
Antes de escrever o roteiro de qualquer reel de checagem, notícia ou resposta a vídeo:
1. Separar o assunto (ou a transcrição do vídeo comentado) em PONTOS, na ordem.
2. Pra cada ponto, dividir as perguntas em 2 blocos que se conferem, cada um com várias perguntas. Ex.: A = fonte primária (dado, lei, votação, estudo, vídeo original) e B = contexto (imprensa de 2 lados, falas datadas, quem tentou corrigir e quem barrou, o que cada lado vai rebater). Site do governo é exemplo, não obrigação: a pergunta define a fonte.
3. 2 agentes por ponto, TODOS os pontos ao mesmo tempo. Cada um salva a pesquisa no arquivo do seu ponto com [OK 2+] / [1 fonte] / [NÃO CONFIRMADO].
4. Juntar A e B de cada ponto (concorda, diverge, qual fonte vale) antes de decidir quais pontos entram, a ordem e o fluxo dos cards. Detalhe completo em automacao-news-continuar, seção "Pesquisa em pares".

## Ciclo completo de todo reel (vale pra todos os skills de formato)
1. **Começo:** este skill (pasta, TRANSCRIÇÕES, linha no tracker), o roteiro escrito pelo skill **roteiro-storytelling**, a **auditoria-dissonancia** (em reel político ou de notícia, logo depois do roteiro), o **STORYBOARD + SHOTLIST** (seção S, obrigatório, nunca pular) e o prompt de auditoria do ChatGPT.
   - Ordem fixa: roteiro → STORYBOARD + SHOTLIST salvo no Drive → só então prévia/HTML.
2. **Meio:** skill do formato (colagem, pontilhado, timeline, split, 3D, OPC...) + reel-zona-segura, com prévia, aprovação e MP4.
3. **Postar:** postar-agendar.
4. **Fechamento:** **reel-fechamento**, logo depois que o Metricool confirmar a publicação, sem ela pedir:
   - MP4, capa e zip da fonte da prévia na pasta;
   - NOTE no ROTEIRO;
   - tracker completo (resumo, fatos, fontes, pessoas, ficha técnica, notas e repost);
   - aba de collabs;
   - repost no calendário;
   - limpeza.
   O mesmo skill cobre a correção quando acharem erro num post já publicado.

## Crédito só com aprovação dela (regra de todos os reels, 10/nov/2026)
Nunca dar crédito a ninguém sem perguntar antes: criador, comentarista, página ou veículo cujo vídeo ou post serviu de referência. Isso vale no vídeo, na legenda, no 1º comentário e no 2º comentário. Antes de colocar qualquer "Inspirado em", "via", @ ou nome de quem serviu de referência, perguntar a ela e só pôr se ela aprovar. Esta regra vale mais que qualquer linha de skill de formato que mande creditar. A única exceção é a atribuição que a licença exige (foto ou música CC BY): essa continua indo no comentário, mas avisar a ela no relatório.

## Padrão mínimo de qualidade (todos os reels, mesmo que o skill do formato não repita)
Por que existe: em 6/nov/2026 uma conferência mostrou que alguns skills de formato não tinham todos os itens abaixo. Eles ficam aqui, num lugar só, pra nenhum formato ficar pra trás.
- **Prévia ao vivo antes de qualquer MP4:** tamanho de celular, áudio sincronizado, play e busca, botões de -30/-10/-5/+5/+10/+30 s e velocidades 1 / 1,05 / 1,1 / 1,2 / 1,5 / 2 / 3x. Republicar no mesmo link a cada rodada dizendo o que mudou, guardando a versão anterior.
- **Notas na prévia:** caixa logo abaixo das velocidades, com botão de copiar, sem quebrar a rolagem da página.
- **Fonte da prévia SEMPRE no Drive, a cada versão (regra dela, 29/nov/2026; vale pra todos os skills de reel, carrossel e post, OPC e UGC inclusos):** toda vez que publicar ou republicar uma prévia, no MESMO turno salvar na pasta da peça um zip `prévia_html_<slug>_vN.zip` com index.html e todos os arquivos que ela usa (js, json, voz, fontes, imagens). Nunca apagar o zip da versão anterior. Arquivo acima de ~3 MB não sobe pelo conector: deixar fora do zip e escrever no doc qual ficou de fora e de onde baixar de novo. Por quê: se os tokens do Claude acabarem, o ChatGPT/Codex precisa conseguir abrir, editar e renderizar a peça sem o Claude (o ChatGPT não abre artifact).
- **Doc CONTINUAR NO CHATGPT na pasta da peça:** criar na primeira prévia e atualizar a cada versão: link da prévia atual, nome do zip, em que pé está, o que falta ela decidir, o que não mexer (já aprovado), arquivos que ficaram de fora, e o passo a passo de render (Codex no Mac: Playwright Chromium 1080x1920 + ffmpeg H.264 -preset veryfast, detalhes na skill reel-renderizar). Uma prévia que só existe no artifact é peça perdida.
- **Na prévia também:** botão de baixar o vídeo (quando existir), legenda do post e 1º comentário prontos pra copiar, e a aba com o vídeo original quando o reel vier do vídeo de alguém.
- **Labels "Card 1, 2, 3..." e aba Feedback (skill cards-feedback, 12/nov/2026):** labels temporários que somem em ~2 s e nunca entram no MP4; aba Feedback vazia desde a primeira versão. A resposta que entrega a prévia termina com "Feedback: me fala o card e eu respondo com a skill cards-feedback."
- **Banner "toque pra continuar assistindo"** de 0:50 a 1:00, num espaço livre.
- **Ritmo de tela: nada parado, nada piscando (pedido dela, 14/nov/2026, reel PLP 299: a cena 3 ficou 20 s com a mesma tela).**
  - **A causa é texto demais.** Muito texto obriga a tela a ficar parada pra pessoa ler. Cada tela leva UMA ideia: palavra grande + no máximo uma linha curta. O resto vai pra fala ou pra legenda do post.
  - **Tela parada no máximo ~3 s.** Parada = tudo já entrou e só a voz fala. Passou de 3 s, a cena muda: entra sticker, uma palavra solta ganha destaque conforme a fala, troca um elemento mantendo outros fixos, ou entra uma tela de descanso (palavra gigante, vazado, serifa com brilhos). Fala longa vira várias batidas, cada uma com cerca de 3 a 4 s.
  - **O texto entra no COMEÇO da frase que fala dele**, nunca no fim.
  - **Tempo mínimo de leitura antes do corte:** nada novo entra no último 1,5 s antes da troca de cena (o ideal é 2 s). Meio segundo NUNCA: parece glitch e ninguém lê. A última frase de uma cena precisa de mais tempo de tela; planejar o corte a partir disso.
  - **Referência de leitura:** cerca de 2 s pra uma palavra grande, e mais uns 0,3 s por palavra além de 5. Se a conta passa de 3 s, o texto está grande demais: dividir.
  - **Estilo pra variar (coolonização / BR / Vox):** alternar tela cheia e tela de descanso; stickers com textura (foto P&B recortada, balão de comentário, ícone com contorno preto) sobre fundo colorido; palavras soltas em destaque entrando no ritmo da fala.
  - **Única exceção:** capa de carrossel (o quadro 0 do card 1 já tem tudo, sem revelação).
  - **Duas batidas seguidas nunca parecem a mesma tela** (14/nov/2026: o fim repetia "TRECHO DO TEXTO" e só somava texto por cima). Informação nova = tela nova (outro fundo ou outro layout), nunca empilhada em cima do título.
  - **Quando não vem mais nada, o bloco fica no meio** do espaço livre entre o topo seguro e a legenda. Título colado no alto com buraco embaixo é erro; conferir isso em todas as telas antes de renderizar, não só na que ela apontou.
  - **A primeira tela já tem algo logo depois da primeira palavra** (ex.: "Gente," → a frase entra no "esquece").
  - **Chamada na tela diz QUEM faz O QUÊ e ONDE** (ex.: "PT, responde aqui nos comentários com…" separado de "E VOCÊ? comenta, marca…"). Pedido pro político e pedido pro público nunca na mesma tela.
  - **Informação que a pessoa vai querer guardar fica na tela com "📸 Tira print"** (ex.: o artigo de cada ponto), em vez de mandar procurar na legenda.
  - **Auditoria obrigatória antes de mostrar:** pra cada cena e batida, medir (a) segundos parados depois da última entrada (máx. ~3 s), (b) tempo entre a última entrada e o corte (mín. 1,5 s), (c) palavras na tela por batida. O que falhar eu conserto sem ela pedir.
- **Voz final (14/nov/2026):** quando ela aprova uma voz, ela vale pro vídeo INTEIRO na hora (nada de metade com a voz rascunho) e a velocidade que ela der vale pro vídeo todo. Gerar em poucas tomadas longas e cortar nas pausas. Trecho que ela tirar da fala sai também da tela.
- **Marcações e collabs na postagem:** antes de perguntar, buscar a lista nos chats anteriores do mesmo tema (ex.: o carrossel). Conferir cada @ antes de postar e ter 2 reservas; o Metricool apaga @ inválido sem avisar antes (no PLP 299 caíram 4 de 15).
- **Animação casada com a fala (pedido dela, 12/nov/2026, reclamação repetida: "toda hora tem que ficar pedindo"):** antes de montar qualquer cena, fazer o MAPA DE BATIDAS: pegar o tempo de cada palavra da narração e listar, cena por cena, tudo que a voz cita (pessoa, número, lista de coisas, lugar, objeto, data). Cada item ganha algo que ENTRA NA PALAVRA (data-at no tempo da palavra): ícone de linha, sticker, foto, número contando, selo, gráfico. Lista falada ("gasto do governo, imposto das empresas, dinheiro dos estados"; "soja, minério e carne"; "pequena, média, grande") = um ícone por item, entrando um depois do outro. Nenhum trecho de mais de ~3 s com a voz citando algo e nada novo mexendo. Na revisão, conferir o mapa contra a tela segundo a segundo; o que faltar eu faço sem ela pedir.
- **Contador e placar começam quando aparecem:** número que sobe (placar, valor) conta a partir do momento em que o bloco entra na tela (data-at ou revelação), nunca escondido antes. Conferir com print em 3 tempos (início, meio, fim da contagem).
- **Toda pessoa citada tem foto:** pedido dela desde o começo de cada vídeo. Foto oficial: API de dados abertos da Câmara (dadosabertos.camara.leg.br/api/v2/deputados?nome=...) traz urlFoto que baixa pelo workbench do Composio; Senado: página do senador. Recortar com rembg local. Nunca entregar a cena com nome e sem rosto.
- **Notícia muda até a hora de postar (aprendido 12/nov/2026: o Senado aprovou o pacote enquanto a gente editava):** antes de gravar a voz final, antes de renderizar e no dia de postar, pesquisar de novo o assunto (busca extended do dia). Se mudou, avisar na hora, não postar o vídeo velho e reescrever só os trechos afetados. Ajustar "hoje/ontem/quinta" pro DIA EM QUE O VÍDEO VAI AO AR. Toda tela, legenda do post e 1º comentário entram na varredura.
- **Velocidade por trecho e pausas:** a prévia já abre na velocidade que ela escolheu (ex.: 1,15x) e aceita ajuste por cena (data-boost, ex.: +0,05x só num card); o MP4 aplica o mesmo (atempo só no trecho). Entre blocos da narração, pausa de no máximo ~0,1 s; não deixar respiro de 0,35 s.
- **ElevenLabs por blocos:** gravar a narração aprovada em blocos (1 take cada) pra poder trocar só um pedaço. Se um bloco sair com sotaque de Portugal ou errado, regravar só ele. Frase pra cortar: cortar no áudio pela pausa da frase, sem regravar.
- **Mover legenda = mover o resto junto:** se a legenda descer ou subir, o banner, o @ e a linha de fonte andam juntos (conferir o print do rodapé).
- **Blindagem contra "você não entende disso" (pedido dela, 12/nov/2026):** antes de mostrar a prévia, eu mesmo releio fala e tela procurando frase que um especialista usaria pra dizer que a página não sabe como o processo funciona (termo trocado, etapa fora de ordem, simplificação que vira erro, conclusão maior que a prova) e corrijo. O prompt do ChatGPT pede a mesma caça (item 6c).
- **Título que não acusa:** em card de exemplos, nada de "lado ruim" sobre político; usar "o que é criticado" / "o que ajuda". Quem foi citado em reportagem ganha a resposta dele em letra miúda quando houver ("não quis comentar").
- **Uma prévia só:** quando a voz final entra, a página mostra só a versão final; versões antigas ficam no histórico e não como link na página. Cabeçalho da prévia sempre diz a versão atual e a voz (ex.: "v16 · voz Senhor M."), pra ela saber que está vendo a certa.
- **Toda pessoa citada passa por investigação de perfil antes do roteiro (pedido dela, 11/nov/2026), em todo reel e post, de qualquer formato:** relator, autor de projeto, presidente de comissão ou da Casa, ministro, quem assinou, quem votou, comentarista.
  - Investigar o passado da pessoa: partido e ideologia (Bolognesi), lado de fato (ex.: partido de direita mas aliado do governo atual), cargos anteriores, votos e falas públicas sobre o tema, processos ou investigações, e se tem viés claro sobre o assunto. Anotar tudo no ROTEIRO, numa tabela "Pessoas no vídeo", com fonte.
  - **Bolsonarista é sempre sinalizado na tabela** (ex-ministro ou ex-vice do Bolsonaro, eleito com apoio dele, defende ele em público, vota com o bloco dele nos temas-chave).
  - **Isso serve pra análise, não pra rótulo.** Não precisa falar "bolsonarista" no vídeo toda vez. O que muda é a leitura: o que esperar dessa pessoa, se a notícia é boa ou ruim de verdade, o que pedir pro público. Ex.: "o projeto contra mentira na internet ganhou relator" parece avanço, mas o relator é o Mourão (Republicanos, direita, ex-vice do Bolsonaro), então a leitura certa talvez seja "agora é hora de cobrar", não "boa notícia". Só dizer o perfil em voz alta quando ele mudar o entendimento do tema, curto, com fonte e sem rótulo acusatório.
  - A auditoria do ChatGPT e a auditoria de dissonância recebem essa tabela pra conferir.
- **Ficha de quem dá opinião (pedido dela, 12/nov/2026), em todo reel e post:** vale pra toda voz que opina ou conclui, não só político: economista, analista, colunista, comentarista e o próprio jornal ou emissora que passa a notícia. Principalmente quando a gente vê distorção de informação ou de conclusão.
  - Investigar: onde trabalha hoje (banco, corretora, consultoria, universidade, partido, governo), se é sócio, cargos anteriores, quem indicou, o que defende há anos (é coerente ou muda conforme o governo?) e quem ganha ou perde se a opinião dele vencer. Ex.: Mansueto Almeida é sócio e economista-chefe do BTG, ajudou a criar o teto de gastos e comandou o Tesouro com Temer e Bolsonaro, e o próprio BTG escreve que banco tende a ganhar com juro alto.
  - No vídeo, a ficha vira uma tela curta com cabeça recortada e chip de posicionamento (ex.: "liberal, centro-direita"). A posição muda vídeo a vídeo: no começo quando a pessoa é o centro do vídeo, no final quando a ligação só faz sentido depois da opinião ("lembra que eu falei que ele trabalha em tal lugar? se isso acontecer, o mercado dele ganha assim; se acontecer aquilo, perde").
  - Sincerão, sem rótulo acusatório: avisar de onde a pessoa fala não é descartar o ponto dela. Se trabalha no mercado e mesmo assim não tem viés no tema, dizer isso também. Mesmo tratamento pros dois lados (ex.: André Lara Resende também ganha ficha: ex-banqueiro, hoje próximo do governo atual).
  - Guardar cada ficha no ROTEIRO (tabela "Pessoas no vídeo") pra comparar no futuro se as conclusões de pessoas do mesmo perfil se repetem.
  - Quando existir estudo sobre o viés das fontes (ex.: pesquisa que olhou uma semana de O Globo e Valor num pacote fiscal e achou só fontes do mercado), apresentar o estudo.
- **Legenda falada:** 2 linhas cheias e equilibradas por página (a de baixo mais ou menos do tamanho da de cima, nunca uma palavra sozinha embaixo; regra completa no reel-zona-segura), só a palavra atual na cor tema, conferindo cada quebra de linha.
- **Zona segura:** skill reel-zona-segura.
- **Voz:** grátis no rascunho; ElevenLabs só no final aprovado, 1 geração, narração inteira de uma vez (não cena por cena).
- **Som (skill reel-som), em todo reel e em todo formato, OPC incluso:** fundo baixinho com 2 opções + "sem fundo" na prévia, e efeitos especiais nas animações (selo, queda, máquina, aldeia, porta, cadeado...). Entra na primeira prévia, sem ela pedir.
- **Final com chamada (CTA), em quase todo reel:**
  - **News (Brasil e EUA): frase padrão do CTA (pedido dela, 10/nov/2026, usar sempre igual):**
    > "Pra ajudar a aumentar o engajamento, copia o link, curte, reposta aqui e nos stories, e segue a página pra não perder o próximo."
    - "Copia o link" vem PRIMEIRO e substitui o "salva": copiar o link impulsiona o alcance. Pedir o engajamento de forma direta, pra viralizar.
    - Pode vir antes uma frase do tema dizendo o porquê (ex.: "quanto mais gente souber, mais esclarecimento pode aparecer").
    - Na tela: ícones grandes entrando um por um na palavra falada, nesta ordem: Copia o link, Curte, Reposta (aqui e nos stories), Segue. Sem ícone de "Salva".
    - Essa frase já fecha o vídeo; não precisa repetir "e já segue pra mais conteúdo assim" depois dela.
  - **OPC:** só nos de historinha (reel-3d-historinha, motion, dica). Texto próprio: manda pra alguém que tá querendo fazer uma obra, curte pra ajudar e salva pra ligar pra gente depois. Nos de antes e depois NÃO entra.
  - O design pode variar por formato; o que não muda é a fala pedindo essas ações.
  - **Fecho:** nos News, o fecho é o "segue a página pra não perder o próximo" da frase padrão acima. Nos OPC com CTA, continua fechando com "e já segue pra mais conteúdo assim" (pedido dela, 9/nov/2026).
  - **Quem decidiu:** se o fim disser quem decidiu algo, nunca diluir com "direita e esquerda juntas" quando a maioria era de um lado; dar a proporção real (ex.: "um Senado com quase 80% de direita e centro-direita"). Lição do reel iPhones do Senado, 10/nov/2026.
  - **Quando o tema tem ação cívica (projeto parado, votação, cobrança):** antes do CTA, dizer "mas você pode ajudar: nos comentários tem os e-mails, uma cartinha pronta e o link pra votar". No comentário de participação, listar TODOS os projetos ligados ao tema que estão parados (Senado e Câmara), cada um com uma linha simples e o link da consulta pública do e-Cidadania (www12.senado.leg.br/ecidadania/visualizacaomateria?id=...) ou da enquete da Câmara, sem https e sem dois-pontos. Aproveitar a oportunidade pra pôr o máximo de jeitos de participar; confirmar cada id antes de publicar.
- **REVISÃO VISUAL antes de mostrar a prévia (lição do reel da carreata, 7/nov/2026, ela achou erro em vários cards):**
  - Conferir com a fonte de verdade carregada (Figtree etc.); a fonte reserva do navegador de teste é mais estreita e esconde texto encostando.
  - **Varredura segundo a segundo, não só no fim de cada cena** (9/nov/2026, ela achou texto encostando no meio das cenas): medir a caixa de cada linha de texto visível a cada 1 s e no fim de cada cena, e acusar qualquer linha de um elemento encostando na linha de outro (inclusive rótulo de gráfico, carimbo e legenda) e qualquer texto fora de x 140 a 925. Elemento que se move em 3D (página virando) esconde o que estiver por cima enquanto se move.
  - Cabecinhas: todas recortadas pela cabeça de verdade (sem elipse, sem topo cortado reto), contorno branco seguindo a cabeça, mesmo estilo (cor ou P&B) em todo o vídeo; foto que ela já aprovou não troca sem perguntar.
  - Quebra de linha em TODO card e em TODA página de legenda: nenhuma palavra sozinha ("Rio", "vezes."), nada de hífen partindo palavra ("Ex- / secretário"), nome de pessoa não se parte entre linhas.
  - Texto na tela não repete a legenda no mesmo segundo (ex.: "Preso 2 vezes" enquanto a voz fala isso): trocar por um dado que a fala não diz.
  - Mapa de conexões no padrão da referência dela (foto, nome, cargo, uma linha de status, linha azul = vínculo político, vermelha tracejada = investigação, legenda das linhas); nada cobrindo rosto.
  - Folha com um print cheio de cada cena, olhada uma por uma, antes de mandar o link.
- **MP4 só depois da aprovação dela.** Avisar o tempo de render antes e nunca baixar qualidade ou qps sem perguntar. Começa no passo P (pasta desde o primeiro vídeo), depois o passo 0 (a história) e, assim que existir um roteiro (antes de narração ElevenLabs e antes do MP4), seguir os passos 1 a 3 sem a Priih pedir.

## P. Desde o PRIMEIRO vídeo de referência (antes de qualquer roteiro)
Por que existe: no reel dos juros (nov/2026) ela mandou 16 vídeos ao longo de três dias e dois chats; um vídeo ficou fora da lista de transcrições, o tracker não tinha linha e ela teve de perguntar se nada estava se perdendo. Ela não deve ter que conferir isso.
Assim que chegar o primeiro link de vídeo sobre um tema novo (mesmo que ela só diga "olha esse"), sem esperar roteiro:
1. Criar (ou achar, se já existe) a pasta v<N>_<slug> no lugar do passo 1 (Brasil: News > Brazil > Reels_Shorts). O slug é o tema (ex.: v1_juros-tres-lados).
2. Criar o doc TRANSCRIÇÕES — <pasta> e lançar o vídeo nele na hora, numerado: link, autor, duração, posição sobre o tema (a favor, contra, neutro, e o que acha que vai acontecer), resumo fiel e pontos úteis com o que precisa ser checado. Cada vídeo novo entra embaixo, com o próximo número, no mesmo turno em que chegou. Nunca apagar o que já está lá. Antes de responder, conferir que a numeração não pulou nenhum vídeo que ela mandou.
3. Criar o doc ROTEIRO — <pasta> já com a LISTA DE FEEDBACK DA PRIIH no topo (ver abaixo), mesmo antes de existir roteiro.
4. Abrir uma linha no tracker do nicho (Brasil: planilha "News — Content Control", aba "🇧🇷 Brazil In Production", conta do Composio googlesheets_allyl-rearm), com título, status, link da pasta, links dos docs, quantos vídeos de referência e a coluna Categoria (coluna P, ex.: "Economia e juros") sempre preenchida, nunca em branco. Atualizar o status a cada versão.
5. O vídeo baixado fica em News > Brazil > Captures > resources_IG-<id> (é onde o downloader salva); no TRANSCRIÇÕES vai o link de cada um.

### Lista de feedback (seção fixa no topo do ROTEIRO)
- Todo feedback dela sobre o roteiro ou o preview entra na lista, com data, nas palavras dela resumidas ("não entendi X", "faltou Y", "isso não ficou claro"). Só acrescentar; nunca apagar.
- A dúvida dela é a dúvida do público: cada item vira mudança no vídeo (cena, exemplo, explicação), não só resposta no chat.
- Antes de qualquer versão nova, e sempre que ela mandar vídeo ou ponto novo, reler a lista inteira e conferir que nenhum item resolvido voltou a faltar. Se um chat novo começar, a lista é o primeiro lugar a ler.
- Junto da lista, manter o mapa "o que entrou de cada vídeo" (número do vídeo → onde o ponto dele está no roteiro: fala, tela ou letra miúda). Ponto que ela mandou e não entrou tem que estar marcado com o motivo.


## 0. Escrever a história: skill roteiro-storytelling
**Primeiro o garimpo (seção 0 do roteiro-storytelling, 27/nov/2026):** tabela de cada vídeo de referência, ranking do que mais interessa ao povo, top 5 com ✅/❌ pra ela antes de escrever. Quem assiste não viu os vídeos de referência; toda peça do zero tem estrutura de reação (o que estão falando, depois o que é verdade).

**Assunto fraco não é fim de linha (pergunta dela, 27/nov/2026: "mas ele investiga de novo").** Se o ranking não tem nada que surpreende, antes de largar a peça, pesquisar de novo atrás de um ângulo, nesta ordem:
1. A pergunta que nenhum dos vídeos respondeu (a dúvida que eles deixam no ar).
2. O dado que contradiz os DOIS lados.
3. Quem ganha e quem perde com isso (dinheiro, cargo, voto).
4. O que mudou desde a última vez que o assunto bombou (nova votação, novo número, promessa não cumprida).
5. O efeito no bolso ou na vida de quem assiste, com um caso concreto.
Mostrar a ela os ângulos achados (no máximo 3, uma linha cada). Só sugerir largar se nem assim tiver virada, e dizer por quê.

Todas as regras de como a história é escrita (duas passadas, falar com quem discorda, estrutura de retenção, peso e não empate, conexões, cada frase com imagem, cortes, checagem da batida) moram só no skill **roteiro-storytelling**. Carregar ele aqui e seguir. Não copiar essas regras pra cá nem pros skills de formato: muda lá, vale pra todos. Em reel político ou de notícia, depois do roteiro rodar o skill **auditoria-dissonancia** e gravar o resultado no fim do ROTEIRO.

## 0-antigo (substituído pelo roteiro-storytelling; não seguir esta parte)
Por que existe: quase todas as regras dos skills e das preferências dizem O QUE incluir ou COMO fica na tela (números concretos, os dois lados, de quem é a responsabilidade, chips, letra miúda). Quando tudo isso entra junto na hora de escrever a fala, o roteiro vira uma lista de fatos, um por frase, e soa robótico. Foi o que aconteceu na v1 do reel das bets (nov/2026): a Priih achou frases soltas, sem conexão. As regras continuam valendo; elas só entram depois que a história existe.

**Passada 1, só a história** (sem pensar em tela, cor ou chip):
- Antes de escrever, 3 linhas no topo do ROTEIRO: a pergunta que o vídeo responde; a virada (o que o público acha x o que é de verdade); a frase final, que volta ao começo.
- Escrever como a Priih contaria pra uma amiga num áudio: frases corridas, de tamanhos diferentes, primeira pessoa quando couber ("fui conferir"), uma pergunta de vez em quando no meio da conversa.
- Um fio só. Cada bloco termina abrindo o próximo ("só que", "mas aí", "e se...?", "fui conferir"). Se dá pra trocar dois blocos de lugar sem perder nada, falta ligação.
- Uma pessoa, um caso ou uma cena concreta antes do número. O número vem pra provar o que a cena mostrou.
- Uma ideia por cena, em corrente de causa e efeito (isso levou àquilo, que levou àquilo). Se a cena precisa de duas imagens diferentes, são duas cenas.
- Número grande vai na tela; a fala diz o que ele significa ("mais alto que um prédio de 50 andares"). Se precisar falar o número, arredondado ("cerca de 60 mil").
- Quando ajudar a explicar, uma metáfora com objeto do mundo real (cofre, balança, régua, corda de área VIP) em vez de efeito de ficção científica. Ela pode voltar e mudar de estado ao longo do vídeo e conviver com outras imagens; não forçar quando gráfico, mapa ou clipe original explicam melhor.
- Pessoas não entram uma por uma em fila: agrupar numa colagem ou num mapa ligado ao argumento.

**Estrutura de retenção (base dela, 4/nov/2026; é base, não fôrma: quem escreve tem liberdade dentro dela).**
- **0 a 3 s, gancho:** a frase e a imagem que seguram o dedo. A capa usa o mesmo gancho (ou um irmão dele), pra quem vem pelo perfil e pra quem vem pelo feed.
- **3 a 10 s, a promessa:** dizer o que a pessoa vai levar se ficar ("vou te mostrar X, Y e, no fim, a resposta de Z") e já entregar a primeira informação de verdade. Abertura inteira com no máximo uns 10 s; nunca 15 s de introdução, porque perto dos 10 s quem não recebeu nada rola.
- **A cada uns 15 s, um ponto de checagem:** reler a frase que está tocando ali e perguntar "isso faz a pessoa querer ficar?". Se não, reescrever pra abrir uma pergunta, mostrar um dado novo ou adiantar o que vem.
- **No meio, uma recompensa parcial:** algo que já vale o vídeo (um dado que surpreende, uma revelação), pra quem saiu ali ir embora levando algo.
- **Pouco antes do fim, a recompensa geral:** a resposta prometida, a conclusão dita em voz alta e o guia de gravidade (ver "Peso, não empate").
- **Fim:** pedido curto pra seguir ("segue pra mais vídeos assim"), mais a pergunta pra comentar quando o skill do formato pedir.
- Tudo isso conversa com a regra do primeiro minuto e com o banner de 0:50: a recompensa principal (ou a pergunta aberta que faz tocar) cai antes de 1:00.
- O que é dito puxa o que aparece: cada imagem, chip ou gráfico entra na palavra que o cita (regra dos skills de formato), e a mistura de conversa com uma pergunta de vez em quando continua valendo.

**Peso, não empate (regra dela, 4/nov/2026).** Colocar os dois lados no mesmo nível quando um pesa mais também é desinformação, e o outro lado vai explorar esse desequilíbrio. Então:
- Quando as provas pesam mais pra um lado, dizer isso com todas as letras. Mostrar o outro lado com o peso que ele tem, não com o mesmo tamanho.
- Risco se explica pela chance e pela gravidade: o que pode dar certo, o que pode dar errado, quão provável é cada coisa (com fonte) e se o estrago tem volta. Dano que não se recupera (floresta derrubada, vida, dinheiro perdido de família) pesa mais e não pode ser minimizado só porque também pode dar certo. Exemplos dela: Amazônia, liberação das bets.
- Sempre fato: possibilidade é dita como possibilidade ("pode", "o risco é"), nunca como certeza. Quando não existe base pra dizer qual lado pesa mais, dizer que não dá pra saber, sem inventar empate nem vencedor.
- Dar ao público um guia de gravidade: no fim, deixar claro o tamanho do problema e por que ele importa.
- Vale também para o teste de sensibilidade do quem-tem-culpa: regra alternativa só conta se for tão defensável quanto a principal; não é pretexto para empatar o ranking.

**Cada frase tem imagem (regra dela, 5/nov/2026).** O ROTEIRO é escrito como tabela narração | o que aparece. Toda frase falada tem uma imagem ou animação que mostra o que está sendo dito (diagrama que se monta, gráfico que cresce, mapa com setas, objeto que muda de estado, cabeça recortada com chip). Não vale só texto na tela, nem imagem pequena tipo emoji. Pode haver telas mais paradas, mas com algo se mexendo. Referência dela: o reel do @economaticonerd sobre o Lara Resende (quadro escuro com grade, capítulos "FOLHA 1, 2...", cada frase acrescenta um desenho e o diagrama vai crescendo).

**Encurtar sem cortar o que importa (regra dela, 5/nov/2026).** O limite de tempo é alvo, não guilhotina: passar um pouco (uns 10 a 15%) é melhor que perder frase importante, porque o áudio ainda pode ser acelerado. Antes de cortar, reler a lista de feedback e o mapa "o que entrou de cada vídeo": não cortar frase que resolve um feedback, um exemplo do dia a dia que ela pediu, nem um ponto de vídeo que ela mandou. Primeiro mover detalhe pra tela ou letra miúda. No ROTEIRO, marcar "se precisar encurtar" com o que pode sair e dizer isso pra ela.

**Juntar o melhor dos vídeos de referência.** Quando ela manda vários vídeos sobre o tema, o nosso tem que ser o melhor de todos: antes de escrever, comparar o nosso storytelling com o deles (quem explica melhor, qual exemplo funciona, qual visual prende) e registrar essa comparação no ROTEIRO.

**Conexões entre blocos (aprendido do reel do Investland sobre Selic e déficit, 5/nov/2026).** O que faz a pessoa ir de um ponto pro outro sem sentir que é lista:
- Cada bloco abre respondendo a objeção que o bloco anterior provoca na cabeça de quem assiste ("se você acha que comparar com o mundo não vale, vamos comparar o Brasil com ele mesmo"). Antes de escrever a transição, perguntar: o que alguém do outro lado diria agora? A próxima frase responde isso.
- Par de extremos concretos no lugar de média: dois casos lado a lado que quebram a ideia (China com déficit grande e juro de 3% x Noruega com superávit e juro maior).
- Ensinar a ferramenta antes de usar (o que é correlação, de -1 a +1), com um exemplo bobo do dia a dia, e só então mostrar o resultado.
- Antecipar o comentário de quem discorda e mostrar por que ele não derruba o ponto (ou, se derruba em parte, dizer isso: "Peso, não empate").
- Abrir com o mito dito como afirmação e "vamos ver o que os números dizem"; fechar puxando o próximo vídeo quando houver série.

**Rosto + desenho (pedido dela, 5/nov/2026).** Fala de rosto soa mais natural; ela quer a mistura. Quando o formato tiver apresentador (clipe curto dela com troca de rosto, ou clipe de quem está sendo citado), o rosto entra nas viradas, nas perguntas e nas conclusões; o desenho/gráfico animado entra nos dados. Sem apresentador, a voz segue o mesmo ritmo e as viradas ganham a cabeça recortada de quem fala ou é citado. Marcar no ROTEIRO, cena por cena, se é "rosto" ou "desenho".

**Passada 2, as regras:** aplicar o skill de reel de origem, as preferências e as regras políticas. Fato que não cabe no fio vai pra tela ou pra letra miúda ("sementinha"), não pra fala. Quando ela mandar pontos novos, encaixar aqui sem quebrar o fio; se um ponto que ela pediu não couber na fala, ele vai pra tela e eu aviso onde ficou.

**Checagem da batida** (com os tempos por palavra da voz grátis), antes de mostrar pra ela:
- Trecho de mais de 5 s sem nada concreto (nome, número, imagem que dá pra ver): reescrever.
- 3 ou mais frases abstratas seguidas, ou várias frases do mesmo tamanho em fila (é isso que soa robô): reescrever.
- Os primeiros 10 s já ensinam algo do tema e dizem o que a pessoa vai levar? A abertura termina antes de uns 10 s? O fim retoma a imagem ou a frase do começo?
- Marcar no ROTEIRO os pontos de checagem (a cada uns 15 s), a recompensa parcial e a recompensa geral, com o tempo de cada um.
- Teste rápido: se cabe "e aí" entre as frases, é história; se cabe marcador de lista, é lista.
- Conferência do argumento: resumir cada cena em 3 coisas: a pergunta que ela resolve, a prova que mostra e o motivo da próxima cena existir. A ligação tem que ser de lógica; pôr "mas aí" ou "e então" não transforma lista em história. Só dizer que uma coisa causou outra quando houver prova; se for só sequência no tempo ou associação, dizer isso.
- Para a voz: cada fala começa e termina em palavra cheia e não tem só 3 palavras (sai instável). Depois de gerar, transcrever cada fala de volta e comparar com o texto; refazer só as que não baterem (na voz grátis à vontade; no ElevenLabs, avisar antes, porque cada take custa).

## S. STORYBOARD + SHOTLIST antes de montar (passo obrigatório, nunca pular; regra dela 02/12/2026)
Por que existe: ela percebeu que às vezes eu pulo o planejamento e vou direto pro HTML. Referências: R3 (storyboard primeiro, Chanyoung Ryu) e R7 (shotlist) na pasta Marketing > 🎬 Recursos de Edição (biblioteca) > _referencias_reels. Vale pra TODO reel, de qualquer skill de formato, News, OPC e UGC, mesmo quando não tem gravação de câmera: o vídeo é construído em cima dessa tabela.

**Quando:** depois do roteiro (passo 0) e ANTES de qualquer prévia, HTML, voz final ou render. Sem storyboard salvo no Drive, a prévia não começa.

**Onde:** doc `STORYBOARD — <pasta>` dentro da pasta da peça (mesma pasta do ROTEIRO), link no topo do ROTEIRO e no tracker. Versões novas entram embaixo (v1, v2...), nunca apagar.

**A tabela (uma linha por frase falada ou batida):**
| # | Tempo (início–fim, estimado) | Fala exata | O que aparece na tela (fundo, imagem, texto, pessoa) | Efeito / animação (o que entra e em qual palavra) | Ferramenta (HTML/Playwright, Edits, Remotion, ffmpeg, foto da obra, 3D...) | Som (música, SFX, corte no beat) | Recurso (arquivo no Drive ou "falta") |
- Tempo estimado pela voz grátis (palavras por segundo da voz escolhida) ou, se houver música, pelas batidas (marcar "beat N").
- Coluna "O que aparece" nunca só com texto: tem que dizer a imagem.
- Coluna "Recurso": tudo que falta vira a SHOTLIST.

**SHOTLIST (logo abaixo do storyboard):** lista do que precisa existir antes de montar: fotos/vídeos a gravar ou pedir (com ângulo e duração), recortes de rosto, prints de fonte, gráficos a gerar, música escolhida (nome + link da página do áudio no Instagram/Edits), SFX. Cada item com status: tenho / falta / pedir pra Priih / gerar.

**Checagem antes de seguir (eu faço sozinho):**
1. Nenhuma linha com tela parada > ~3 s.
2. Cada item que a voz cita tem algo entrando na palavra (mapa de batidas).
3. Os primeiros 10 s ensinam algo do tema.
4. Duração total bate com o alvo (1 min quando der).
5. Itens da shotlist marcados "falta" estão resolvidos ou têm substituto.

**Como mostrar pra ela:** ela é visual e não lê tabela longa. A tabela fica no Drive (pra Claude e ChatGPT seguirem); pra ela vai a folha de quadros (rascunho rápido de cada linha em miniatura) ou direto a primeira prévia. Ela não precisa aprovar a tabela pra eu seguir; se ela mandar feedback, a tabela muda antes da prévia.

**Auditoria do ChatGPT:** o prompt de auditoria passa a incluir o link do STORYBOARD e pede pra conferir se a prévia seguiu a tabela (linha por linha) e se o tempo estimado bateu.

**Quando o vídeo final sair:** atualizar o STORYBOARD com os tempos reais (planejado x final), como no ROTEIRO.

## 1. Pasta do conteúdo no Drive (a mesma onde vai o vídeo final)
- Brasil (News Brasil): Shared drive News > Brazil > Reels_Shorts (folder ID 1IY4TJyv9Dk1qJPdhskyn4flj1g1jp0Kl).
- EUA: Shared drive News > pasta dos EUA > Reels (procurar o ID no Drive; nunca inventar).
- OPC: Shared drive Marketing / Oak Park Construction, na pasta da série (procurar o ID; nunca inventar).
- Nome da pasta: v<N>_<slug> (slug só do tema, ex.: v1_juros-tres-lados). Antes de criar, listar a pasta-mãe: se já existe pasta do mesmo tema, usar ela; se for refação, v2. Conferir que o nome bate com o que o vídeo vai ser.
- Nunca deixar em My Drive como destino final.

## 2. Documentos dentro da pasta
1. ROTEIRO — <pasta>: **LISTA DE FEEDBACK DA PRIIH no topo** (e o mapa "o que entrou de cada vídeo"); o que é o vídeo e o objetivo; **as 3 linhas do fio (pergunta, virada, frase final)**; **prazo de validade (AGORA / SEMANAS / PERENE, ver skill postar-agendar)**; roteiro completo da narração em tabela narração | o que aparece (animação de cada frase); versões antigas ficam embaixo como histórico, nunca apagadas; **seção GANCHOS ALTERNATIVOS** (ver abaixo); perguntas e respostas finais se houver; cenas e imagens planejadas (o que aparece na tela, rostos e chips, gráficos); texto que aparece na tela; fontes com link; seção NOTAS no fim (cada revisão vira um bloco novo "NOTE — AAAA-MM-DD", sem apagar as anteriores).
2. STORYBOARD — <pasta>: tabela da seção S (tempo, fala, tela, efeito, ferramenta, som, recurso) + SHOTLIST. Obrigatório antes da primeira prévia.
3. TRANSCRIÇÕES — <pasta>: transcrição de cada vídeo de referência (link, autor, duração, resumo fiel e fala limpa) e os comentários úteis (sem nome de quem comentou). Avisar quando a transcrição é automática.
- Imagens/recortes do vídeo vão em resources/ dentro da pasta quando existirem.
- Quando o MP4 final sair, atualizar o ROTEIRO com a fala que foi realmente usada, os tempos reais, qual áudio entrou e os arquivos finais. O planejamento anterior fica como histórico (o roteiro planejado e o vídeo final costumam divergir).

### Ganchos alternativos (para trial reels)
Escrever, além do gancho principal, 2 a 3 aberturas alternativas (primeiros 3 a 5 s: fala + texto na tela + visual), cada uma de um tipo diferente, todas levando ao MESMO corpo do vídeo sem mudar nada depois da abertura:
- Afirmação do outro lado (a que mais funciona na página política: a frase como o outro lado escreveria, nunca pergunta que entrega o desmentido)
- Dado/número que surpreende
- Aversão à perda ("isso tá saindo do seu bolso sem você perceber")
- Identificação ("se você acha que…, olha isso")
- Curiosidade ("tem uma coisa nessa história que quase ninguém comenta")
- Contradição ("Água de chuva é doce. Então de onde vem o sal do mar?")
- Consequência, levando a sério um "e se" ("E se o pedido fosse atendido?")
Todas seguem as regras de sempre: ensinar algo já nos primeiros 10 s, nada de palavra que derruba alcance, "governo atual" + 🦑, sem @ de ninguém. Gancho específico (nome, número, lugar) ganha de gancho genérico. As alternativas só viram vídeo depois que a versão principal for aprovada, e só a cena de abertura é renderizada de novo. Como cada trial também muda capa, legenda e 1º comentário (pro Instagram não tratar como repetido), o teste mede o pacote de abertura inteiro, não só a frase falada: registrar assim no Trial Reels Log.

Como criar pela nuvem (Composio):
- Pasta: GOOGLEDRIVE_CREATE_FOLDER {name, parent_id}, account "priscila".
- Doc: GOOGLEDOCS_CREATE_DOCUMENT_MARKDOWN {title, markdown_text} e depois GOOGLEDRIVE_MOVE_FILE {file_id, add_parents: <pasta>, remove_parents: "root", supportsAllDrives: true}, account "priscila".
- Atualizar: GOOGLEDOCS_UPDATE_DOCUMENT_MARKDOWN {id, markdown}.
- Conferir lendo o doc (read_file_content) que o conteúdo está lá e que o pai é a pasta certa. Nunca usar create_file do MCP com conteúdo (cria arquivo vazio).

## 3. Resposta pra Priih: prompt pronto pra copiar
**Uma auditoria só, completa (pedido dela, 14/nov/2026).** Quando ela manda pro ChatGPT, a peça já está quase pronta: o prompt pede TUDO de uma vez (fatos, história, fala, visual, animação, regras), pra não precisar de segunda rodada. Não mandar só fatos.

Não mandar arquivo pra ela abrir e copiar. A resposta traz um bloco de texto único, pronto pra colar no ChatGPT, com:
- caminho (ex.: News > Brazil > Reels_Shorts > v1_juros-tres-lados) e os links https da pasta e de cada doc;
- **o pedido puro dela**: as mensagens dela sobre a peça, nas palavras dela (resumidas só se muito longas, sem reinterpretar), pra o ChatGPT julgar se o Claude entendeu certo o que ela pediu;
- **as regras que valiam**: os trechos das skills usadas (formato, coolonização/estilo, zona segura, escrita-humana, storytelling, regras visuais da memória), colados no prompt em resumo de bullets, mais onde estão os templates/referências de arte (pasta do Drive, link da prévia do estilo) e qual tipo de arte devia ter sido criado;
- **o link da prévia** (artifact) E, SEMPRE junto, uma folha de prints (pedido dela, 14/nov/2026: o ChatGPT não abre a prévia, pede login). A folha é um JPG único com um print de cada cena/batida no momento cheio (tudo já na tela, recados DESLIGADOS), em grade de 5 colunas, com etiqueta "Cena N.M" no canto de cada print, SALVA NA PASTA DA PEÇA NO DRIVE como folha_cenas_vN.jpg (pedido dela, 23/nov/2026: ela não quer ficar baixando e colando imagem de um lado pro outro). A cada versão nova, gerar a folha de novo e salvar ao lado, sem apagar a anterior. O prompt traz o link direto da folha no Drive e diz: "Abra a folha com uma tela de cada cena (Cena N.M) neste link e use ela para a parte visual: <link>". Mandar a folha TAMBÉM no chat (SendUserFile), porque ela gosta de olhar e já dar feedback na hora; mas a folha no chat é pra ela ver, nunca pra ela copiar e colar no ChatGPT: o prompt sempre aponta pro link do Drive. Se o upload pro Drive falhar, dizer que falhou.
- o pedido de auditoria:
  0. NÃO EDITE o que já existe. Não apague, não reescreva e não substitua nada no ROTEIRO, nas TRANSCRIÇÕES, no tracker ou em outro arquivo. Salve a sua auditoria (e a sua versão do roteiro, se fizer uma) num Google Doc SEPARADO chamado "AUDITORIA CHATGPT · <assunto> · <AAAA-MM-DD HHhMM>" (data e hora em que você terminou), na MESMA pasta do projeto, junto do ROTEIRO, nunca numa pasta separada de auditorias (o Claude vai buscar lá sozinho). Antes de auditar, abra a pasta inteira do projeto (todos os docs, storytelling, notas, folha de cenas) e, se existir, o mapa do tema na pasta acima (ex.: "00 · LEIA PRIMEIRO") e os roteiros irmãos do mesmo assunto: use isso pra trazer ideias e conexões, não só pra checar o ROTEIRO. Se não conseguir salvar no Drive, diga isso na primeira linha da resposta. Nunca diga que salvou algo que não salvou.
  1. Leia o ROTEIRO, o STORYBOARD e as TRANSCRIÇÕES nos links. Confira se a prévia seguiu o STORYBOARD linha por linha (tela, efeito, tempo) e se algum item da SHOTLIST ficou faltando.
  2. Cheque só FATOS (números, datas, quem disse o quê, lado político de cada pessoa) e diga SÓ o que está errado, impreciso ou fora de contexto, com a frase, o certo e a fonte com link. Não procure argumentos pra defender nenhum lado, não acrescente ressalvas desnecessárias.
  3. Pesquise sozinho primeiro; depois confira as fontes do roteiro sem se limitar a elas. Não recuse por falta de número exato: dê a melhor estimativa e de onde vem.
  4. Storytelling: tem um fio só? Cada bloco puxa o próximo, ou dá pra trocar blocos de lugar? Aponte onde vira lista de fatos e reescreva esse trecho como conversa. O fim volta ao começo?
  5. Dê sugestões de: fluxo (os primeiros 10 s ensinam algo? o mais importante está no primeiro minuto?), tom de conversa (soa falado ou robótico?), facilidade (um adolescente, uma avó e alguém que não entende de política entendem?), e equilíbrio entre mostrar expertise (termo técnico certo, número com fonte) e explicar de forma simples logo em seguida.
  6. Aponte qualquer palavra que possa derrubar o alcance no Instagram.
  6a. Para cada pessoa ou veículo que dá opinião no roteiro (economista, analista, jornal), confira a ficha: onde trabalha, cargos, quem ganha ou perde com a opinião dele. Aponte se falta ficha, se está errada, ou se a conclusão dele combina com o interesse de onde ele trabalha e o roteiro não avisa. Aponte também se o roteiro foi injusto com a pessoa.
  6b. Não proponha empate artificial: se as provas pesam mais pra um lado, o roteiro deve dizer isso. Não peça para suavizar um risco grave e irreversível só porque também existe a chance de dar certo; aponte apenas se a chance ou a gravidade estiverem exageradas em relação às fontes.
  6c. Caça ao "você não sabe como isso funciona" (pedido dela, 12/nov/2026): leia cada frase falada e cada texto na tela como um especialista do outro lado que quer desmoralizar o vídeo. Aponte toda frase que daria munição pra comentários do tipo "quem fez esse vídeo não entende de [tema], por isso falou isso": termo técnico usado errado ou trocado (ex.: urgência x aprovação, texto-base x destaques, PEC x PLP, corte x adiamento, imposto x desconto de imposto), etapa do processo dita fora de ordem ou como já decidida, simplificação que vira erro, número sem a unidade ou o período certo, comparação entre coisas que não se comparam, e conclusão maior do que a prova. Para cada uma: a frase, o comentário que ela provocaria, por que o comentário teria razão (ou não) e a troca exata, curta e no mesmo tom.
  7. Diga qual dos ganchos (principal e alternativos) prende mais e por quê, e se algum promete algo que o corpo do vídeo não entrega.
  8. Leia a seção AUDITORIA DE DISSONÂNCIA no fim do ROTEIRO (quando existir): diga se alguma objeção está certa, se falta alguma comum e se as respostas estão corretas.
  9. Pedido x entrega: compare o pedido puro dela com o que foi feito. O Claude interpretou certo? Faltou algo que ela pediu? Entrou algo que ela não pediu ou que mudou o sentido?
  10. Regras: confira, card por card ou cena por cena, se a peça seguiu as regras coladas acima (estilo/template, cores, zona segura, quebra de linha, tamanhos mínimos, escrita sem cara de IA, capa de carrossel com tudo no quadro 0 etc.). Liste o que fugiu e a correção.
  11. Visual e animação: olhando a prévia, sugira animações que faltam (ícone entrando na palavra falada, número contando, brilho/shake no que importa, gráfico), cenas paradas demais e imagem fraca pro que a fala diz. Seja concreto: cena, o que entra, quando.
  12. Teste da avó: leia cada tela e cada frase como uma avó que não entende de política. Ela consegue ler a tempo? Entende? Onde ela travaria e qual a frase mais simples? O que está faltando pra ela entender?
  13. Garimpo: abra as TRANSCRIÇÕES e a seção Garimpo do ROTEIRO. O roteiro usou os pontos MAIS INTERESSANTES de cada vídeo de referência ou só os que encaixavam numa história já decidida? Liste o melhor ponto de cada vídeo que ficou de fora e diga se devia entrar (e no lugar de quê).
  14. Quem assiste não viu os vídeos de referência: alguma frase supõe que a pessoa conhece o criador, o vídeo ou a discussão? O vídeo mostra primeiro o que estão falando por aí (a afirmação, com rosto, nome e partido) e depois o que é verdade? Reescreva onde faltar.
  15. O assunto prende? A verdade surpreende quem assiste? Se não, pesquise e proponha até 3 ângulos melhores (pergunta que ninguém respondeu, dado que contradiz os dois lados, quem ganha e quem perde, o que mudou, efeito no bolso com caso concreto). Só diga "largar" se nem assim tiver virada.
  16. Fala x gráfico: algum gráfico, número ou imagem mostra coisa diferente do que a fala diz (ex.: a fala diz "caiu igual nos dois governos" e o gráfico não mostra isso)? Isso parece mentira; diga qual trocar.
  17. Pesquisou o porquê? Algum fato entrou só com a confirmação, sem o motivo (ex.: "votaram contra", mas por quê)? Diga o motivo que falta e se ele muda a leitura.
  18. Sementinhas e termos: toda cena tem uma sementinha (fato curto que faz pensar, sem acusar) ou motivo pra não ter? Todo termo técnico ou lei citada tem a explicação simples logo depois?
  Formato de cada achado (itens 2 a 19, sugestão do ChatGPT, 27/nov/2026): cena ou trecho, evidência, gravidade (alta, média, baixa) e a correção concreta. Se faltar material pra conferir, marque "não verificável"; nunca invente.
  19. Melhorar as skills (pedido dela, 27/nov/2026): olhando os erros que você achou, diga quais vieram de uma REGRA QUE FALTA ou de uma REGRA MAL ESCRITA nas skills coladas acima (e não de descuido nesta peça). Para cada uma: o erro, a skill e a seção, e a regra nova ou a troca exata, em 1 ou 2 linhas. Separe do que foi só descuido nesta peça, que não precisa virar regra. No máximo 5.
- Depois do bloco, uma linha dizendo o que mudou desde a última versão, se houver.
- E uma linha final: "Quando mandar pro ChatGPT, me avisa ('já mandei') que eu busco a resposta na pasta sozinha."

### Opção: roteiro às cegas do ChatGPT (ideia dela, 28/11/2026)
Sempre oferecer, junto do prompt de auditoria, um segundo prompt opcional: o ChatGPT lê só a pasta `resources/` e o TRANSCRIÇÕES (sem abrir ROTEIRO, NOTEs nem auditorias) e escreve o roteiro dele do zero, como se fosse criar a peça pela primeira vez. Salva como "ROTEIRO CEGO CHATGPT · <assunto> · <AAAA-MM-DD HHhMM>" na mesma pasta. Depois eu comparo os dois (gancho, ordem, o que ele usou e eu não, tempo) e trago a ela só o que for mais forte, sem trocar nada sozinho.

### Buscar a auditoria sozinha (pedido dela, 23/nov/2026)
Assim que ela disser que mandou o prompt pro ChatGPT ("já mandei pro ChatGPT", "mandei", "tá no ChatGPT"), no MESMO turno agendar com send_later uma checagem em 5 minutos da pasta da peça, procurando o doc "AUDITORIA CHATGPT · <assunto> · <data hora>" (aceitar também o formato antigo "· vN" e, por garantia, um título "VERSÃO CHATGPT" no fim do ROTEIRO). Se não estiver na pasta da peça, procurar no Drive pelo título (inclusive em pastas de auditoria) e, achando, MOVER o doc pra pasta da peça antes de ler. Achou: ler, seguir o passo de comparação abaixo, aplicar o que vale como versão nova (a anterior fica intacta), registrar NOTE no ROTEIRO e mandar pra ela em até 6 linhas com o link da prévia. Não achou: reagendar a cada 5 minutos, NO MÁXIMO 3 conferências no total (pedido dela 24/11: não dá pra ficar conferindo infinito, talvez ela nunca veja o chat de novo). Antes de agendar, olhar list_triggers e não duplicar conferência da mesma peça. Na 3ª sem auditoria: parar, seguir com o que dá sem ela, anotar "pendente: auditoria do ChatGPT" na planilha da peça e avisar em 2 linhas, com o prompt pronto de novo pra ela mandar se quiser. Ela nunca precisa copiar a resposta do ChatGPT de volta pro chat: ela perde chats, fica sem responder e gasta token tentando de novo.

Quando a auditoria chegar (achada na pasta ou trazida por ela), conferir no Drive se o ROTEIRO acima de "VERSÃO CHATGPT" continua igual ao que eu gravei (revisão e conteúdo). Se o ChatGPT mexeu na nossa parte, restaurar a nossa versão e mover a dele pra baixo do título "VERSÃO CHATGPT"; se ele disse que salvou e não salvou, avisar. A versão dele é sugestão: eu comparo e decido o que entra na nossa, registrando numa NOTE. Regra criada em 7/nov/2026, quando o ChatGPT respondeu "salvei a v2 no documento original" sem ela ter pedido (e não tinha salvado).

A auditoria vale como independente porque é outro modelo (ChatGPT) que pesquisa sozinho antes de ver a nossa conclusão. Revisão feita por mim mesmo, já sabendo a conclusão, é revisão interna e deve ser chamada assim.

**Feedback pras skills, sem ela pedir (27/nov/2026):** a cada auditoria que volta, juntar o item 19 da minha leitura e o do ChatGPT e mandar a ela no fim da resposta, em até 3 linhas começando com "Pra skill:". Se ela aprovar, propor a mudança da skill no card. Erro que aparece em 2 peças diferentes vira sugestão de regra mesmo que o ChatGPT não aponte.

Quando a auditoria voltar, ANTES de abrir a do ChatGPT, fazer e anotar a própria leitura do storytelling (onde vira lista, onde a ponte entre blocos é fraca, cena com ideia demais, se a promessa e o fim respondem o gancho, se há recompensa geral) e passar eu mesmo pelos itens 13 a 19 (garimpo, quem não viu os vídeos, assunto, fala x gráfico, porquê, sementinhas, melhorias pras skills); só depois ler a auditoria e comparar. Pedido dela (5/nov/2026): o storytelling é o principal problema, e seguir o ChatGPT não é obrigação. Depois, revisar com senso crítico (o ChatGPT às vezes defende político sem informação completa, aceita artigo falso ou repetido como verdade e põe ressalva desnecessária), atualizar o ROTEIRO e registrar uma NOTE nova.

## 4. Na hora de postar
Quando ela disser "renderiza", "pode renderizar" ou "vamos renderizar", seguir o skill **reel-renderizar** (checagem final, render rápido, conferência quadro a quadro, pacote de comentários, collabs e marcações, Metricool), sem pesquisar outro caminho de render.

Quando ela disser "posta", "agenda" ou "vamos postar", seguir o skill **postar-agendar** (prazo de validade, trials com os ganchos alternativos, horário, sugestão de repost no Google Calendar), junto com as regras de marca do skill de reel de origem.

## 5. Antes de entregar o MP4 (vale para todos os reels)
- Voz: transcrever de volta o áudio gerado e comparar com o roteiro aprovado (nomes, números, negativas, primeira e última palavra de cada fala). Os tempos que o sintetizador devolve não provam que ele falou certo. Na voz grátis, refazer à vontade. Na voz paga, essa conferência não autoriza gerar de novo: dizer qual trecho e qual defeito e esperar o ok dela (continua 1 take).
- Som: se um barulho incômodo continuar depois de uma correção, medir voz, música e efeitos separados antes de trocar outra coisa. Testar trocas de cena sem "whoosh" e ouvir no alto-falante do celular.
- Arquivo: entregar duas versões, uma pra postar e uma leve (menos de 30 MB) pra conferir no celular. Decodificar as duas inteiras (ffmpeg -v error -i arquivo -f null -) e exigir zero erros, além de conferir duração, emendas, sincronia, resolução e se é o áudio da versão aprovada. Zero erros não substitui olhar e ouvir.