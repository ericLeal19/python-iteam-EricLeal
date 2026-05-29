# Desafio 07 — Bio-Calculadora
# Aluno: Eric Leal
# Data:  29 de maio

# ── Escreva sua solução abaixo ──────────────────────────────────────────────
import funcoes_mat

def menu():
    print("\n--- Bio-Calculadora ---")
    print("1. Área do Círculo")
    print("2. Volume de Esfera")
    print("3. Hipotenusa")
    print("4. Sair")
    return input("Escolha uma opção: ").strip()

def main():
    while True:
        opcao = menu()
        
        if opcao == "4":
            print("Encerrando o programa...")
            break
            
        try:
            if opcao == "1":
                r = float(input("Digite o raio do círculo: "))
                res = funcoes_mat.calcular_area_circulo(r)
                print(f"Resultado -> Área: {res:.2f}")
                
            elif opcao == "2":
                r = float(input("Digite o raio da esfera: "))
                res = funcoes_mat.calcular_volume_esfera(r)
                print(f"Resultado -> Volume: {res:.2f}")
                
            elif opcao == "3":
                a = float(input("Digite o Cateto A: "))
                b = float(input("Digite o Cateto B: "))
                res = funcoes_mat.calcular_hipotenusa(a, b)
                print(f"Resultado -> Hipotenusa: {res:.2f}")
                
            else:
                print("Opção inválida! Tente novamente.")
                
        except ValueError as e:
            print(f"Erro: {e}. Digite apenas valores numéricos válidos.")

if __name__ == "__main__":
    main()