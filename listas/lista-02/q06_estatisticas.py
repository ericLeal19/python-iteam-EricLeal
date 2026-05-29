# Lista 02 — Questão 06: Módulo de Estatísticas (módulo estatísticas)
# Aluno: Eric Leal
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# q06_estatisticas.py: crie o módulo com as funções:
#   media(dados), mediana(dados), moda(dados), desvio_padrao(dados)
# Todas devem: receber lista de floats, validar que não está vazia
# (lançar ValueError se estiver), retornar resultado arredondado (2 casas).
# Use apenas stdlib (math permitido, não use statistics).
# 
# q06_main.py: importe o módulo e aplique as 4 funções sobre 10 notas
# digitadas pelo usuário.

# ── Sua solução abaixo ──────────────────────────────────────────────────────

### `q06_estatisticas.py`

import math

def _validar_dados(dados):
    """Valida se a lista existe e não está vazia."""
    if not dados:
        raise ValueError("A lista de dados não pode estar vazia.")

def media(dados):
    _validar_dados(dados)
    resultado = sum(dados) / len(dados)
    return round(resultado, 2)

def mediana(dados):
    _validar_dados(dados)
    ordenados = sorted(dados)
    n = len(ordenados)
    meio = n // 2
    
    if n % 2 != 0:
        resultado = ordenados[meio]
    else:
        resultado = (ordenados[meio - 1] + ordenados[meio]) / 2
    return round(resultado, 2)

def moda(dados):
    _validar_dados(dados)
    # Conta a frequência de cada elemento
    frequencias = {}
    for item in dados:
        frequencias[item] = frequencias.get(item, 0) + 1
        
    maior_frequencia = max(frequencias.values())
    
    # Se todos os elementos aparecem o mesmo número de vezes, não há moda
    if len(set(frequencias.values())) == 1 and maior_frequencia == 1 and len(dados) > 1:
        raise ValueError("Não há moda nos dados fornecidos (amodal).")
        
    modas = [k for k, v in frequencias.items() if v == maior_frequencia]
    
    # Retorna a primeira moda encontrada se houver mais de uma (bimodal/multimodal)
    return round(modas[0], 2)

def desvio_padrao(dados):
    _validar_dados(dados)
    n = len(dados)
    if n < 2:
        return 0.0  # Desvio padrão amostral requer ao menos 2 elementos
        
    m = sum(dados) / n
    variancia = sum((x - m) ** 2 for x in dados) / (n - 1)  # Amostral (n - 1)
    return round(math.sqrt(variancia), 2)


### `q06_main.py`

import q06_estatisticas as est

def obter_notas():
    """Lê 10 notas do usuário garantindo entradas válidas."""
    notas = []
    print("Por favor, digite 10 notas válidas:")
    while len(notas) < 10:
        try:
            entrada = input(f"Nota {len(notas) + 1}/10: ")
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("Por favor, insira uma nota entre 0.0 e 10.0.")
        except ValueError:
            print("Entrada inválida. Digite apenas números reais.")
    return notas

def main():
    try:
        notas = obter_notas()
        
        print("\n--- Resultados Estatísticos ---")
        print(f"Notas inseridas: {notas}")
        print(f"Média:           {est.media(notas)}")
        print(f"Mediana:         {est.mediana(notas)}")
        
        try:
            print(f"Moda:            {est.moda(notas)}")
        except ValueError as e:
            print(f"Moda:            {e}")
            
        print(f"Desvio Padrão:   {est.desvio_padrao(notas)}")
        
    except ValueError as e:
        print(f"Erro no processamento: {e}")

if __name__ == "__main__":
    main()
