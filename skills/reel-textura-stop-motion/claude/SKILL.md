---
name: reel-textura-stop-motion
description: Dar textura e cara de feito à mão a qualquer reel (papel, fita, letras de recorte, cortiça, monitor retrô, riscado de marcador, stop motion). Use quando a Priih pedir textura, feito à mão, stop motion, cara menos de IA, ou citar os cards 218 a 222.
---

> Esta skill existe em 3 lugares (Mac, Drive "Skills de Reels e Carrosséis", GitHub oak-park-ai-hub skills/reel-textura-stop-motion/claude/). Mudou aqui, muda nos 3 e anota no Skills Tracker.

# Reel com textura (stop motion + papel + fita)

Origem: reel de @solocontent.studio (Caroline Zook, 25/10/2026, "Uncommon Edits"). Aprender o JEITO, nunca copiar a arte.
Ideia central dela: reel feito por IA parece igual porque todo gráfico em código sai limpo e chapado. O que falta é TEXTURA (papel, fita, letra à mão) e MOVIMENTO DE STOP MOTION.

## Os 5 efeitos (cards do Painel, seção Efeitos)
| Card | Nome no glossário | Quando usar |
|---|---|---|
| 218 | papel amassado | palavra-chave do gancho escrita à mão num papel que cai com fita |
| 219 | bilhete de recorte | uma palavra de emoção ou ironia (letras de revista, cada uma de um papel) |
| 220 | cortiça com bloco | lista de passos/processo, cada número numa estrelinha, você num círculo |
| 221 | monitor retrô | tela/print/código em cima, você embaixo, etiqueta de fita com o passo |
| 222 | riscado | derrubar uma ideia: etiquetas que ganham um risco vermelho de marcador |

Arquivos: painel-da-manha `templates/refeitos/claude/218..222.html` + motor `_efeitos/efeitos.js` e `_efeitos/efeitos.css`.
Abrir com `?editar=1` (texto editável), `?video=URL` (seu vídeo no lugar do boneco), `?cor=%23FF5FA8` (cor do dia), `?cap=1` + `window.__ir(t)` (pra renderizar MP4 no Playwright, 24 qps).

## Regras do jeito
1. Gráfico anda a 12 quadros por segundo (stop motion); o vídeo da pessoa continua liso. É esse contraste que dá o "feito à mão".
2. Todo elemento "treme" de leve a cada 2 quadros (1 a 2 px, menos de 1 grau). Nunca parado, nunca deslizando liso.
3. Entrada = 4 quadros (pequeno, passa do tamanho, volta, assenta). Queda = vem de cima em 3 quadros e quica.
4. Escrita à mão aparece letra a letra no ritmo do stop motion; o contorno da tinta tremula (filtro SVG que troca a semente).
5. Grão de papel por cima de tudo (multiply, baixo). Fita com ponta serrilhada. Sombra curta embaixo de cada papel.
6. No máximo 1 efeito de textura por cena; o resto da tela respira.
7. Continua valendo tudo das regras de reel dela: legenda de 2 linhas com a palavra atual acesa, zona segura, cor do dia, texto legível no celular pequeno, sem travessão.

## Processo que vale copiar (o "sistema" do reel)
- Card do projeto: link do vídeo bruto + visão + roteiro antes de editar.
- Guia de storytelling + GLOSSÁRIO de efeitos com nomes bobos ("papel amassado", "riscado"): ela fala o nome e o Claude sabe o que fazer. Nosso glossário = esta tabela + o Catálogo de Efeitos.
- "Sala de aula" = nosso Catálogo de Efeitos: referência entra, vira ficha, nunca cópia.
- Peças com textura feitas à mão (Canva ou foto de papel de verdade) exportadas em PNG; o Claude só posiciona e anima.
- Notas direto na cena, na prévia (nosso recados-na-tela / cards-feedback).
- Todo efeito novo de uma edição entra no glossário no fim. O sistema fica mais esperto a cada peça.

## Melhorias nossas em relação ao original
- Texto em PT e legenda no padrão dela (2 linhas), não 1 palavrinha solta.
- Textura toda em código (ruído SVG + recortes), sem depender do Canva; dá pra trocar por PNG feito à mão quando ela quiser.
- Peças editáveis por URL e prontas pra virar MP4 no mesmo motor.
- Próximo passo sugerido: escanear 10 papéis/fitas reais (foto do celular) e trocar o papel de código por eles.
