import pytest

from sistema_bancario import ContaCorrente, Deposito, PessoaFisica, Saque, ler_valor


@pytest.fixture
def conta():
    cliente = PessoaFisica(nome='Cliente Teste', cpf='000.000.000-00')
    conta = ContaCorrente(numero=1, cliente=cliente)
    cliente.adicionar_conta(conta)
    return conta


def test_deposito_aumenta_saldo(conta):
    assert conta.depositar(100) is True
    assert conta.saldo == 100


@pytest.mark.parametrize('valor', [0, -10, '100', None])
def test_deposito_invalido(conta, valor):
    with pytest.raises(ValueError):
        conta.depositar(valor)


def test_saque_com_saldo(conta):
    conta.depositar(200)
    assert conta.sacar(50) is True
    assert conta.saldo == 150


def test_saque_sem_saldo(conta):
    assert conta.sacar(10) is False
    assert conta.saldo == 0


def test_saque_acima_do_limite(conta):
    conta.depositar(1000)
    assert conta.sacar(501) is False
    assert conta.saldo == 1000


def test_limite_de_saques(conta):
    conta.depositar(1000)
    assert conta.sacar(10) is True
    assert conta.sacar(10) is True
    assert conta.sacar(10) is True
    assert conta.sacar(10) is False


def test_extrato_lista_movimentacoes_e_saldo(conta):
    conta.depositar(100)
    conta.sacar(30)
    extrato = conta.extrato()
    assert 'Depósito: R$ 100.00' in extrato
    assert 'Saque: R$ 30.00' in extrato
    assert 'Saldo: R$ 70.00' in extrato


def test_extrato_vazio(conta):
    assert 'Nenhuma movimentação' in conta.extrato()


def test_transacoes_pelo_cliente(conta):
    cliente = conta.cliente
    assert cliente.realizar_transacao(conta, Deposito(80)) is True
    assert cliente.realizar_transacao(conta, Saque(20)) is True
    assert conta.saldo == 60


def test_ler_valor_aceita_virgula():
    assert ler_valor('100,50') == 100.50


@pytest.mark.parametrize('texto', ['abc', '', '-5', '0'])
def test_ler_valor_invalido(texto):
    with pytest.raises(ValueError):
        ler_valor(texto)
