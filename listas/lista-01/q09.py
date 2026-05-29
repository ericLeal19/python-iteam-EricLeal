# Lista 01 — Questão 09: EAFP vs LBYL
# Aluno: Eric Leal  
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Em q09.py: reescreva a função abaixo no estilo EAFP usando try/except.
# 
#   def dividir(a, b):
#       if b != 0:
#           return a / b
#       else:
#           return None
# 
# Em q09_resposta.txt: explique o que significa EAFP e qual versão é mais Pythônica.

# ── Sua solução abaixo ──────────────────────────────────────────────────────
def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    
    #A versão EAFP (com try/except) é considerada a mais Pythônica. A própria documentação
    # oficial do Python incentiva essa abordagem porque ela é mais limpa, legível e costuma 
    # ser mais performática no caminho feliz (onde nenhum erro ocorre), além de evitar 
    # problemas de concorrência (condições de corrida).