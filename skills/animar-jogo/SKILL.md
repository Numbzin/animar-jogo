---
name: animar-jogo
description: Cria, corrige e julga animação de personagem para qualquer jogo e engine (Roblox, Godot, Unity, Unreal, three.js, Blender) - parado, andar, correr, pular, cair, dash, esquiva, escalada, golpe e reação - por pose-chave ou por código, com medidor que acha pé escorregando, pose congelada, salto de quadro e passo rápido demais. Use ao criar ou refazer uma animação; quando ela parecer dura, robótica, flutuando, sem peso ou feia; quando o pé patina, o joelho dobra errado, o boneco anda agachado ou marcha; e ao montar IK, mola, mistura de estados ou passada pela distância.
---

# Animar personagem de jogo

Serve para qualquer IA que leia e escreva arquivos. **[nosso]** = visto por nós em um jogo real. O resto vem de estudo de clipes, captura de movimento e documentação. Todo número é ponto de partida: vale o que se vê no jogo. As regras do projeto vencem as daqui.

Leia só o que o trabalho pede:

| Trabalho | Arquivo |
|---|---|
| Parado, andar, correr, pular, cair, pousar, escalar | [references/movimentos.md](references/movimentos.md) |
| Golpe, combo, dano, esquiva, dash | [references/combate.md](references/combate.md) |
| Mola, mistura, IK, passada, corpos diferentes, online | [references/codigo.md](references/codigo.md) |
| Onde ligar na engine e como gravar os números | [references/engines.md](references/engines.md) |

## O erro que esta skill existe para evitar

Uma IA não vê movimento. Ela escreve números plausíveis, o teste passa e a animação fica feia. **Nunca diga que ficou boa sem ter olhado uma tira de quadros e medido.**

## Ordem do trabalho

1. **Medir o corpo e a velocidade.** Comprimento da perna (quadril à sola), do braço e velocidade real no jogo. Divida: `velocidade / perna`. Isso decide se é andar ou correr, antes de qualquer pose.
2. **Olhar uma referência.** Vídeo, clipe ou captura de movimento do mesmo gesto. Anote quando cada pé toca e solta, a altura do quadril e a inclinação do pé.
3. **Escrever só as poses que contam a história**, 3 a 5, exageradas. Cada uma tem que ser lida em silhueta preta.
4. **Dar tempo a elas.** Rápido no golpe, lento nos extremos. Espaçamento igual entre poses é o que parece robô.
5. **Separar as partes.** Quadril primeiro, depois peito, cabeça e mãos, com 20 a 60 ms de diferença.
6. **Prender o que toca o mundo.** Pé e mão em contato não se mexem em relação ao que tocam.
7. **Desenhar fora do jogo**, se a pose é código: um script que resolve a pose e desenha caixas em uma imagem mostra o erro em um segundo, sem abrir a engine. **[nosso]**
8. **Conferir no jogo**: tira de quadros, medidor, corpo menor e maior.

## Conferir

**Tira de quadros:** 8 a 12 fotos de um ciclo, uma ao lado da outra, de **lado, frente e costas**. Pinte o lado direito de uma cor e o esquerdo de outra: sem isso não dá para ver qual perna é qual. **[nosso]**

**Medidor** (Python, sem instalar nada):

```bash
python scripts/analisar.py andar.csv --raiz Raiz --tipo ciclo --pes PeD,PeE
python scripts/analisar.py golpe.csv --raiz Raiz --tipo acao --arco MaoD
```

Lê `t,nome,x,y,z` por quadro (posição no mundo). Acusa trecho congelado, partes que chegam juntas, salto de um quadro, pé escorregando, golpe em linha reta, ciclo que não fecha e cadência alta. **Passar no medidor não quer dizer bonito.** Ele já aprovou um andar feio, de sola sempre reta. **[nosso]** Use os olhos também.

## Do sintoma à causa

| O que se vê | Causa provável | O que fazer |
|---|---|---|
| Perninha acelerada, parece desenho no 2x | Velocidade de corrida com pose de andar | Diminuir a velocidade, alongar a passada ou trocar para corrida com voo |
| Anda como bloco deslizando | Sola sempre reta | Calcanhar primeiro, sola, saída na ponta |
| Marcha de soldado | Pé de trás sobe reto com o joelho dobrado | Empurrar até a perna quase esticar, o calcanhar sai antes dos dedos |
| Anda sentado | Quadril baixo, joelho sempre dobrado | Tirar a altura do quadril do alcance da perna da frente |
| Flutua | Quadril em altura fixa, sem contato claro | Subir e descer duas vezes por ciclo |
| Patina | Fase ligada ao relógio | Ligar a fase à distância percorrida |
| Tábua | Quadril e peito giram juntos | Girar um contra o outro |
| Pato | Pés em dois trilhos largos | Trazer os pés para perto da linha do meio |
| Robô | Tudo começa e para junto | Atrasar peito, cabeça e mãos; molas |
| Boneco empurrado | Uma pose só durante o dash ou a queda | Mudar a pose do início ao fim |
| Golpe sem peso | Falta pose final, ou a volta é rápida demais | Segurar o fim, voltar devagar |
| Braço atravessa o peito | Mistura em linha reta | Somar um arco para fora |
| Pisca entre dois estados | Limite único entre eles | Entrar com um valor e sair com outro |
| Bom em um corpo, feio em outro | Medidas fixas | Medidas em pernas e braços |

## Entregar

Mostre a tira de antes e a de depois, os números do medidor e em que corpos olhou. Diga o que não foi conferido. Se a pessoa disser "está feio", acredite: volte ao passo 2, ache o quadro exato que está errado e corrija **esse**, em vez de mexer em todos os números.
