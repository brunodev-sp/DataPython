"""CLI de estudo do sistema bancário (DIO).

As regras ficam em sistema_bancario.py e são cobertas por testes em
tests/test_sistema_bancario.py. Rode: python "Desafio 03.py"
"""
from sistema_bancario import ContaCorrente, Deposito, PessoaFisica, Saque, ler_valor

MENU = '''
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
=> '''


def main() -> None:
    cliente = PessoaFisica(nome='Cliente de estudo', cpf='000.000.000-00')
    conta = ContaCorrente(numero=1, cliente=cliente)
    cliente.adicionar_conta(conta)
    while True:
        opcao = input(MENU).strip().lower()
        try:
            if opcao == 'd':
                valor = ler_valor(input('Valor do depósito: '))
                cliente.realizar_transacao(conta, Deposito(valor))
                print('Depósito realizado com sucesso!')
            elif opcao == 's':
                valor = ler_valor(input('Valor do saque: '))
                if cliente.realizar_transacao(conta, Saque(valor)):
                    print('Saque realizado com sucesso!')
                else:
                    print('Saque não realizado: saldo, limite de R$ 500 ou limite de 3 saques.')
            elif opcao == 'e':
                print('\n================ EXTRATO ================')
                print(conta.extrato())
                print('==========================================')
            elif opcao == 'q':
                break
            else:
                print('Opção inválida. Use d, s, e ou q.')
        except ValueError as erro:
            print(f'Entrada inválida: {erro}')


if __name__ == '__main__':
    main()
