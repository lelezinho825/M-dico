from random import choice

# Cria uma classe
class Medico:
    def __init__(self):
        print('Seu trabalho é ser médico!')
        print()

    def CriarDoencas(self):
        doencas = ['covid', 'cancer', 'gripe', 'febre', 'dengue']
        self.doencaEscolhida = choice(doencas)

    def Intro(self):
        nomes = ['Maria', 'Jose', 'Carlos', 'Sandra', 'Cristina']
        self.nomeEscolhido = choice(nomes)
        idades = [49, 67, 32, 88, 91, 7]
        self.idadeEscolhida = choice(idades)
        print(f'Nome: {self.nomeEscolhido}')
        print(f'Idade: {self.idadeEscolhida}')
        print(f'Doença: {self.doencaEscolhida}')
        print()

    def Curar(self):
        print('Escolha o tratamento:')
        print('1 - Hidratação')
        print('2 - Nenhum')
        print('3 - Banho')
        print('4 - Medicamentos')
        print()
        self.escolha = int(input('Digite o número da sua escolha: '))

    def Verificar(self):
        # Dicionário com as curas corretas
        curas = {
            'covid': 1,
            'cancer': 2,
            'gripe': 2,
            'febre': 3,
            'dengue': 4
        }

        if self.escolha == curas[self.doencaEscolhida]:
            print('✅ Acertou! O paciente foi curado!')
        else:
            print('❌ Demitido! Você errou o tratamento!')

# Começa o jogo
classe = Medico()  # ← precisa dos parênteses para criar o objeto
classe.CriarDoencas()
classe.Intro()
classe.Curar()
classe.Verificar()
