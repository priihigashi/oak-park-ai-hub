---
name: opc-progresso-fases-drone
description: OPC (Oak Park Construction), EM PROGRESSO/learning mode: fotos de cada fase da obra, mesma câmera recriada por IA (template por tipo + encadeamento), posts em andamento, aéreas pelo endereço e 3 vídeos (frontal, drone topo, drone mix).
---

> Esta skill existe em 3 lugares: Mac (skills), Google Drive (Skills > opc-progresso-fases-drone) e GitHub (priihigashi/oak-park-ai-hub skills/opc-progresso-fases-drone/claude/). Toda mudança vai para os 3 e ganha uma linha no Skills Tracker.

# OPC · Progresso por Fase + Drone  (STATUS: EM PROGRESSO · LEARNING MODE)

## Learning mode (regra obrigatória)
- A cada uso, acrescentar no LOG DE APRENDIZADO do plano (Google Doc 1o8zSjooFzNnH3KUHgJ8ojn5cw5hffydIGaMnR6XODMY) o que funcionou, o que falhou e o que a Priih reclamou. Só acrescentar, nunca apagar.
- Ler TODAS as seções ATUALIZAÇÃO do plano antes de agir; a mais nova vale.
- Não perguntar nada durante a execução, EXCETO antes de qualquer gasto pago (Replicate, Higgsfield).
- Sai de "em progresso" quando ela aprovar os 3 vídeos de 1 projeto inteiro.

## Onde fica tudo
- Pasta mestre (shared drive Oak Park Construction): 1S6e5-eDc5bMe5tsAdsVs0d21H_eseGXK. Uma pasta por projeto, molde _TEMPLATE_PROJETO (1_UKP11c2IqxW39x5sKtZc4TGz56dQHN2):
  - 1_RAW (fotos originais)/00_Antes ... 08_Final: só fotos reais, só leitura depois de copiadas
  - 2_ANGULOS_AJUSTADOS (mesma perspectiva)/00_Antes ... 08_Final: imagens na câmera única + contato_<data>.jpg
  - 09_Aereas, 11_Videos_finais
  - As subpastas de fase são só GUIA do que caçar e da ordem. Fase que não existe = n/a; fase extra = nova subpasta numerada (ex.: 03b_Piscina).
- Tracker: OPC · Caçador de Fases 19ivnbT5mD85t2YlXGoLHM1as5liZVwI-zCV1cLuJyos (abas Fases, Legenda)
- Templates de câmera: Drive Skills > opc-progresso-fases-drone > templates (T1_new-construction_camera-fixa = reel de Marcos Levi DgQ1dBcJSyC, 10 quadros)
- Tarefas agendadas: "OPC Caçador de Fases" dias úteis 7:48 ET (nuvem, só grátis); "OPC Ajustador de Ângulos" seg/qua/sex ~11:52 ET (precisa do Mac ligado)

## 1 · Caçar (Caçador de Fases)
- 2 projetos por dia, no máximo 2 fotos por fase, COPIAR (nunca mover) para 1_RAW. Nome <fase>_<AAAA-MM-DD>_<a|b>.jpg.
- Fontes: Active/Closed Projects pelo endereço, e-mails, JobTread, prints de vídeo (ffmpeg), iPhone com o Mac ligado ("falta (iPhone)").
- Regras do Mike: não usar foto de problema que foi corrigido; obra em andamento nunca parece pronta.
- Com 2 fases quaisquer: Status "pronto p/ ângulo" (não precisa da foto final).

## 2 · Câmera única (Ajustador de Ângulos)
- FOCO = a transição funcionar: câmera idêntica em todas as fases, igual ao reel de referência. Fiel ao conteúdo real de cada fase; só câmera e luz são inventadas.
- Ângulo-template por Tipo: New Construction/Comercial = T1 (3/4 elevado, drone baixo, lote inteiro); Remodel externo = frente reta na altura dos olhos; Interior/condo = do canto, altura do peito, 2 paredes.
- Fase 00 (âncora) = nossa propriedade real no ângulo-template (foto RAW do antes + satélite do endereço). Template só para este primeiro quadro.
- Fases seguintes ENCADEADAS: fase N = imagem da fase N-1 como referência + "mesma câmera, agora com a obra na fase N" + RAW da fase N como referência do que existia.
- Conferir sobrepondo (rua, árvores, horizonte, limites do lote). Quando a foto final real existir, conferir o final gerado.
- Ferramentas, do grátis ao pago: OpenCV (ajuste fino) → ChatGPT chat normal na assinatura (Mac) → Gemini app grátis/Nano Banana (Mac) → Replicate (nano-banana ~US$0,04/img; SEMPRE perguntar antes) → Higgsfield (perguntar) → prompt manual no plano. Mac desligado = esperar, nunca pular para o pago.

## 3 · Posts em andamento
- Com 3 a 4 fases no mesmo ângulo, sai o primeiro post (reel 10 a 20 s ou carrossel); depois a cada 2 ou 3 fases novas.
- Final do post: casa pronta só como desenho riscado por cima (estilo "It starts with a line" / skill opc-before-after-plan-reveal) + chamada para a próxima fase. Nunca render realista do final antes da foto real.
- Tudo passa pela Oak Park — Content Control e aprovação dela.

## 4 · Aéreas pelo endereço
- Satélite/3D: Google Earth Studio (grátis), Google Maps Aerial View API (EUA), Cesium 3D Tiles. Satélite antigo = "antes do mato". Salvar em 09_Aereas.

## 5 · Os 3 vídeos finais
1. Frontal (mesmo ângulo, fase a fase, título curto por fase)
2. Drone de cima (top-down, casa aparecendo fase a fase)
3. Drone mix (voa por cima, desce para o frontal, dá a volta na casa)
- ~30 s (regra do Mike 20 a 30 s), slow motion nas fases bonitas, speed ramp nas passagens, final dia→noite com luzes.
- Animação entre fases: vídeo com quadro inicial + final (Higgsfield/Kling/Veo/Runway, pago = perguntar). Drone: Earth Studio + IA por fase.
- Prévia viva antes do MP4 (celular, play/seek, velocidades, download, legenda, 1º comentário). MP4 só após aprovação. OPC não é firma de design.

## LOG DE APRENDIZADO
- Fica no Doc do plano (seção LOG DE APRENDIZADO).
