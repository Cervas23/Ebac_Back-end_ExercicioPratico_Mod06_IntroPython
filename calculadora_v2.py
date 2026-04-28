
operacoes = {
        'soma': lambda num1, num2: num1 + num2,
        'subtração': lambda num1, num2: num1 - num2,
        'divisão': lambda num1, num2: num1 / num2,
        'multiplicação': lambda num1, num2: num1 * num2
    }

def valida_divisor(operacao, num2):
    if operacao == 'divisão':
        while num2 == 0:
            print('Não é possível dividir por zero.')
            num2 = int(input('Digite um número diferente de zero para o divisor: '))
    return num2

def traducao(modo):
    try:
        modo_num = int(modo)
        mapa = {
            1: 'soma',
            2: 'subtração',
            3: 'divisão',
            4: 'multiplicação'
        }
        return mapa.get(modo_num)
        
    except ValueError:
        return modo.lower()

def escolher_operacao():
    print('As operações matemáticas disponíveis são:')
    print('\n'.join(f'{i} - {opcao}' for i, opcao in enumerate(operacoes, start=1)))
    return input('Digite qual operação matemática você deseja: ').lower()

def obter_numeros():
    while True:
        try:
            num1, num2 = input('Digite 2 numeros separados por espaço: ').split()
            return int(num1), int(num2)
        except ValueError:
            print('Valor inválido, tente novamente')

def execucao(operacao, num1, num2):
    funcao = operacoes.get(traducao(operacao))

    if not funcao:
        print('Operação inválida')
        return
    
    num2 = valida_divisor(traducao(operacao), num2)
    try:
        result = funcao(num1, num2)
        print(operacao)
        print(f'O resultado é {result:.3f}' if operacao in ('divisão', '3') else f'O resultado é {result}')
    except ZeroDivisionError as e:
        print(e)

def main():
    ligado = True
    while ligado:
        operacao = escolher_operacao()
        num1, num2 = obter_numeros()
        execucao(operacao, num1, num2)
    
        sair = input('Deseja sair? (s/n): ').lower()
        if sair == 's':
            print('Calculadora desligada')
            ligado = False
        else:
            print('\n--- Reiniciando... ---\n')

if __name__ == '__main__':
    main()