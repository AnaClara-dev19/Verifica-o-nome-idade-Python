print('idade e nome')
print()#pular linha

#Objetivos do código: Não permitir nome vazio; Verificar se a idade é maior ou igual a 18; Mostrar uma mensagem adequada para cada caso
nome=input('digite seu nome: ')
idade=int(input('digite sua idade: '))

if nome !='':
  print()
  print('Nome cadastrado com sucesso!')
else:
  print('Ops, nome não pode ser vazio')

if idade>=18:
  print('Perfeito! sua idade é maior ou igual a 18')
else:
  print('Ops, sua idade é menor que 18 anos')

