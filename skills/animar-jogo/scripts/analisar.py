#!/usr/bin/env python3
"""Mede uma animacao gravada em numeros, para quem nao consegue ver o movimento.

Entrada: CSV com as colunas t,nome,x,y,z (segundos; posicao no MUNDO; uma linha por junta por quadro).
  python analisar.py golpe.csv --raiz Root --tipo acao
  python analisar.py andar.csv --raiz Root --tipo ciclo --pes PeD,PeE
  python analisar.py golpe.csv --raiz Root --tipo acao --arco MaoD
  python analisar.py --teste

So biblioteca padrao. Sai com 1 se houver AVISO. Os limites sao pontos de partida: avisam onde olhar, nao dao nota.
"""
import argparse
import csv
import math
import statistics
import sys


def ler(linhas):
    quadros = {}
    for linha in csv.reader(linhas):
        if len(linha) != 5:
            continue
        try:
            t, x, y, z = (float(linha[i]) for i in (0, 2, 3, 4))
        except ValueError:
            continue  # cabecalho
        if not all(map(math.isfinite, (t, x, y, z))):
            raise ValueError(f"numero invalido em t={linha[0]} {linha[1]}")
        quadros.setdefault(t, {})[linha[1].strip()] = (x, y, z)
    if not quadros:
        raise ValueError("nenhuma linha t,nome,x,y,z encontrada")
    nomes = set.intersection(*(set(q) for q in quadros.values()))
    tempos = sorted(quadros)
    if len(tempos) < 5 or not nomes:
        raise ValueError("preciso de 5 quadros ou mais, com as mesmas juntas em todos")
    return tempos, {n: [quadros[t][n] for t in tempos] for n in sorted(nomes)}


def dist(a, b):
    return math.dist(a, b)


def trechos(tempos, ligado):
    """(inicio, fim) de cada sequencia de intervalos em que ligado[i] vale."""
    saida, inicio = [], None
    for i, v in enumerate(list(ligado) + [False]):
        if v and inicio is None:
            inicio = i
        elif not v and inicio is not None:
            saida.append((tempos[inicio], tempos[i]))
            inicio = None
    return saida


