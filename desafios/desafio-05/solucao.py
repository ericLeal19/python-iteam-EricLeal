# Desafio 05 — Gerenciador de Compras
# Aluno: Eric Leal
# Data:  29 de maio

# ── Escreva sua solução abaixo ──────────────────────────────────────────────
def main():
    lista_compras = []

    while True:
        entrada = input("Produto (ou 'fim'): ").strip()
        if entrada.lower() == 'fim':
            break
        if entrada:
            lista_compras.append(entrada)

    print("\n--- Lista de Compras ---")
    for item in sorted(lista_compras):
        print(f"- {item}")
        
    print(f"\nTotal de itens: {len(lista_compras)}")

if __name__ == "__main__":
    main()