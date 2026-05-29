# Lista 01 — Questão 10: Análise Crítica de Código
# Aluno: Eric Leal  
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Em q10.py: reescreva a função corrigindo os 3 problemas encontrados.
# 
#   def processar_alunos(alunos=[]):
#       aprovados = []
#       for i in range(len(alunos)):
#           if alunos[i]['nota'] >= 7.0:
#               aprovados = aprovados + [alunos[i]['nome']]
#       print(aprovados)
# 
# Em q10_resposta.txt: identifique cada problema e explique por que é um problema.
# Dica: há um problema em: (1) definição da função, (2) como o loop é escrito, (3) como a lista é construída.

# ── Sua solução abaixo ──────────────────────────────────────────────────────
def processar_alunos(alunos=None):
    if alunos is None:
        alunos = []
        
    aprovados = []
    for aluno in alunos:
        if aluno['nota'] >= 7.0:
            aprovados.append(aluno['nome'])
            
    print(aprovados)

    #O código original apresentava três antipadrões: o uso de argumento padrão mutável 
    # (alunos=[]), que gera efeitos colaterais acumulando dados entre chamadas; a 
    # iteração ineficiente via índices (range(len())), que reduz a legibilidade; e
    # a concatenação de listas com o operador +, que prejudica a performance por 
    # recriar a lista na memória a cada ciclo. A correção adota None como padrão, 
    # iteração direta sobre os elementos e o método .append()