# Desafio 04 — Tabuada Personalizada
# Aluno: (seu nome aqui)
# Data:  (data de entrega)

# ── Escreva sua solução abaixo ──────────────────────────────────────────────
tabuUser = 1
while tabuUser != 0:
    
    tabuUser = int(input("Digite um número:"))
    if tabuUser == 0 : break
    for i in range(10):
        i += 1
        tabu = tabuUser * i
        print(f"{tabu}")
        