def analisar(tempos, pontos, raiz=None, tipo="acao", pes=(), arco=None, cima=1):
    for nome in [n for n in [raiz, arco, *pes] if n]:
        if nome not in pontos:
            raise ValueError(f"junta '{nome}' nao existe; tenho: {', '.join(pontos)}")
    r = []  # (ok, texto)
    dt = [b - a for a, b in zip(tempos, tempos[1:])]
    soltos = {}
    for n, p in pontos.items():
        if n != raiz:
            soltos[n] = [tuple(a - b for a, b in zip(q, o)) for q, o in zip(p, pontos[raiz])] if raiz else p
    # tamanho do corpo: a maior distancia entre duas juntas em qualquer quadro, para valer em qualquer unidade
    nomes = list(pontos)
    corpo = max(dist(pontos[a][i], pontos[b][i]) for i in range(len(tempos)) for a in nomes for b in nomes) or 1.0
    vel = {n: [dist(a, b) / d / corpo for a, b, d in zip(p, p[1:], dt)] for n, p in soltos.items()}
    total = [max(v[i] for v in vel.values()) for i in range(len(dt))]
    fps = len(dt) / (tempos[-1] - tempos[0])
    r.append((fps >= 30, f"gravacao a {fps:.0f} fps" + ("" if fps >= 30 else ": pouco, defeito curto passa sem ser visto")))

    # 1. congelado: nada se mexe em relacao ao corpo
    parado = [(a, b) for a, b in trechos(tempos, [v < 0.06 for v in total]) if b - a > 0.1]
    if tipo == "acao":  # antes de comecar e depois de acabar, parado e normal
        ativos = [i for i, v in enumerate(total) if v >= 0.06]
        ini, fim = (tempos[ativos[0]], tempos[ativos[-1]]) if ativos else (0, 0)
        parado = [(a, b) for a, b in parado if a > ini and b < fim]
    r.append((not parado and max(total) >= 0.06, "congelado: " + (", ".join(f"{a:.2f}-{b:.2f}s" for a, b in parado) or ("nenhum trecho" if max(total) >= 0.06 else "nada se mexe"))))

    # 2. tudo chega junto: quando cada junta completa 90% do proprio caminho ate o fim
    if tipo == "acao":
        chegada = {}
        for n, p in soltos.items():
            feito, soma = [0.0], 0.0
            for a, b in zip(p, p[1:]):
                soma += dist(a, b)
                feito.append(soma)
            if soma > 0.08 * corpo:
                chegada[n] = next(t for t, f in zip(tempos, feito) if f >= 0.9 * soma)
        if len(chegada) >= 3:
            abre = max(chegada.values()) - min(chegada.values())
            r.append((abre >= 0.03, f"chegada das juntas espalhada em {abre * 1000:.0f} ms (junto demais abaixo de 30)"))

    # 3. salto: um quadro muito mais rapido que os dois lados
    saltos = []
    for n, v in vel.items():
        for i in range(1, len(v) - 1):
            lado = max(v[i - 1], v[i + 1])
            if v[i] * dt[i] > 0.05 and v[i] > 4 * lado:
                saltos.append((v[i] * dt[i], n, tempos[i + 1]))
    saltos.sort(reverse=True)
    r.append((not saltos, "salto de um quadro: " + (", ".join(f"{n} em {t:.2f}s ({d * 100:.0f}% do corpo)" for d, n, t in saltos[:4]) or "nenhum")))

    # 4. pe escorregando: velocidade no chao enquanto esta apoiado (perto do ponto mais baixo e sem subir)
    for pe in pes:
        p = pontos[pe]
        chao = min(q[cima] for q in p)
        no_chao, desliza = 0.0, 0.0
        for a, b, d in zip(p, p[1:], dt):
            if max(a[cima], b[cima]) - chao < 0.025 * corpo:
                no_chao += d
                desliza += math.dist([v for i, v in enumerate(a) if i != cima], [v for i, v in enumerate(b) if i != cima])
        andou = math.dist([v for i, v in enumerate(p[0]) if i != cima], [v for i, v in enumerate(p[-1]) if i != cima])
        fr = desliza / andou if andou > 0.1 * corpo else desliza / corpo
        r.append((fr < 0.12, f"{pe}: apoiado {no_chao / (tempos[-1] - tempos[0]) * 100:.0f}% do tempo, escorrega {fr * 100:.0f}% do que andou (limite 12)"))
        if tipo == "ciclo":
            alto = (max(q[cima] for q in p) - chao) / corpo
            r.append((alto > 0.03, f"{pe}: levanta {alto * 100:.0f}% do corpo"))

    # 5. arco: caminho da mao comparado com a linha reta, no trecho rapido
    if arco:
        v = vel[arco]
        pico = v.index(max(v))
        a = b = pico
        while a > 0 and v[a - 1] > 0.25 * v[pico]:
            a -= 1
        while b < len(v) - 1 and v[b + 1] > 0.25 * v[pico]:
            b += 1
        p = soltos[arco][a:b + 2]
        caminho = sum(dist(x, y) for x, y in zip(p, p[1:]))
        razao = caminho / max(dist(p[0], p[-1]), 1e-6)
        r.append((razao > 1.08, f"{arco}: arco {razao:.2f} no trecho rapido de {tempos[a]:.2f} a {tempos[b + 1]:.2f}s (1.00 e linha reta), pico em {tempos[pico]:.2f}s"))

    # 6. ciclo: a mesma pose volta? acha o periodo pela menor diferenca
    if tipo == "ciclo":
        # difere[i]: quanto a pose do quadro i difere da primeira. O ciclo e a PRIMEIRA volta, nao a mais parecida
        difere = [statistics.mean(dist(p[0], p[i]) for p in soltos.values()) / corpo for i in range(len(tempos))]
        voltas = [i for i in range(4, len(tempos) - 1) if difere[i] <= min(difere[i - 1], difere[i + 1]) and max(difere[:i]) > max(0.02, 2 * difere[i])]
        if difere[-1] < difere[-2] and max(difere) > max(0.02, 2 * difere[-1]):
            voltas.append(len(tempos) - 1)
        perto = [i for i in voltas if difere[i] < 0.03] or sorted(voltas, key=lambda i: difere[i])[:1]
        melhor = (difere[perto[0]], tempos[perto[0]] - tempos[0]) if perto else None
        r.append((melhor is not None and melhor[0] < 0.03, f"ciclo: volta a pose inicial em {melhor[1]:.2f}s com erro de {melhor[0] * 100:.1f}% do corpo" if melhor else "ciclo: a pose inicial nao volta; grave pelo menos um ciclo e meio"))
        if melhor and len(pes) == 2:
            cad = 2 / melhor[1]
            r.append((cad <= 5, f"cadencia: {cad:.1f} passos por segundo (uma pessoa anda a 2, corre a 3; acima de 5 parece desenho acelerado)"))
    return r


