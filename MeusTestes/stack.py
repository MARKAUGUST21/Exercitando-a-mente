from collections import deque

# Criou a pilha vazia


pilha = []

# Adicionar elementos na pilha

# Uma lista sempre se comeca do indice 0
pilha.append('Primeiro')
pilha.append('Segundo')
pilha.append('Terceiro')

print("Pilha atual:", pilha[0])

ultimo = pilha.pop() # Remove o ultimo elemento da pilha
pentultimo = pilha.pop() # Remove o penultimo elemento da pilha
antepenultimo = pilha.pop() # Remove o antepenultimo elemento da pilha
print(f'Removido:', ultimo, '/', pentultimo, '/', antepenultimo)

# testando com deque
print("========== DEQUE ==========")
pilha_deque = deque()
pilha_deque.append('Primeiro')
pilha_deque.append('Segundo')
pilha_deque.append('Terceiro')
print("Pilha atual:", pilha_deque[0])


ultimo_deque = pilha_deque.pop() # Remove o ultimo elemento da pilha
pentultimo_deque = pilha_deque.pop() # Remove o penultimo elemento da pil
antepenultimo_deque = pilha_deque.pop() # Remove o antepenultimo elemento da pilha
print(f'Removido:', ultimo_deque, '/', pentultimo_deque, '/', antepenultimo_deque)

print("Pilha atual após remoção:",pilha_deque )