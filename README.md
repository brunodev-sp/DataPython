# DataPython

Estudos de Python feitos em desafios da DIO, durante minha transição para sistemas/dados/dev júnior. Sem dinheiro real, sem persistência e sem uso em produção.

## O que tem aqui
- `Desafio 01.py` e `Desafio 02.py`: versões anteriores do sistema bancário no terminal.
- `Desafio 03.py`: CLI atual do sistema bancário POO.
- `sistema_bancario.py`: regras testáveis (Cliente, PessoaFisica, Conta, ContaCorrente, Deposito, Saque, Historico) com validação de entrada.
- `tests/test_sistema_bancario.py`: testes pytest de depósito, saque, limite de R$ 500, limite de 3 saques, extrato e leitura de valores.
- `image-processing-package/`: template de pacote de imagens **inacabado** (ver seção abaixo).

## Regras do sistema bancário
- Depósito e saque exigem valor numérico maior que zero; texto inválido gera erro tratado na CLI.
- Saque é recusado sem saldo, acima de R$ 500 ou após 3 saques.
- Extrato lista movimentações com data e saldo final.

## Como rodar
```bash
python "Desafio 03.py"
```

Demo textual:
```text
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
=> d
Valor do depósito: 100,50
Depósito realizado com sucesso!
=> e
================ EXTRATO ================
Depósito: R$ 100.50
Saldo: R$ 100.50
==========================================
```

## Como rodar os testes
```bash
pip install pytest
python -m pytest -q
```

## image-processing-package (inacabado)
Pasta mantida como registro de estudo de empacotamento Python. É um template não concluído: contém placeholders, pasta com espaço no nome (`image processing`) e não deve ser instalado/usado como pacote funcional. Não foi apagada para preservar o histórico.

## Status
Repositório de estudo DIO. Próximos passos: persistência simples, separar o pacote de imagens em projeto próprio se for concluído e CI para rodar os testes.
