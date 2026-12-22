# C-Sec: Analisador Sintático para C

## Descrição

Ferramenta que analisa código C e assinala vulnerabilidades conhecidas, gerando um relatório em PDF. Foi desenvolvida em Python com [pycparser](https://github.com/eliben/pycparser), no âmbito da unidade curricular de Segurança de Aplicações (2025): percorre a árvore de sintaxe do programa, simula as operações sobre variáveis, ponteiros e arrays, e regista as fraquezas que encontra.

Cobre dez fraquezas da lista [CWE](https://cwe.mitre.org/), entre as quais acessos fora dos limites, overflow de inteiros, uso de memória após `free`, `free` duplo e fugas de memória. Os requisitos e a arquitectura estão descritos em [details.md](details.md) (em inglês).

## Como correr

Requer Python 3.12 ou 3.13 e o GCC:

```sh
python3 -m venv .env
.env/bin/pip3 install -r requirements.txt
```

A partir da raiz do projecto, indica um ou mais ficheiros C:

```sh
.env/bin/python3 src/main.py -v src/examples/example.c
```

O relatório é gerado em `report.pdf`, na raiz do projecto. É necessária ligação à internet para obter os detalhes de cada CWE.

Opções: `-v` mostra os resultados no terminal, `-x` não gera o relatório e `-h` mostra a ajuda. Há mais exemplos em [`src/examples`](src/examples).

## Créditos

- Gabriel Pereira
- Guilherme Oliveira
- Gustavo Lima

## Nota final

**9/10**

---

# C-Sec: Syntax Analyzer for C

## Description

A tool that analyzes C code and flags known vulnerabilities, generating a PDF report. It was written in Python with [pycparser](https://github.com/eliben/pycparser) for the Application Security course (2025): it walks the program's syntax tree, simulates operations on variables, pointers and arrays, and records the weaknesses it finds.

It covers ten weaknesses from the [CWE](https://cwe.mitre.org/) list, including out-of-bounds accesses, integer overflow, use after free, double free and memory leaks. The requirements and architecture are described in [details.md](details.md).

## How to run

Requires Python 3.12 or 3.13 and GCC:

```sh
python3 -m venv .env
.env/bin/pip3 install -r requirements.txt
```

From the project root, pass one or more C files:

```sh
.env/bin/python3 src/main.py -v src/examples/example.c
```

The report is written to `report.pdf` in the project root. An internet connection is needed to fetch the details of each CWE.

Options: `-v` prints the results to the terminal, `-x` skips the report and `-h` shows the help. More examples are available in [`src/examples`](src/examples).

## Credits

- Gabriel Pereira
- Guilherme Oliveira
- Gustavo Lima

## Final grade

**9/10**
