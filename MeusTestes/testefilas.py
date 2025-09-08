from collections import deque

# Criando a fila 
fila = deque () # vaziop 

# Adicionando itemm na fila 
fila.append ('Item 1') # Adiciona o item no final da fila, comencando do indice 0
fila.append ('Item 2') # Adiciona o item no final da fila, index 1
fila.append ('Item 3') # Adiciona o item no final da fila, index 2

# Removendo itens da fila 

primeiro = fila.popleft() # Remove o primeiro item da fila
print(f'Removido:', primeiro)
print(f'fila: ', fila)