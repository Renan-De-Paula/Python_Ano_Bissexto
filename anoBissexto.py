# Importa a classe 'date' do módulo 'datetime' para acessar a data atual
from datetime import date

# Solicita ao usuário que digite um ano. Se digitar 0, analisará o ano atual.
ano = int(input("Digite o ano que deseja: Coloque 0 para analisar o ano atual: "))

# Se o usuário digitou 0, pega o ano atual usando date.today().year
if ano == 0:
    ano = date.today().year

# Verifica se o ano é bissexto:
# - Divisível por 4 e não por 100 OU divisível por 400
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print("O ano {} é Bissexto".format(ano))
else:
    print("O ano {} não é Bissexto".format(ano))
