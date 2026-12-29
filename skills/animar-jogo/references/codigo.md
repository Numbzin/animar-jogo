# Animação por código

Vale para pose calculada em jogo e para acabamento em cima de um clipe pronto. O pseudocódigo serve para qualquer linguagem.

## Ordem de cada quadro

1. Ler o estado (velocidade, no chão, golpe iniciado).
2. Escolher a pose do estado.
3. Misturar com a pose em que o corpo **está**, não com a de descanso.
4. Molas em peito, cabeça e mãos.
5. IK de pés e mãos, por último.
6. Escrever nas juntas **depois** do sistema de animação da engine. Escrever antes não aparece: ele grava por cima.

## Mola: atraso e balanço de graça

```
a cada passo h:
    v += ((alvo - x) * w*w - v * 2*z*w) * h
    x += v * h
```

`w` é a rapidez (rad/s) e `z` o amortecimento (1 não passa do ponto). Pontos de partida **[nosso]**: peito `w=32 z=0.62`, cabeça `25 / 0.55`, mãos `24 a 29 / 0.5 a 0.58`. Valores diferentes por parte são o que faz cada uma chegar numa hora.

- **Passo fixo.** Divida o quadro em passos de até 1/240 s. Com `dt` grande, a conta explode.
- **Pés e quadril fora da mola.** Eles tocam o mundo, e mola faz o pé escorregar.
- **Empurrão**: some na velocidade `v` ao pousar, pular ou apanhar. O corpo balança e volta sozinho.
- Seguir sem balanço, igual em qualquer FPS: `x += (alvo - x) * (1 - exp(-k * dt))`. `lerp(x, alvo, 0.1)` por quadro muda de velocidade com o FPS.

## Troca de estado

- Guarde a pose mostrada no instante da troca e misture a partir dela, com curva que sai rápido: `1 - (1 - t)^3`.
- 0,04 a 0,08 s para golpe e pouso; 0,1 a 0,2 s para locomoção; 0,25 s ou mais para voltar ao parado.
- Entre andar e correr, use limite de entrada maior que o de saída, ou a pose pisca na fronteira.

## Passada pela distância

```
fase = (fase + dt * velocidade / passada) mod 1
```

A fase anda com o **chão percorrido**, não com o relógio. No apoio, o pé vai para trás em relação ao corpo com a mesma velocidade com que o corpo avança. É isso que impede o pé de patinar.

## IK de dois ossos

Com coxa `a`, canela `b` e alvo à distância `d` do quadril:

```
d = clamp(d, |a-b| + folga, (a+b) * 0.995)
cos_quadril = (a*a + d*d - b*b) / (2*a*d)
joelho = quadril + dir * a*cos + polo * a*sqrt(1 - cos*cos)
```

- `polo` diz para onde o joelho dobra. Deixe-o quadrado com a perna. Polo fixo à frente faz o joelho cair para fora quando a perna levanta. **[nosso]**
- Nunca deixe chegar a 100%: a perna trava e estala.
- **Pé que rola:** gire o pé em torno do calcanhar (dedos para cima) ou da ponta (calcanhar para cima) e mova o tornozelo junto. Girar no tornozelo enfia o pé no chão. `tornozelo += borda - R * borda`, com `borda` indo do tornozelo ao ponto que toca o chão. **[nosso]**
- **Altura do quadril sai das pernas**: a perna da frente, quase esticada, diz até onde o quadril pode subir. Número fixo serve em um corpo só.

## Corpos de tamanhos diferentes

Escreva mãos em fração do braço, pés e quadril em fração da perna, passada em pernas. Meça os ossos ao criar o personagem. Teste no menor e no maior: o menor denuncia passada rápida demais.

## Jogo online

- A animação é só desenho. Nenhuma regra lê a posição da mão desenhada.
- Com previsão e correção (rollback), a engine repete passos passados. Se o tempo não avançou, redesenhe a última pose; não avance fase nem mola.
- Início de ação é um carimbo de tempo no estado. Só conte como novo se mudou mais que uma pequena folga, ou a correção repete o efeito.