def teste():
    fps = 60

    def gravar(f, segundos):
        ts = [i / fps for i in range(int(segundos * fps) + 1)]
        nomes = f(0).keys()
        return ts, {n: [f(t)[n] for t in ts] for n in nomes}

    def suave(t):
        t = min(max(t, 0), 1)
        return t * t * (3 - 2 * t)

    def falhas(r):
        return {x.split(":")[0].split(" ")[0] for ok, x in r if not ok}

    def boa(t):
        g = lambda atraso: suave((t - 0.1 - atraso) / 0.3)
        a = g(0.06) * math.pi
        return {"Raiz": (0, 3, 0), "Quadril": (0.5 * g(0), 3, 0), "Cabeca": (0.5 * g(0.03), 5, 0), "Mao": (math.cos(a) * 2, 3, math.sin(a) * 2)}

    def robo(t):
        g = suave(t / 0.1) * 0.5 + suave((t - 0.5) / 0.1) * 0.5
        return {"Raiz": (0, 3, 0), "Quadril": (0.5 * g, 3, 0), "Cabeca": (0.5 * g, 5, 0), "Mao": (2 - 4 * g, 3, 0)}

    def andar(desliza):
        def f(t):
            def pe(u):
                n, u = divmod(u, 1)
                if u < 0.6:
                    return ((n + desliza * u) * 4, 0)
                k = (u - 0.6) / 0.4
                return ((n + desliza * 0.6 + suave(k) * (1 - desliza * 0.6)) * 4, 0.6 * math.sin(math.pi * k))
            u = t / 0.8
            d, e = pe(u), pe(u + 0.5)
            return {"Raiz": (4 * u, 3, 0), "Cabeca": (4 * u, 5, 0), "PeD": (d[0], d[1], 0.3), "PeE": (e[0] - 2, e[1], -0.3)}
        return f

    ts, p = gravar(boa, 0.6)
    assert not falhas(analisar(ts, p, "Raiz", "acao", arco="Mao")), analisar(ts, p, "Raiz", "acao", arco="Mao")
    ts, p = gravar(robo, 0.8)
    assert falhas(analisar(ts, p, "Raiz", "acao", arco="Mao")) == {"congelado", "chegada", "Mao"}, analisar(ts, p, "Raiz", "acao", arco="Mao")
    ts, p = gravar(andar(0), 1.6)
    assert not falhas(analisar(ts, p, "Raiz", "ciclo", ("PeD", "PeE"))), analisar(ts, p, "Raiz", "ciclo", ("PeD", "PeE"))
    ts, p = gravar(lambda t: andar(0)(t * 3), 1.6)  # tres vezes mais rapido: o ciclo e 0,27 s, nao um multiplo dele
    assert falhas(analisar(ts, p, "Raiz", "ciclo", ("PeD", "PeE"))) == {"cadencia"}, analisar(ts, p, "Raiz", "ciclo", ("PeD", "PeE"))
    ts, p = gravar(andar(0.7), 1.6)
    assert falhas(analisar(ts, p, "Raiz", "ciclo", ("PeD", "PeE"))) == {"PeD", "PeE"}
    ts, p = gravar(boa, 0.6)
    p["Mao"][3] = (9, 9, 9)  # um quadro fora do lugar nao e salto sustentado, mas vai e volta
    p["Cabeca"] = [(x + (1 if i > 5 else 0), y, z) for i, (x, y, z) in enumerate(p["Cabeca"])]
    assert "salto" in falhas(analisar(ts, p, "Raiz", "acao"))
    ts, p = ler(["t,nome,x,y,z"] + [f"{i / 60},A,{i},0,0" for i in range(6)])
    assert len(ts) == 6 and p["A"][5] == (5.0, 0.0, 0.0)
    print("teste: ok")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("csv", nargs="?")
    a.add_argument("--raiz", help="junta que anda com o corpo; o resto e medido em relacao a ela")
    a.add_argument("--tipo", choices=("acao", "ciclo"), default="acao")
    a.add_argument("--pes", default="", help="juntas dos pes, separadas por virgula")
    a.add_argument("--arco", help="mao ou ponta da arma")
    a.add_argument("--cima", choices="xyz", default="y", help="eixo vertical (z no Blender e no Unreal)")
    a.add_argument("--teste", action="store_true")
    o = a.parse_args()
    if o.teste:
        teste()
        return 0
    if not o.csv:
        a.error("falta o arquivo CSV")
    try:
        with open(o.csv, encoding="utf-8-sig", newline="") as f:
            tempos, pontos = ler(f)
        r = analisar(tempos, pontos, o.raiz, o.tipo, [p for p in o.pes.split(",") if p], o.arco, "xyz".index(o.cima))
    except (OSError, ValueError) as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 2
    print(f"{len(tempos)} quadros, {tempos[-1] - tempos[0]:.2f}s, {len(tempos) / max(tempos[-1] - tempos[0], 1e-6):.0f} fps")
    for ok, texto in r:
        print(("ok     " if ok else "AVISO  ") + texto)
    return 0 if all(ok for ok, _ in r) else 1


if __name__ == "__main__":
    sys.exit(main())
