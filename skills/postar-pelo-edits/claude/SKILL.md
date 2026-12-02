---
name: postar-pelo-edits
description: Postar, agendar e pôr música trending num reel pelo Edits no Mac (MCP do Edits ou cliques gravados). Use quando a Priih disser "vou postar com o Edits", "posta pelo Edits", "música trending", "edita no beat".
---

> Esta skill existe em 3 lugares (Mac, Drive "Tools, Skills & Flows > Skills > Skills de Reels e Carrosséis > Postar pelo Edits", GitHub priihigashi/oak-park-ai-hub skills/postar-pelo-edits/claude/). Toda mudança vai nos 3 e ganha linha no Skills Tracker.

# Postar pelo Edits (Mac) · EM PROGRESSO / LEARNING MODE

Status: criada em 02/12/2026 sem teste ao vivo (o Mac estava desconectado). O CAMINHO DE CLIQUES abaixo está vazio de propósito: na primeira vez que rodar com o Mac ligado, eu preencho cada passo com o que vi na tela, com print, e marco [CONFIRMADO dd/mm]. Passo não confirmado = descobrir na hora e gravar aqui antes de terminar.

## O que é o Edits no Mac (pesquisado 02/12/2026)
- App gratuito do Instagram, lançado pro Mac em 05/11/2026; precisa de Mac com Apple silicon e conta do Instagram. Não tem versão Windows.
- Tem linha do tempo com várias trilhas, keyframes, forma de onda do áudio e painel Beats (marca as batidas da música), cor (rodas, curvas, LUT), exporta 4K sem marca d'água e PUBLICA direto no Instagram.
- **Tem MCP pra agentes de IA**: o Instagram diz que expôs as ferramentas do editor por MCP. Isso é melhor que clicar: se o MCP conectar no Claude do Mac, eu monto o corte, ponho música e títulos chamando as ferramentas direto, sem tomar o mouse dela.
- Estilos de texto e áudios salvos no celular aparecem no Mac (mesma conta).
- Agendar pelo Edits do Mac: NÃO CONFIRMADO. Testar na primeira vez. Se não tiver, agendar pelo app/site do Instagram (tem agendamento nativo) ou Metricool.

## Ordem de tentativa (sempre nesta ordem)
1. **MCP do Edits** (primeira vez: achar nas configurações do Edits como ligar o MCP, conectar no app Claude do Mac, gravar aqui o caminho e o nome das ferramentas).
2. **Computer use no segundo monitor (BenQ)**: abrir o Edits e arrastar a janela pro BenQ antes de começar, pra não atrapalhar o monitor principal dela. Seguir o CAMINHO DE CLIQUES gravado.
3. Se nada funcionar: deixar o vídeo pronto no Drive, dizer em 1 linha o que travou e seguir pelo postar-agendar (Metricool).
Nunca usar o Safari dela pra isso (computer use não clica em navegador).

## Música trending (opção A dela, recomendada)
1. ANTES de editar: abrir o Edits/Instagram e olhar os áudios em alta (aba de inspiração/áudio com a setinha de "em alta"; Painel profissional > Áudios em alta). Anotar nome, artista e link da página do áudio. Sem gastar nada.
2. Escolher pela peça: UGC e OPC primeiro (News Brasil quase sempre vai com voz; música só de fundo baixinho, regra reel-som).
3. Batidas: se o MCP do Edits der as marcas do painel Beats, usar elas. Se não, pegar o mesmo trecho da música no YouTube SÓ como guia de tempo (nunca no vídeo final), detectar as batidas localmente (librosa) e anotar os tempos no STORYBOARD (coluna Som: "beat N").
4. Montar o vídeo com os cortes nas batidas (HTML/Playwright como sempre).
5. No Edits: importar o vídeo, adicionar a música pelo próprio Edits (assim o reel fica ligado à página do áudio e entra na trend), alinhar no início do trecho, zerar o volume do áudio guia. Conferir 3 batidas no ouvido.
Por que A e não B/C: B escolhe música que talvez nem esteja em alta; C obriga reeditar dentro do Edits (o mais longo). A usa o dado do próprio Instagram e eu só alinho no fim.

## Títulos e estilos que ela gosta
- Quando ela apontar um estilo de título no Edits: salvar como estilo no Edits (fica na conta) E recriar no nosso HTML, guardando em Marketing > 🎬 Recursos de Edição (biblioteca) > 02_Titulos-Tipografia (clip + JSON + prompt). Anotar aqui o nome do estilo salvo.

## Postar / agendar
- Antes: legenda e 1º comentário prontos (regras do postar-agendar: CTA também no 1º comentário, emojis no início da linha, sem travessão).
- Collabs e marcações: conferir cada @.
- Depois de postar: rodar reel-fechamento.
- Também postar em TikTok e Facebook (ela posta em todo lugar): o Edits só publica no Instagram, então esses dois seguem pelo Metricool.

## CAMINHO DE CLIQUES (preencher no primeiro uso, com print)
| Passo | Onde fica (canto/menu) | O que clicar | Confirmado |
|---|---|---|---|
| Abrir projeto novo | ? | ? | não |
| Importar vídeo | ? | ? | não |
| Abrir áudios em alta | ? | ? | não |
| Adicionar música e escolher trecho | ? | ? | não |
| Zerar áudio guia | ? | ? | não |
| Painel Beats | ? | ? | não |
| Estilos de texto salvos | ? | ? | não |
| Publicar no Instagram | ? | ? | não |
| Agendar (se existir) | ? | ? | não |
| Ligar MCP | ? | ? | não |

## Log de aprendizado
- 02/12/2026: skill criada sem teste (Mac desconectado). Próximo uso com o Mac ligado preenche a tabela.
