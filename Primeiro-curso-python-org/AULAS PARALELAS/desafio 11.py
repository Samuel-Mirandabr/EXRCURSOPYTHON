# Encontra o menor entre quatro números.
n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
n3 = int(input('Digite outro número: '))
n4 = int(input('Digite outro número: '))
menor = n1
if (n2 < menor):
    menor = n2
if (n3 < menor):
    menor = n3
if (n4 < menor):
    menor = n4
print ('O menor número entre eles é o ',menor)        
