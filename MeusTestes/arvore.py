class Arvore:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

raiz = Arvore(10)
raiz.esquerda = Arvore(5)
raiz.direita = Arvore(15)


# Percurso em pré-ordem !
def pre_ordem(no):
    if no:
        print(no.valor)
        pre_ordem(no.esquerda)
        pre_ordem(no.direita)
        
pre_ordem(raiz)
        
def em_ordem(no):
    if no:
        em_ordem(no.esquerda)
        print(no.valor)
        em_ordem(no.direita)
        
em_ordem = raiz

def pos_ordem(no):
    if no:
        pos_ordem(no.esquerda)
        pos_ordem(no.direita)
        print(no.valor)
        
pos_ordem(raiz)