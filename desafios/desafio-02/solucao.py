# Desafio 02 — Calculadora de IMC
# Aluno: Eric Gabriel Silva Leal
# Data:  21 de maio de 2026

# ── Escreva sua solução abaixo ──────────────────────────────────────────────

nameUser = str(input("Digite seu nome:"))

weightUser = float(input("Digite o seu peso:"))

heightUser = float(input("Digite o sua altura:"))

oldUser = weightUser / (heightUser * 2)

print(f'Olá {nameUser}! Seu IMC é: {oldUser:.2f}')

#print(weightUser, heightUser * 2)