# # Área de acesso 
# codigo = int(input('Digite o código:'))

# match codigo:
#     case 1:
#         print('Acesso à academia')
#     case 2:
#         print('Acesso à piscina')
#     case 3:
#         print('VIP')
#     case 4 | 5:
#         print('Estacionamento')
#     case 6 | 7 | 8:
#         print('Área comum')
#     case 9:
#         print('Área técnica')
        
#     case _:
#         print('Opção inválida!')


# # Área de Acesso
# codigo = int(input('Digite o código:'))

# match codigo:
#     case 1:
#         print('Acesso à academia')
#     case 2:
#         print('Acesso à piscina')
#     case 3:
#         print('VIP')
#     case num if num == 4 or num == 5:
#         print('Estacionamento')
#     case num if 6 <= num <= 8:
#         print('Área comum')
#     case 9:
#         print('Área técnica')
        
#     case _:
#         print('Opção inválida!')

# Verificar maioridade
idade = int(input('Informe a idade:'))

match idade:
    case i if i < 12:
        print('Criança')
    case i if 12 <= i < 18:
        print('Adolescente')
    case i if i >= 18:
        print('Adulto(a)')
    case _:
        print('Valor inválido!')
    

        

