# Lista 02 — Questão 09: Encapsulamento e Propriedades
# Aluno: Eric Leal
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Em q09.py — classe Produto com:
#   1. __preco via @property com validação (preço > 0)
#   2. __estoque com getter, repor(qtd) e vender(qtd) — ValueError se sem estoque
#   3. __str__ informativo e __repr__ para debug
# Demonstre: criação, vendas, reposição e tentativa de venda além do estoque.
# 
# Em q09_resposta.txt: explique a diferença entre _atributo e __atributo em Python.

# ── Sua solução abaixo ──────────────────────────────────────────────────────

### q09.py

class Produto:
    def __init__(self, nome, preco, estoque_inicial=0):
        self.nome = nome
        self.preco = preco  # Aciona o setter para validação
        if estoque_inicial < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = estoque_inicial

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, novo_preco):
        if novo_preco <= 0:
            raise ValueError("O preço deve ser maior que zero.")
        self.__preco = novo_preco

    @property
    def estoque(self):
        return self.__estoque

    def repor(self, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser positiva.")
        self.__estoque += quantidade

    def vender(self, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser positiva.")
        if quantidade > self.__estoque:
            raise ValueError("Estoque insuficiente.")
        self.__estoque -= quantidade

    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f} ({self.__estoque} un)"

    def __repr__(self):
        return f"Produto('{self.nome}', {self.preco}, {self.__estoque})"


# ── Demonstração ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    try:
        p = Produto("Notebook", 3500.00, 10)
        print("Criado:", p)
        print("Debug (repr):", repr(p))

        p.vender(3)
        print("Após venda de 3:", p)

        p.repor(5)
        print("Após repor 5:", p)

        print("Tentando vender 15...")
        p.vender(15)
    except ValueError as e:
        print("Erro:", e)


### `q09_resposta.txt`

#_atributo` (Um underline):** É apenas uma convenção indicando que o membro é de uso interno. O Python não bloqueia o acesso externo, servindo apenas como aviso para o programador.
#__atributo` (Dois underlines):** Ativa o *Name Mangling* (desfiguração de nomes). O Python altera o nome interno do atributo para `_NomeDaClasse__atributo` para evitar conflitos acidentais em heranças, dificultando o acesso direto externo.