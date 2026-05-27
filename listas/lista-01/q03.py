# Lista 01 — Questão 03: Ficha de Cadastro
# Aluno: Eric
# Data:  21 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Solicite: nome completo, CPF (str), ano de nascimento (int), altura (float).
# O programa deve:
#   1. Calcular e exibir a idade em 2026.
#   2. Exibir todos os dados com f-string e tipos corretos.
#   3. Tratar com try/except o caso em que o ano não seja um número.
# Explique em comentário: por que float para altura e não int?

# ── Sua solução abaixo ──────────────────────────────────────────────────────
name = str(input("Digite seu Nome Completo: "))
cpf = str(input("Digite seu CPF: "))
repeticao = False

while repeticao != True:
    try :
        nasc = int(input("Digite seu ano de nascimento: "))
        repeticao = True

    except ValueError:
      print("Digite apenas Números! ")

alt = float(input("Digite sua altura: "))

print("Os dados que você inserião são do tipo: ")
print(type(name))
print(type(cpf))
print(type(nasc))
print(type(alt))

# Não é possível inserir número fracionados como 1.75 metros em variáveis
# que recebem o input como "int" de inteiro. Logo a altura precisa estar
# como float.