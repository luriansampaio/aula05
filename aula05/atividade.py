# nota = float(input ('Digite aqui a sua nota:'))

# if nota >= 8:
#     print('Você está aprovado(a)!')
# else:
#     print('Você está reprovado(a)!')

#     nota = float(input('Insira aqui a sua nota:'))

#     if nota < 8:
#         print('Você está reprovado(a)!')
#     else:
#         print('Você está aprovado(a)!')

#         nota = float(input('Digite aqui a sua nota:'))

# nota = float(input ('Digite aqui a sua nota:'))        
# if nota >= 8:
#             print('Você está aprovado(a)!')
# elif nota > 5 and nota < 7.9:
#             print('Você está de recuperação!') 
# else:
#             print('Você está reprovado(a)!')    

# Verificação de números

numero = float(input('Informe o número:'))

match numero:
    case n if n < 0:
        print('negativo')
    case n if n > 0:
        print('positivo')
    case n if n == 0:
        print('neutro')
    case _:
        print('Valor inválido!')
    
        
        
        

