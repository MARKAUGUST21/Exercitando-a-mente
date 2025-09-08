DiaDaSemana = [
    "Domingo",
    "Segunda-feira",
    "Terça-feira",
    "Quarta-feira",
    "Quinta-feira",
    "Sexta-feira",
    "Sábado",
    
]

print("========== DIiAS DA SEMANA ==========")
for i in range(7): # Ira percorrer a lista dos dias da semana
    print(DiaDaSemana[i]) # Irá imprimir os dias da semana um por um

usuario = ['Marcos', 'CBA', '25 ANOS ',
           'ANA ', 'YKK', '30 ANOS ',
           'MICHELE', 'MEDSYSTEM', '24 ANOS '] 
print("========== USUÁRIOS ==========")
for i in range(0, len(usuario), 3): # Percorre a lista de 3 em 3
    nome = usuario[i]
    empresa = usuario[i + 1]
    idade = usuario[i + 2]
    print(f'Nome: {nome} - Empresa: {empresa} - Idade: {idade}')