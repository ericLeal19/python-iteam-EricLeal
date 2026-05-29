from candidatos import Candidato, Eleitor
from relatorio import gerar_apuracao

class Urna:
    def __init__(self):
        self.__candidatos = {}
        self.__eleitores = {}
        self.__votos_validos = 0

    def cadastrar_candidato(self, candidato):
        self.__candidatos[candidato.numero] = candidato

    def cadastrar_eleitor(self, eleitor):
        self.__eleitores[eleitor.id_eleitor] = eleitor

    def votar(self):
        id_eleitor = input("\nID do Eleitor (ou 'sair'): ").strip()
        if id_eleitor.lower() == 'sair':
            return False
        
        try:
            eleitor = self.__eleitores.get(id_eleitor)
            if not eleitor:
                raise ValueError("Eleitor não cadastrado.")
            if eleitor.ja_votou:
                raise ValueError("Este eleitor já votou.")
            
            print("\n--- Candidatos ---")
            for c in self.__candidatos.values():
                print(c)
            
            num_candidato = int(input("\nNúmero do candidato: "))
            candidato = self.__candidatos.get(num_candidato)
            if not candidato:
                raise ValueError("Candidato inválido.")
            
            # Registra o voto garantindo o sigilo
            candidato.registrar_voto()
            eleitor.registrar_participacao()
            self.__votos_validos += 1
            print("Voto registrado com sucesso!")
            
        except ValueError as e:
            print(f"Erro: {e}")
            
        return True

    def apurar(self):
        gerar_apuracao(self.__candidatos, self.__votos_validos)


if __name__ == "__main__":
    urna = Urna()
    
    # Base de dados inicial
    urna.cadastrar_candidato(Candidato(10, "Alan Turing", "PC"))
    urna.cadastrar_candidato(Candidato(20, "Ada Lovelace", "PA"))
    urna.cadastrar_candidato(Candidato(30, "Grace Hopper", "PComp"))
    
    urna.cadastrar_eleitor(Eleitor("111", "Eleitor Um"))
    urna.cadastrar_eleitor(Eleitor("222", "Eleitor Dois"))
    urna.cadastrar_eleitor(Eleitor("333", "Eleitor Três"))
    
    # Loop principal
    print("=== URNA ELETRÔNICA INICIADA ===")
    while urna.votar():
        pass
        
    urna.apurar()