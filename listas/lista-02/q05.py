# Lista 02 — Questão 05: Funções de Alta Ordem
# Aluno: Eric Leal
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Em q05.py: escreva aplicar(lista, funcao) que retorna uma nova lista com a
# função aplicada a cada elemento. Demonstre com:
#   (a) função que eleva ao quadrado
#   (b) função que retorna True se o número for par
# 
# Em q05_resposta.txt: explique o que significa dizer que funções são
# 'cidadãs de primeira classe' em Python.

# ── Sua solução abaixo ──────────────────────────────────────────────────────

def aplicar(lista, funcao):
    """Aplica uma função a cada elemento de uma lista e retorna os resultados."""
    return [funcao(elemento) for elemento in lista]

# ── Demonstração ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5]

    # (a) Função que eleva ao quadrado
    quadrados = aplicar(numeros, lambda x: x ** 2)
    print("Quadrados:", quadrados)  # Saída: [1, 4, 9, 16, 25]

    # (b) Função que retorna True se o número for par
    pares = aplicar(numeros, lambda x: x % 2 == 0)
    print("São pares?:", pares)    # Saída: [False, True, False, True, False]


#Dizer que funções são **"cidadãs de primeira classe"** (*First-Class Citizens*) significa que elas são tratadas como qualquer outro tipo de dado ou objeto no Python.

#Na prática, isso nos permite:

#1. Passar funções como argumentos para outras funções (como o parâmetro `funcao` em `aplicar`).
#2. Atribuir funções a variáveis comuns.
#3. Retornar funções como resultado de outras funções.
#4. Guardar funções dentro de coleções (listas, tuplas ou dicionários).