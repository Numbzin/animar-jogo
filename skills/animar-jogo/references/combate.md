# Golpe, esquiva, reação

## Um golpe em quatro tempos

| Tempo | O que mostra | Ponto de partida |
|---|---|---|
| Preparo | Peso vai para o lado oposto, a arma recua, o olhar já está no alvo | jogador 0,06 a 0,15 s; inimigo 0,3 s ou mais, porque o jogador precisa ler |
| Golpe | Quase nada: a arma cruza em 2 a 4 quadros de 60 fps | 0,04 a 0,08 s |
| Pose final | O corpo esticado depois do acerto. É ela que fica na memória | segurar 0,08 a 0,2 s, ainda deslizando um pouco |
| Volta | Devagar, por outro caminho, e cancelável se o jogo deixar | 0,15 a 0,4 s |

O preparo não pode atrasar o comando: comece a mexer no quadro seguinte ao botão. Peso vem da pose e da volta, não de demora no início.

## Regras que mudam a aparência

- **Quem puxa é o quadril.** Quadril, depois peito, depois ombro, depois mão, com 20 a 60 ms entre eles. Tudo junto parece porta girando.
- **A mão faz arco, por fora do corpo.** Se você mistura duas poses em linha reta, a mão atravessa o peito. Some um desvio para fora no meio do caminho: `mao += fora * sin(pi * t)`. **[nosso]**
- **O pé de apoio não se mexe durante o golpe.** Passo à frente termina antes do contato ou junto dele.
- **A cabeça olha o alvo**, mesmo quando o peito gira. Desconte da cabeça a rotação do quadril e do peito.
- **Combo troca de lado.** O fim de um golpe é o preparo do próximo; se cada golpe volta à guarda, o combo parece repetição.
- **O contato é um quadro escolhido.** Dano, som e efeito saem dele, não do início nem do fim da animação.
- **Hit stop pausa a pose, não o jogo.** Congele atacante e alvo por 0,04 a 0,12 s. Em jogo online, só no desenho.

## Quem apanha

Reage na direção do golpe, começando pela parte atingida, e o resto do corpo chega depois. Um empurrão na velocidade da mola (ver `codigo.md`) resolve golpe leve sem animação própria. Bloqueio e acerto precisam ter reações diferentes.

## Esquiva, dash e rolamento

- **O corpo aponta antes de sair**: inclinar para a direção no primeiro quadro vende a velocidade.
- **A pose evolui durante o movimento.** Uma pose só, parada enquanto o personagem desliza, parece boneco empurrado. Mude algo do início ao fim: pernas abrindo, tronco voltando. **[nosso]**
- **Rolamento gira em torno do centro do corpo**, não do pé nem da cintura, com braços e pernas recolhidos.
- **Freada**: calcanhar à frente, quadril baixo e atrás, tronco passa um pouco e volta.

## Pose congelada para julgar

Tire a foto do quadro de contato, pinte o personagem de preto e pergunte: dá para saber o que ele faz e para onde? Se não, mude a pose. Velocidade e efeito não salvam pose sem silhueta.
