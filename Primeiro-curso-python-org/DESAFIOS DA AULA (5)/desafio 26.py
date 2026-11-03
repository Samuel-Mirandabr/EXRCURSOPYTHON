# Sorteia a ordem de apresentação de quatro alunos.
import random
aluno1 = str(input ('Qual o nome do promeiro aluno?: '))
aluno2 = str(input ('Qual o nome do segundo aluno?: '))
aluno3 = str(input ('Qual o nome do terceiro aluno?: '))
aluno4 = str(input ('Qual o nome do quarto aluno?: '))
alunos = (aluno1, aluno2, aluno3, aluno4,)
sorteado = random.sample (alunos, 4)
print (f"\n{'=' * 40}")
print ('A ordem da apresentação desses alunos são:')
print ('Primeiro: {}'.format (sorteado[0]))
print ('Segundo: {}'.format (sorteado[1]))
print ('Terceiro: {}'.format (sorteado[2]))
print ('Quarto: {}'.format (sorteado[3]))
