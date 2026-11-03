# Sorteia um aluno entre cinco nomes.
import random
aluno1 = input ('Qual o nome do promeiro aluno?: ')
aluno2 = input ('Qual o nome do segundo aluno?: ')
aluno3 = input ('Qual o nome do terceiro aluno?: ')
aluno4 = input ('Qual o nome do quarto aluno?: ')
aluno5 = input ('Qual o nome do quinto aluno?: ')
alunos = (aluno1, aluno2, aluno3, aluno4, aluno5)
aluno_sorteado = random.choice (alunos)
print (f"\n{'=' * 40}")
print ('Nome sorteado: {}'.format (aluno_sorteado))
