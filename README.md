# Calculadora de Troco

Aplicação de terminal em Python que calcula o troco ou o valor restante de uma
compra. O projeto demonstra validação de entrada, aritmética decimal para
valores monetários e testes automatizados, sem dependências externas.

## Funcionalidades

- Aceita vírgula ou ponto como separador decimal (por exemplo, `12,50` ou
  `12.50`).
- Valida valores não negativos com até duas casas decimais.
- Mostra o troco, o pagamento exato ou o valor que ainda falta pagar.
- Usa cores no terminal compatível e respeita a variável `NO_COLOR`.

## Requisitos

- Python 3.11 ou superior
- Nenhuma biblioteca externa

## Como executar

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/Cleverson-Dias/meu-troco.git
cd meu-troco
python troco.py
```

No Windows, também é possível executar com:

```powershell
py troco.py
```

Exemplo:

```text
Valor do produto (R$): 32,50
Valor pago (R$): 40
Troco: R$ 7,50
```

## Testes

Execute os testes da biblioteca padrão do Python:

```bash
python -m unittest discover -v
```

Os testes também são executados automaticamente pelo GitHub Actions em cada
push e pull request.

## Estrutura

```text
.
├── .github/workflows/tests.yml
├── .gitignore
├── tests/test_troco.py
├── README.md
└── troco.py
```

## Escopo

Este é um projeto de estudo focado em operações monetárias básicas no terminal.
Ele não substitui um sistema de ponto de venda ou registro de transações.
