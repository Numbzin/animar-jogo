# Locomoção e corpo no ar

Medidas em **pernas**: 1 = distância do quadril à sola em pé. Fase 0 = o pé toca o chão; o outro pé está em fase + 0,5.

## Andar ou correr?

Andar é apoiar sempre pelo menos um pé, e o corpo passa **por cima** da perna: mais alto no meio do apoio. Correr tem voo, e o corpo é mais **baixo** no meio do apoio. Correr não é andar acelerado: as poses são outras.

Pessoas trocam para corrida perto de `v² / (g · perna) = 0,5`. Use a escala humana, que é a que o olho compara: ache quantos metros tem a perna do personagem e use g = 9,8.

| Sinal | Leitura |
|---|---|
| até 2,5 pernas por segundo | andar natural |
| 2,5 a 4,5 | andar apressado; em jogo passa, com passada longa |
| acima de 4,5 | faça corrida, ou diminua a velocidade |
| mais de 5 passos por segundo | parece desenho acelerado, a não ser em corrida muito rápida |

Caso real **[nosso]**: personagem de perna curta (1,36) a 9 por segundo, com pose de andar, dava 8,8 passos por segundo. Nenhum ajuste de pose resolvia. Com velocidade 6 e passada de 1,95 perna, caiu para 4,5 e virou um andar.

## Andar

| Fase | Pé à frente do quadril | Inclinação do pé | Joelho | Quadril |
|---|---|---|---|---|
| 0, contato | +0,29 | **+20°**, dedos para cima | quase reto | baixo |
| 0,12 | +0,14 | **0°**, sola inteira | cede um pouco | **mais baixo** |
| 0,25 | −0,08 | 0° | quase reto | subindo |
| 0,31 | | calcanhar começa a sair | | **mais alto** |
| 0,50 | −0,44 | **−20°** | quase reto: a perna empurra | baixo de novo |
| 0,62, sai | −0,50 | **−46°**, só a ponta | dobrando | |
| 0,75, passa | −0,16 | −42° | **o mais dobrado**, uns 70° | alto |
| 0,87 | +0,13 | −6° | esticando | |

- Apoio de 0,60 a 0,62 do ciclo. Os dois pés no chão perto do contato.
- Passada (dois passos) de 1,7 a 2 pernas. Analógico leve encurta a passada, não só a cadência.
- Quadril sobe e desce **duas** vezes por ciclo, 0,04 a 0,07 de perna no total. Tire a altura do alcance da perna da frente quase esticada.
- Quadril gira 6 a 9° com a perna que avança. O peito gira ao contrário, um pouco mais. O quadril cai 3 a 5° do lado que está no ar.
- O corpo vai para cima do pé de apoio, 0,03 de perna.
- Braço oposto à perna, pouco dobrado, passando mais para trás que para a frente.
- Cabeça desconta quase todo o giro do peito. O rosto olha para onde vai.
- O pé que volta passa **baixo**. Sobe pelo calcanhar, não pelo joelho.
- Pé de peça única: girar no calcanhar quando os dedos sobem, na ponta quando descem.

**Cabeça grande e perna curta:** menos balanço, cabeça firme, e exagero na inclinação do pé, não no tamanho da passada.

**Furtivo e lento:** tronco 15 a 20° à frente, joelho nunca abaixo de uns 29° de dobra, quadril quase sem subir, pé quase reto.

## Trote e corrida

| Fase | Pé à frente do quadril | Inclinação do pé | Joelho |
|---|---|---|---|
| 0, contato | +0,25 | +8° | 31° |
| 0,12 | −0,03 | 0° | **54°**, amortece |
| 0,33, empurra | −0,45 | −33° | **19°**, quase reto |
| 0,37, voo | −0,47 | −42° | 27° |
| 0,62 | −0,28 | −58°, calcanhar atrás | **96°** |
| 0,75 | 0 | −32° | 91°, joelho à frente |

- Apoio de 0,35 no trote e 0,2 a 0,25 no tiro. Existe um quadro com os dois pés no ar.
- A perna que empurra faz **uma linha reta** com o tronco.
- Mais baixo logo depois do contato, mais alto no voo.
- Tronco inclinado inteiro, a partir do tornozelo: 6 a 8° no trote, 15 a 25° no tiro. Dobrar na cintura parece dor.
- Cotovelo perto de 90° a 105°. Pés quase na linha do meio.
- Arrancada inclina à frente e freada inclina para trás, conforme a aceleração.

## Parado

- Nunca simétrico: um pé à frente, peso em uma perna, quadril e ombro em ângulos opostos.
- Respiração a 12 a 20 por minuto, no peito, com ombro e mão atrasados.
- Peso passando de um pé para o outro em outro ritmo, para não repetir junto com a respiração.
- Um olhar de lado de vez em quando.
- Pés colados no chão. É o primeiro lugar em que se nota escorregão.

## Pulo, queda, pouso

- **Saída:** a perna de trás estica, a outra sobe dobrada, os braços sobem. O preparo agachado longo atrasa o comando; ponha o peso na pose de subida.
- **Topo:** o corpo recolhe. É a pose que mais aparece: capriche.
- **Queda:** as pernas procuram o chão, os braços abrem e ficam para trás. A pose muda com a velocidade de queda; queda parada parece foto. **[nosso]**
- **Pouso:** desce rápido (até 0,08 s) e sobe devagar (0,15 a 0,3 s). Profundidade conforme a altura. Pousar correndo só dobra as pernas, sem parar.

## Borda, parede, escalada

- Mão e pé seguram um ponto **do mundo** e só soltam para buscar o próximo, um de cada par por vez.
- Ao agarrar, o corpo passa do ponto e balança de volta; os pés acham a parede 0,15 a 0,25 s depois das mãos. **[nosso]**
- Subida em três poses: puxar com os braços, empurrar por cima com um joelho alto, levantar sobre o primeiro pé.

## De onde vieram os números

- Andar e trote: pernas desenhadas por nós e conferidas com IK. Tronco, quadril e braços vieram de captura de movimento da CMU (ensaios 07_01, 07_12, 35_17, 09_01; furtivo 139_31).
- Quadro a quadro: [andar de cabeça grande](https://archive.org/details/generic-walk-cycle), [corrida de cabeça grande](https://archive.org/details/generic-run-cycle-2), [teste de andar](https://archive.org/details/Elmer_Walk_Cycle_Test_Orth_001).
- [Troca de andar para correr](https://en.wikipedia.org/wiki/Transition_from_walking_to_running), [mola](https://theorangeduck.com/page/spring-roll-call), [ajuste de passada](https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine).
- Tempos de pulo, pouso e golpe são prática nossa, sem estudo por trás.
