import random

random.seed(42)
IPS = [f"10.0.0.{i}" for i in range(1, 8)] + [f"192.168.1.{i}" for i in range(10, 16)]
CAMINHOS = ["/", "/login", "/produtos", "/api/dados", "/contato", "/admin", "/imagens/logo.png"]
STATUS = [200] * 6 + [301, 404, 404, 500]
AGENTES = ["Mozilla/5.0", "curl/8.4.0", "Googlebot/2.1"]


def main():
    linhas = []
    for _ in range(200):
        h, m, s = random.randint(0, 23), random.randint(0, 59), random.randint(0, 59)
        linhas.append((h, m, s, (
            f'{random.choice(IPS)} - - [10/Oct/2025:{h:02d}:{m:02d}:{s:02d} -0300] '
            f'"GET {random.choice(CAMINHOS)} HTTP/1.1" {random.choice(STATUS)} '
            f'{random.randint(200, 5000)} "-" "{random.choice(AGENTES)}"')))
    linhas.sort()
    with open("exemplo.log", "w", encoding="utf-8") as f:
        f.write("\n".join(l[3] for l in linhas) + "\n")
    print("exemplo.log criado com 200 linhas")


if __name__ == "__main__":
    main()
