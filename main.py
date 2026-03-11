notas = []

while True:
    print('-'*30)
    print('    Gerenciador de notas')
    print('-'*30)
    print('1 - Adicionar nota')
    print('2 - Ver notas')
    print('3 - Ver média')
    print('4 - Ver maior nota')
    print('5 - Ver menor nota')
    print('6 - Sair do sistema')
    opcao = int(input('Digite o número da opção desejada:'))
    if opcao == 1:
        nota = float(input('Digite a nota:'))
        if nota >= 0 and nota <= 10.0:
            notas.append(nota)
            print('Nota adicionada com sucesso.')
        else:
            print('Erro na nota tente novamente.')
            continue
    elif opcao == 2:
        q = len(notas)
        if q == 0:
            print(f'Sem notas adicionadas a lista.')
        else:
            print(f'Vendo notas.\n{notas}')
    elif opcao == 3:
        if len(notas) == 0:
            print('Sem notas adiconadas, tente novamente.')
            continue
        else:
            print(f'A média das notas é {sum(notas) / len(notas)}')
    elif opcao == 4:
        if len(notas) == 0:
            print('Sem notas adicionadas, tente novamente.')
        else:
            print(f'A maior nota é {max(notas)}')
    elif opcao == 5:
        if len(notas) == 0:
            print('Sem notas adicionadas, tente novamente.')
        else:
            print(f'A menor nota é {min(notas)}')
    elif opcao == 6:
        print(f'Encerrando sistema ...')
        break
    else:
        print('Opção inválida tente novamente.')
        continue