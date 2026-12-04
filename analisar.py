import argparse
import json
import re
from collections import Counter

PADRAO = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<data>[^\]]+)\] "(?P<req>[^"]*)" (?P<status>\d{3}) (?P<bytes>\S+)'
    r'(?: "(?P<ref>[^"]*)" "(?P<ua>[^"]*)")?\s*$')


def parse_linha(linha):
    m = PADRAO.match(linha)
    if not m:
        return None
    d = m.groupdict()
    d["hora"] = d["data"].split(":")[1]
    return d


def analisar(caminho):
    ips, status, horas, invalidas = Counter(), Counter(), Counter(), []
    with open(caminho, encoding="utf-8") as f:
        for numero, linha in enumerate(f, 1):
            if not linha.strip():
                continue
            d = parse_linha(linha)
            if d is None:
                invalidas.append(numero)
                continue
            ips[d["ip"]] += 1
            status[d["status"]] += 1
            horas[d["hora"]] += 1
    return {"top_ips": ips.most_common(10), "status": dict(sorted(status.items())),
            "por_hora": dict(sorted(horas.items())), "linhas_invalidas": invalidas}


def main():
    p = argparse.ArgumentParser(description="Analisa logs de acesso")
    p.add_argument("arquivo", nargs="?", default="exemplo.log")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    r = analisar(a.arquivo)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    print("Top 10 IPs")
    for ip, n in r["top_ips"]:
        print(f"  {ip:<15} {n}")
    print("Status")
    for s, n in r["status"].items():
        print(f"  {s}: {n}")
    print("Acessos por hora")
    for h, n in r["por_hora"].items():
        print(f"  {h}h: {'#' * n} {n}")
    print(f"Linhas inválidas ignoradas: {len(r['linhas_invalidas'])}")


if __name__ == "__main__":
    main()
