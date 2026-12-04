from analisar import analisar, parse_linha

OK = '10.0.0.1 - - [10/Oct/2025:13:55:36 -0300] "GET / HTTP/1.1" 200 512 "-" "curl/8"'
OK2 = '192.168.1.5 - - [10/Oct/2025:14:01:02 -0300] "GET /x HTTP/1.1" 404 10 "-" "curl/8"'


def test_parse_linha_valida():
    d = parse_linha(OK)
    assert d["ip"] == "10.0.0.1" and d["status"] == "200" and d["hora"] == "13"


def test_linha_invalida_ignorada(tmp_path):
    log = tmp_path / "a.log"
    log.write_text(OK + "\nlixo qualquer\n")
    r = analisar(log)
    assert r["linhas_invalidas"] == [2] and r["status"] == {"200": 1}


def test_contagem_por_status(tmp_path):
    log = tmp_path / "a.log"
    log.write_text("\n".join([OK, OK, OK2]) + "\n")
    assert analisar(log)["status"] == {"200": 2, "404": 1}
