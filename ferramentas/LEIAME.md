# Ferramentas de teste e histórico de mudanças

Usadas nas conversas com o Claude para testar o jogo sem celular (Chrome sem tela via Playwright, renderização por software: serve para achar erros, medir travadas e tirar capturas, não para medir FPS real).

Preparação (num ambiente novo):
- `npm pack three@0.128.0` → copiar `package/build/three.min.js` para a pasta do jogo (os scripts servem o three.js localmente).
- Fontes para capturas fiéis: `npm pack @fontsource/luckiest-guy @fontsource/baloo-2` e montar um `fonts.css` com @font-face em data URI (os scripts leem `/home/claude/tools/fonts.css`).
- Os caminhos nos scripts são `/home/claude/game/...` e `/home/claude/tools/...`: ajuste se mudar.

| Script | Para quê |
|---|---|
| `soak.py arquivo minutos battle|explore 0|1` | Simulação acelerada (relógio falso): memória, geometrias, shaders, quadros acima de 50/300 ms, distância ajudante×jogador. `show.py` resume a saída. |
| `prof.py` | Perfil de CPU dos primeiros minutos de batalha. |
| `drivetest.py` | Dirige o tanque contra cada objeto e mede quanto o casco entra (colisões). |
| `audit.py arquivo saida [nome x0 z0 x1 z1 px]...` | Vista de cima com os colisores desenhados em vermelho (sem regiões: 9 pedaços do quintal). |
| `plantop.py arquivo saida.jpg [largura]` | Vista de cima girada como a planta (casa à direita). |
| `gameview.py arquivo saida "[(x,z,rumo,giro),...]"` | Fotos com a câmera do jogo, com o tanque em cada lugar. |
| `victest.py arquivo saida "[segundos,...]"` | Filma a animação de vitória (fotos da tela). |
| `aiplan.py` | Força cada plano do computador (fortificar, consertar, sabotar) e confere o resultado. |
| `aisoak.py arquivo segundos` | Batalha longa registrando os planos que o computador escolhe. |
| `drive2.py` | Dirige contra os obstáculos de 8 direções e mede quanto o casco **visível** (caixa) entra. |
| `groundtest.py` | 150 lugares com relevo e crateras: quanto o casco entra na terra ou fica no ar. |
| `aitest.py` | Batalha: tanques do computador e ajudantes contra obstáculos, uns contra os outros e contra o jogador. |
| `dogtest.py` | Cachorro andando por cima do tanque: patas não atravessam. |
| `rayaudit.py`, `booktest.py` | Raios comparando forma de colisão × malha; tanque contra livros altos. |
| `watertest.py`, `watershot.py` | Poças, cortar passagem, afundar, ponte do computador; capturas da água. |
| `vehtest.py` | Fluxo completo: garagem → retroescavadeira → cavar/despejar → caminhão → garagem destruída → entrar no veículo parado. |
| `uishot.py arquivo saida [L A]` | Capturas da interface (início, ajustes, batalha, onda, construção, pausa, oficina). Testar 844×340 e 667×320. |
| `harness.py` | Base comum dos testes novos (abre o jogo com relógio falso e three.js local). |
| `ringtest.py`, `moundtest.py` | Tanque cercado de morros / subindo morros e saindo de buracos (bug do tanque preso). |
| `buildtest.py`, `pertype.py` | Constrói muita coisa e mede malhas, texturas e memória (bug do jogo que fechava). |
| `savetest.py` | Salvar mundo pela pausa, voltar ao início, abrir em Meus mundos e conferir o que voltou. |
| `uismall.py` | Capturas da tela inicial, pausa e salvar em 667×320. |
| `look.py`, `camshot.py` | Capturas de lugares do quintal; `camshot.py` aceita um JS para rodar antes (ex.: subir a base). |

`patch*.py`, `hud.html`, `audio.js`, `veh.js`, `icons.js`, `zzfxg.js`: as mudanças aplicadas em 14–15/12, guardadas como registro (o jogo atual já as contém).

## Exército (etapa 4)
- `armytest.py <html> [saida]`: constrói quartel e fábrica, treina, testa Seguir, Defender aqui, Atacar ali, Recuar, uma briga com 3 tanques inimigos, colisões entre as unidades e a devolução da fila quando o quartel cai.
- `armyui.py <html> [saida] [L A]`: faz tudo pela tela (paleta, tocar no chão, botão Exército, mira) em 667×320.

## Movimentação
- `movetest.py <html> [tank|dig] [pontos]`: o veículo anda 1,2 s em 8 direções a partir de pontos em morros, na beira do rio e no plano; mede quanto andou comparado ao plano e lista onde ficou preso (com o motivo: água funda, degrau, obstáculo).

## Versão de teste (22/12): HUD novo, giro no centro, inimigo sem ondas
- `../build_teste.py <html>`: monta a pasta `teste/` do site, separada do jogo principal.
- `patch12.py` + `hud2.css`: aplicam todas as mudanças sobre a versão `20261220-032534`.
- `icons3d.py <html> <pasta>`: fotografa os modelos do jogo e gera os ícones 3D.
- `edgetest.py <html> [pontos] [tank|dig]`: tanque colado na beira da água, mede onde trava.
- `cmdtest.py <html> facil|normal|dificil <minutos> 0|1`: batalha sem ondas, lista os ataques do computador.
- `hudshot.py <html> <saida> <L> <A>`: capturas do HUD novo.
- `patch13.py` (22/12): sobre o patch12, sem aliança, ondas opcionais, computador catador, andar no canto. `ecotest.py <html> <dif> <min> 0|1`: o computador cata o que está no chão?
