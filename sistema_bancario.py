"""Sistema bancário de estudo (DIO) — POO com validação.

Sem persistência e sem dinheiro real: apenas regras em memória
para depósito, saque, limite diário e extrato, testáveis com pytest.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


def validar_valor(valor: float) -> float:
    """Garante valor numérico positivo; levanta ValueError caso contrário."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError('Valor deve ser numérico.')
    if valor <= 0:
        raise ValueError('Valor deve ser maior que zero.')
    return float(valor)


def ler_valor(texto: str) -> float:
    """Converte texto do usuário (aceita vírgula) em valor positivo."""
    try:
        valor = float(str(texto).strip().replace(',', '.'))
    except (TypeError, ValueError):
        raise ValueError('Informe um número válido, ex.: 100 ou 100,50.') from None
    return validar_valor(valor)


class Transacao(ABC):
    @abstractmethod
    def registrar(self, conta: 'Conta') -> bool:
        ...


@dataclass
class Deposito(Transacao):
    valor: float

    def registrar(self, conta: 'Conta') -> bool:
        return conta.depositar(self.valor)


@dataclass
class Saque(Transacao):
    valor: float

    def registrar(self, conta: 'Conta') -> bool:
        return conta.sacar(self.valor)


@dataclass
class Historico:
    transacoes: list[dict] = field(default_factory=list)

    def adicionar(self, tipo: str, valor: float) -> None:
        self.transacoes.append({
            'tipo': tipo,
            'valor': float(valor),
            'data': datetime.now().strftime('%d/%m/%Y %H:%M'),
        })

    def extrato(self, saldo: float) -> str:
        if not self.transacoes:
            linhas = ['Nenhuma movimentação realizada.']
        else:
            linhas = [
                f"{t['data']} - {t['tipo']}: R$ {t['valor']:.2f}"
                for t in self.transacoes
            ]
        linhas.append(f'Saldo: R$ {saldo:.2f}')
        return '\n'.join(linhas)


@dataclass
class Conta:
    numero: int
    cliente: 'Cliente'
    saldo: float = 0.0
    limite: float = 500.0
    limite_saques: int = 3
    agencia: str = '0001'
    historico: Historico = field(default_factory=Historico)
    _saques_realizados: int = 0

    def depositar(self, valor: float) -> bool:
        valor = validar_valor(valor)
        self.saldo += valor
        self.historico.adicionar('Depósito', valor)
        return True

    def sacar(self, valor: float) -> bool:
        valor = validar_valor(valor)
        if valor > self.saldo:
            return False
        if valor > self.limite:
            return False
        if self._saques_realizados >= self.limite_saques:
            return False
        self.saldo -= valor
        self._saques_realizados += 1
        self.historico.adicionar('Saque', valor)
        return True

    def extrato(self) -> str:
        return self.historico.extrato(self.saldo)


@dataclass
class ContaCorrente(Conta):
    pass


@dataclass
class Cliente:
    nome: str
    contas: list[Conta] = field(default_factory=list)

    def adicionar_conta(self, conta: Conta) -> None:
        self.contas.append(conta)

    def realizar_transacao(self, conta: Conta, transacao: Transacao) -> bool:
        return transacao.registrar(conta)


@dataclass
class PessoaFisica(Cliente):
    cpf: str = ''
    data_nascimento: str = ''
