# animar-jogo

Skill que ensina **qualquer IA** a criar animação boa de personagem, para **qualquer jogo e engine**: parado, andar, correr, pular, dash, escalada, golpe e reação.

*Agent skill, in Portuguese, that teaches any AI to make, fix and judge game character animation. Engine-neutral, with a motion checker in plain Python.*

A IA não enxerga movimento: escreve números plausíveis e diz que ficou bom. Aqui ela aprende a medir o corpo, montar as poses, olhar a tira de quadros e provar com números.

## O que vem junto

| Arquivo | Para quê |
|---|---|
| `SKILL.md` | Ordem do trabalho, como conferir e a tabela do sintoma à causa |
| `references/movimentos.md` | Tabelas de andar e correr por fase, parado, pulo, pouso, escalada |
| `references/combate.md` | Golpe, combo, dano, esquiva e dash |
| `references/codigo.md` | Mola, mistura, IK de dois ossos, passada pela distância, corpos diferentes, online |
| `references/engines.md` | Onde ligar em Roblox, Godot, three.js, Unity, Unreal e Blender, e o que foi testado |
| `scripts/analisar.py` | Mede uma gravação: pé escorregando, pose congelada, salto de quadro, golpe em linha reta, ciclo aberto, passo rápido demais |

## Instalar no Claude Code

```bash
git clone https://github.com/Numbzin/animar-jogo
mkdir -p ~/.claude/skills
cp -r animar-jogo/skills/animar-jogo ~/.claude/skills/
```

No PowerShell:

```powershell
git clone https://github.com/Numbzin/animar-jogo
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse animar-jogo\skills\animar-jogo "$HOME\.claude\skills\"
```

## Usar em outra IA

- **Agente que lê `AGENTS.md` ou `SKILL.md`** (Codex, Cursor, Gemini CLI e outros): copie `skills/animar-jogo` para dentro do projeto e mande ler o `SKILL.md`.
- **Chat sem acesso a arquivos:** cole o `SKILL.md` e o arquivo de `references/` do assunto. Mande também fotos da animação, de lado e de frente.

Peça, por exemplo:

- "o andar do meu personagem está feio, conserta"
- "cria um golpe de espada com peso"
- "o pé está patinando na corrida"

## Usar o medidor sem IA

```bash
cd animar-jogo/skills/animar-jogo/scripts
python analisar.py --teste
python analisar.py andar.csv --raiz Raiz --tipo ciclo --pes PeD,PeE
python analisar.py golpe.csv --raiz Raiz --tipo acao --arco MaoD
```

O CSV tem `t,nome,x,y,z`, uma linha por junta por quadro, em posição do mundo. Python 3, sem instalar nada.

## Limites

Testado de verdade no Roblox. Godot e three.js foram conferidos na documentação; Unity e Unreal não foram testados. Os números são pontos de partida, não regra.

## Licença

MIT
