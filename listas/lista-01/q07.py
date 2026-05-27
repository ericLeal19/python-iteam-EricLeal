# Lista 01 — Questão 07: Progressão e Análise
# Aluno: Eric Gabriel
# Data:  22 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Leia 10 notas (0.0–10.0) com validação (try/except + while para inválidas).
# Exiba: maior nota, menor nota, média, quantidade acima da média e
# classificação (Aprovado ≥ 7.0, Recuperação ≥ 5.0, Reprovado).
# Explique em comentários por que escolheu for ou while em cada parte.

# ── Sua solução abaixo ──────────────────────────────────────────────────────
rep = False
notas = []
quant = 1
print("Digite 10 notas: ")

# JUSTIFICATIVA WHILE: Escolhi o 'while' aqui para repetir o bloco até que a 
# condição (ter 10 notas válidas salvas na lista) seja totalmente atendida.
while rep != True:
    try:
        nota = float(input(f"Digite a {quant}º nota: "))
        
        # Correção: Validação exigida pelo enunciado (0.0 a 10.0)
        if 0.0 <= nota <= 10.0:
            notas.append(nota)
            print("")
            quant += 1
        else:
            print("Erro: A nota deve ser entre 0.0 e 10.0!")
            print("")
            
        # Sua lógica de parada: quando atingir a 11ª repetição (leu 10), encerra
        if quant == 11: 
            rep = True
            
    except ValueError:
        # Correção: Mudado de "inteiros" para "números", pois nota usa float
        print("Digite apenas números válidos!!")
        print("")


media = sum(notas) / len(notas)

quantidade_acima = sum(1 for nota in notas if nota > media)

print(f"Maior nota: {max(notas)}")
print(f"Menor nota: {min(notas)}")
print(f"Média da turma: {media:.2f}")
print(f"Quantidade de notas acima da média: {quantidade_acima}")

print("\n--- Classificação Individual ---")

# JUSTIFICATIVA FOR: Escolhi o 'for' aqui porque é a estrutura ideal para 
# percorrer sequencialmente todos os elementos de uma lista já existente.
for nota in notas:
    if nota >= 7.0:
        situacao = "Aprovado"
    elif nota >= 5.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
    
    print(f"Nota: {nota} -> Status: {situacao}")
