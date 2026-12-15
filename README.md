# Tanques de Brinquedo: o quintal

Jogo 3D de tanques de brinquedo para celular, feito em família: um pai e os filhos (8 e 11 anos) dão as ideias e testam.
Você dirige um tanque de plástico num quintal visto em miniatura, defende a sua base (que começa como caixa de sapato e vira caixa de brinquedo) e tenta pegar a bandeira do forte de almofadas do computador.

**Jogar:** https://douglasfdias.github.io/tanques-de-brinquedo/

## Instalar no celular (tela cheia)
- **Android (Chrome):** abra o link, toque no menu ⋮ e em **Instalar app** (ou **Adicionar à tela inicial**).
- **iPhone (Safari):** abra o link, toque em **Compartilhar** e em **Adicionar à Tela de Início**.

O jogo abre deitado e em tela cheia. Quando sai uma versão nova, aparece o aviso **"Versão nova do jogo! Toque para atualizar"**.

## Como é feito
- Um único arquivo `index.html` com [three.js r128](https://threejs.org/) (carregado do cdnjs).
- Efeitos sonoros com [ZzFX](https://github.com/KilledByAPixel/ZzFX) (MIT, Frank Force); trilha sonora própria.
- `build.py` monta o site a partir do arquivo do jogo e acrescenta o que faz virar app instalável (`manifest.webmanifest`, `sw.js`, ícones, aviso de versão nova).
