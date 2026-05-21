# Desafio 03 — Sistema de Multas
# Aluno: Eric Gabriel Silva Leal
# Data:  21 de maio de 2026

# ── Escreva sua solução abaixo ──────────────────────────────────────────────
speedUser = int(input("Digite a velocidade atual:"))

if speedUser > 80 :
    print("Multado! Você excedeu o limite de 80km/h")
    multaUser = (speedUser - 80) * 7
    print(f"O valor da sua multa é: R$ {multaUser},00.")
else : print("Boa viagem! Dirija com segurança")
