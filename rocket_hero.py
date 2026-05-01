import random

# Personagem: classe mãe 
class Personagem:
    def __init__(self, nome, vida, nivel):
        self.__nome = nome
        self.__vida = vida
        self.__nivel = nivel

    def get_nome(self):
        return self.__nome

    def get_vida(self):
        return self.__vida
    
    def get_nivel(self):
        return self.__nivel
    
    def exibir_detalhes(self):
        return f"Nome: {self.get_nome()}\nVida: {self.get_vida()}\nNível: {self.get_nivel()}\n"
    
    def atacar(self, alvo):
        dano = random.randint(self.get_nivel(), self.get_nivel() * 2)
        alvo.receber_ataque(dano)
        print(f"{self.get_nome()} atacou {alvo.get_nome()} e causou {dano} de dano!\n")

    def receber_ataque(self, dano): 
        self.__vida -= dano
        if self.__vida <= 0: 
            self.__vida = 0

# Herói: controlado pelo usuário 
class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        self.__habilidade = habilidade

    def get_habilidade(self):
        return self.__habilidade

    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}Habilidade: {self.get_habilidade()}\n"
    
    def ataque_especial(self, alvo):
        dano = random.randint(self.get_nivel() * 2, self.get_nivel() * 4)
        alvo.receber_ataque(dano)
        print(f"{self.get_nome()} utilizou o ataque especial {self.get_habilidade()} em {alvo.get_nome()} e causou {dano} de dano!\n")

# Inimigo: adversário do usuário  
class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo
    
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}Tipo: {self.get_tipo()}\n"
    
class Jogo:
    """ Classe orquestradora do jogo"""
    def __init__(self):
        self.heroi = Heroi("Hero", 100, 5, "Super Força")
        self.inimigo = Inimigo("Morcego", 100, 5, "Voador")

    def inicia_batalha(self):
        """Gerir a batalha em turnos"""
        print("Iniciando batalha!")
        while self.heroi.get_vida() and self.inimigo.get_vida():
            print("\nDetalhes dos personagens:")
            print(self.heroi.exibir_detalhes())
            print(self.inimigo.exibir_detalhes())
            input("Pressione Enter para atacar...\n")
            escolha = input("Escolha:\n1 - Ataque Normal\n2 - Ataque Especial\n")

            if(escolha == "1"):
                self.heroi.atacar(self.inimigo)
            elif escolha == "2":
                self.heroi.ataque_especial(self.inimigo)
            else:
                print("Escolha inválida! Escolha novamente.\n")

            if self.inimigo.get_vida():
                self.inimigo.atacar(self.heroi)

        if(self.heroi.get_vida() > 0):
            print("Parabéns, você venceu a batalha! :)\n")
        else: 
            print("Você foi derrotado! :(\n")

# Inicia a batalha 
jogo = Jogo()
jogo.inicia_batalha()