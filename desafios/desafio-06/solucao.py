# Desafio 06 — Bio-Cadastro
# Aluno: Eric Leal
# Data:  29 de maio

# ── Escreva sua solução abaixo ──────────────────────────────────────────────
def main():
    equipe = []

    while True:
        nome = input("Nome do colaborador (or 'sair'): ").strip()
        if nome.lower() == 'sair':
            break
            
        cargo = input("Cargo do colaborador: ").strip()
        
        if nome and cargo:
            colaborador = {"nome": nome, "cargo": cargo}
            equipe.append(colaborador)

    print("\n--- Lista de Colaboradores ---")
    for funcionario in equipe:
        print(f"Funcionário: {funcionario['nome']} | Cargo: {funcionario['cargo']}")

if __name__ == "__main__":
    main()