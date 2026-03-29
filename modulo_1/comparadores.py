# ==    igual
# !=    diferente
# >     maior que (>= maior ou igual)
# <     menor que (<= menor ou igual)
# in    texto existe dentro de outro texto 
# not   verifica o contrário da comparação

# Obs: Se em alguma condição você não quiser fazer nada, você pode simplesmente escrever:
# pass

faturamento_loja = 2500
faturamento_loja_2 = 2500
email = 'email@marcio.com'

print('Programa 1')
if faturamento_loja == faturamento_loja_2:
    print('As lojas faturaram o mesmo valor')
else:
    print('As lojas faturaram valores diferentes')

print('Programa 2')
if email == 'emailmarcio.com':
    print('O email é do Marcio')
else:
    print('O email não é do Marcio')

print('Programa 3')
email_usuario = input('Digite seu email: ')
if not '@' in email_usuario:
    print('O email é inválido')
else:
    #print('O email é válido')
    pass