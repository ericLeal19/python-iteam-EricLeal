# Lista 02 — Questão 08: Herança e Polimorfismo
# Aluno: Eric Leal
# Data:  29 de maio

# ── Enunciado ───────────────────────────────────────────────────────────────
# Implemente:
#   - Funcionario(nome, salario): calcular_bonus() → 10% do salário
#   - Gerente(departamento): bônus = 20%
#   - Estagiario(curso): bônus = 5%
# Crie lista com objetos dos 3 tipos, itere exibindo nome e bônus.
# Explique em comentário: por que o Python chama a versão correta de
# calcular_bonus() sem você verificar o tipo do objeto?

# ── Sua solução abaixo ──────────────────────────────────────────────────────
# ── Classes ─────────────────────────────────────────────────────────────────

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = float(salario)

    def calcular_bonus(self):
        """Retorna o bônus padrão de 10%."""
        return self.salario * 0.10


class Gerente(Funcionario):
    def __init__(self, nome, salario, departamento):
        super().__init__(nome, salario)
        self.departamento = departamento

    def calcular_bonus(self):
        """Sobrescreve para retornar bônus de 20%."""
        return self.salario * 0.20


class Estagiario(Funcionario):
    def __init__(self, nome, salario, curso):
        super().__init__(nome, salario)
        self.curso = curso

    def calcular_bonus(self):
        """Sobrescreve para retornar bônus de 5%."""
        return self.salario * 0.05


# ── Código Principal (Demonstração) ─────────────────────────────────────────

if __name__ == "__main__":
    # Criação da lista com os três tipos de funcionários
    equipe = [
        Funcionario("Ana Silva", 3000.00),
        Gerente("Carlos Souza", 8000.00, "T.I."),
        Estagiario("Bruno Lima", 1500.00, "Ciência da Computação")
    ]

    print("--- Relatório de Bônus ---")
    # Iteração sobre a lista exibindo nome e bônus
    for func in equipe:
        print(f"Nome: {func.nome:<15} | Bônus: R$ {func.calcular_bonus():.2f}")

    # ── Explicação Teórica ──────────────────────────────────────────────────
    # O Python chama a versão correta de calcular_bonus() sem checagem de tipo
    # manual por conta do POLIMORFISMO e do mecanismo de DUCK TYPING (Tipagem
    # Dinâmica).
    #
    # Em tempo de execução, o interpretador avalia o objeto real contido na
    # variável 'func'. Se o método existe no ciclo de vida daquele objeto específico,
    # ele é disparado diretamente. Não importa a classe declarada, mas sim o
    # comportamento que o objeto possui ("se anda como pato e voa como pato, é um
    # pato"). Isso elimina a necessidade de condicionais 'if/else' complexos para
    # validar os tipos.