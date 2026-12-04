# Analisador de Logs

![CI](https://github.com/FLPROBR/analisador-logs/actions/workflows/ci.yml/badge.svg)

Analisador de logs de acesso Nginx/Apache em Python.

## Funcionalidades
- Parse de logs no formato *combined* com regex
- Top 10 de IPs, contagem por status e acessos por hora
- Linhas inválidas são ignoradas e contadas
- Saída em JSON com `--json`

## Instalação
pip install -r requirements.txt

## Uso
```
python gerar_exemplo.py
python analisar.py exemplo.log
python analisar.py exemplo.log --json
```

## Exemplo de saída
```
Top 10 IPs
  192.168.1.10    22
  192.168.1.14    18
  10.0.0.1        17
  192.168.1.15    17
  10.0.0.2        16
  192.168.1.13    16
  192.168.1.11    16
  10.0.0.7        15
  192.168.1.12    15
  10.0.0.4        13
Status
  200: 117
  301: 19
  404: 47
  500: 17
Acessos por hora
  00h: ######### 9
  23h: ########## 10
Linhas inválidas ignoradas: 0
  ... (demais horas omitidas)
```

## Testes
pytest -q

## Relação com o curso
Aplica análise de dados e monitoramento de infraestrutura a partir de logs de servidores web.

## Autor
Filipe Ribeiro de Oliveira — [@FLPROBR](https://github.com/FLPROBR)
