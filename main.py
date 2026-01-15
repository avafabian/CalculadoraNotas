# Sistema de Avaliação Escolar
# Desenvolvido em Python
# Calcula a média e define a situação do aluno

print('Olá professor, seja bem-vindo! Aqui iremos calcular a média de seus alunos com base em suas notas')

nome= input('Digite o nome do aluno: ')
mediaaprova = float(input('Digite a média mínima para aprovação: '))
mediarecuperacao= float(input('Digite a média para o aluno ir para recuperação: '))

if mediarecuperacao >= mediaaprova:
    print('Erro: a média de recuperação deve ser menor que a média de aprovação.')

nota1 = float(input('Digite a nota da primeira avaliação: '))
nota2 = float(input('Digite a nota da segunda avaliação: '))


if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10:
    print('Erro: As notas devem estar entre 0 e 10!')
else:
    media = (nota1 + nota2) / 2
    print('A média de {}, é {:.1f}'.format(nome, media))

    if media >= mediaaprova:
        print('{} foi aprovado por média'.format(nome))
    elif media >= mediarecuperacao:
        print('{} não teve nota suficiente para ser aprovado por média e deve seguir para a recuperação'.format(nome))

    else:
        print('{} infelizmente não atingiu a nota mínima e deve ser reprovado!'.format(nome))



