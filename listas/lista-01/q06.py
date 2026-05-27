# Lista 01 — Questão 06: Validador de Senha
# Aluno: Eric Leal 
# Data:  22 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Escreva um programa que solicite uma senha em loop até que atenda TODOS:
#   1. Mínimo 8 caracteres.
#   2. Pelo menos um dígito (use .isdigit() em cada caractere).
#   3. Pelo menos uma letra maiúscula.
# Para cada tentativa inválida, informe qual critério não foi atendido.
# Ao aceitar: 'Senha válida após X tentativa(s).'

# ── Sua solução abaixo ──────────────────────────────────────────────────────
repeticao = False
i = 0
while repeticao != True:    
    i += 1
    senha = str(input("Digite sua senha: "))
    contem_numero = any(char.isdigit() for char in senha)
    tem_maiuscula = any(char.isupper() for char in senha)

    if len(senha) < 8 : 
        print("Digite uma senha maior: ")  
        continue
    elif contem_numero == False :
        print("Digite uma senha com no mínimo um dígito: ")  
        continue
    elif tem_maiuscula == False:
        print("Digite uma senha com no mínimo uma letra Maiúscula: ")  
        continue
    else: 
        print(f"Senha válida após {i} tentativas")
        repeticao = True