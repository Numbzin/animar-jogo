# Onde ligar em cada engine

**Testado** quer dizer que rodamos. O resto são nomes para procurar na documentação da **sua versão** antes de escrever código.

| Engine | Situação | Tocar e misturar | Pose por código, depois da animação |
|---|---|---|---|
| Roblox | testado | `Animator:LoadAnimation`, `AnimationTrack` (`Priority`, `AdjustWeight`) | `joint.Transform` em `RunService.PreSimulation`; com Server Authority, dentro de `RunService:BindToSimulation` |
| Godot 4 | lido na documentação | `AnimationTree`, `AnimationPlayer` | nó `SkeletonModifier3D`, que roda depois do `AnimationMixer` |
| three.js | lido na documentação | `AnimationMixer`, `AnimationAction` (`crossFadeTo`, `setLoop`, `clampWhenFinished`) | mexer nos ossos depois de `mixer.update(dt)` e antes de `render` |
| Unity | não testado | `Animator`, Blend Tree, `Animator.CrossFade` | `LateUpdate`, `OnAnimatorIK`, pacote Animation Rigging |
| Unreal | não testado | Animation Blueprint, Blend Space, Montage | Control Rig, Two Bone IK e nós no fim do AnimGraph |
| Blender | testado | poses e curvas no Action Editor | script `bpy` que grava quadro a quadro |

## Roblox

- Avatares R15 novos usam `AnimationConstraint`, sem `Motor6D`. Procure os dois. `C0` e `C1` não podem ser escritos no novo; use `Transform`.
- O `Animator` escreve `Transform` todo quadro. Valor gravado uma vez some.
- Clipe precisa ser enviado e pertencer ao dono do jogo, ou não toca. Pose por código não depende de envio.
- Avatares variam muito: em um personagem de pernas curtas, 9 studs/s já é corrida. **[nosso]**

## Gravar os números

O medidor lê `t,nome,x,y,z`, em posição do **mundo**. Em qualquer engine, um laço resolve:

```
a cada quadro, por 1 a 2 segundos:
    para cada junta em [raiz, quadril, peito, cabeca, mao_d, mao_e, pe_d, pe_e]:
        escreva tempo, nome, x, y, z
```

Grave depois que a pose do quadro foi aplicada, com a janela do jogo em primeiro plano. Janela em segundo plano costuma cair para 15 fps, e 15 fps escondem defeito.
