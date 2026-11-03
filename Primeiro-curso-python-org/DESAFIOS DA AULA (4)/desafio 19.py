# Separa e mostra os algarismos de um número.
numero = int(input('Digite um número: '))
u = numero // 1 % 10
d = numero // 10 % 10
c = numero // 100 % 10
m = numero // 1000 % 10
print(f'A unidade desse número é:{u}')
print(f'A dezena desse número é:{d}')
print(f'A centena desse número é:{c}')
print(f'A milhar desse número é:{m}')
