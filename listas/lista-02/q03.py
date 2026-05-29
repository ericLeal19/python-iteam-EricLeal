# Lista 02 — Questão 03: Sistema de Inventário
# Aluno: Eric Leal
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Implemente com lista de dicionários:
#   1. adicionar_produto(inventario, nome, codigo, quantidade, preco)
#   2. buscar_por_codigo(inventario, codigo)  → produto ou None
#   3. listar_abaixo_do_minimo(inventario, minimo)
#   4. valor_total(inventario)  → soma de quantidade × preço
# Use funções para cada operação. Demonstre as 4 no código principal.

# ── Sua solução abaixo ──────────────────────────────────────────────────────
# ── Implementação das Funções ───────────────────────────────────────────────

def adicionar_produto(inventario, nome, codigo, quantidade, preco):
    """Adiciona um novo produto (dicionário) ao inventário (lista)."""
    produto = {
        "nome": nome,
        "codigo": codigo,
        "quantidade": quantidade,
        "preco": preco
    }
    inventario.append(produto)


def buscar_por_codigo(inventario, codigo):
    """Retorna o produto correspondente ao código ou None se não encontrar."""
    for produto in inventario:
        if produto["codigo"] == codigo:
            return produto
    return None


def listar_abaixo_do_minimo(inventario, minimo):
    """Retorna uma lista de produtos com quantidade estritamente menor que o mínimo."""
    return [prod for prod in inventario if prod["quantidade"] < minimo]


def valor_total(inventario):
    """Calcula a soma do valor total de todos os itens (quantidade × preço)."""
    return sum(prod["quantidade"] * prod["preco"] for prod in inventario)


# ── Código Principal (Demonstração) ─────────────────────────────────────────

if __name__ == "__main__":
    # Inicialização do inventário
    meu_inventario = []

    # 1. Demonstrando: adicionar_produto
    adicionar_produto(meu_inventario, "Teclado Mecânico", "A101", 15, 250.00)
    adicionar_produto(meu_inventario, "Mouse Gamer", "B202", 4, 120.00)
    adicionar_produto(meu_inventario, "Monitor 24'", "C303", 2, 850.00)
    adicionar_produto(meu_inventario, "Mousepad XL", "D404", 20, 60.00)

    print("--- Inventário Inicial Criado ---")

    # 2. Demonstrando: buscar_por_codigo
    print("\n2. Buscando produto 'B202':")
    prod_encontrado = buscar_por_codigo(meu_inventario, "B202")
    print(prod_encontrado)

    print("\nBuscando produto inexistente 'X999':")
    print(buscar_por_codigo(meu_inventario, "X999"))

    # 3. Demonstrando: listar_abaixo_do_minimo
    limite_minimo = 5
    print(f"\n3. Produtos abaixo do estoque mínimo ({limite_minimo} unidades):")
    itens_alerta = listar_abaixo_do_minimo(meu_inventario, limite_minimo)
    for item in itens_alerta:
        print(f"- {item['nome']} (Qtd: {item['quantidade']})")

    # 4. Demonstrando: valor_total
    total_financeiro = valor_total(meu_inventario)
    print(f"\n4. Valor total financeiro do inventário: R$ {total_financeiro:,.2f}")