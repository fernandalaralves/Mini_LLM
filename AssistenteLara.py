class Assistente:
    def __init__(self, nome):
        self.nome = nome
        self.base_respostas = {
            "olá": "Olá, tudo bem? Em que posso ajudar?",
            "oi": "Oi! Como posso te ajudar?",
            "tudo bem?": "Estou ótimo, obrigado por perguntar! E você?",
            "qual seu nome?": f"Meu nome é {nome}, sua assistente virtual!",
            "o que você faz?": "Respondo perguntas com base no que me ensinaram. Pode me ensinar mais!",
            "tchau": "Até logo! Foi bom poder te ajudar.",
        }

    def responder(self, pergunta):
        chave = pergunta.strip().lower()
        if chave in self.base_respostas:
            return f'"{self.base_respostas[chave]}"'
        else:
            return f'"{self.nome} ainda não sabe responder isso. Que tal me ensinar? Use a opção [2]."'

    def adicionar_resposta(self, pergunta, resposta):
        chave = pergunta.strip().lower()
        self.base_respostas[chave] = resposta
        print(f'\n Ótimo! Agora já sei responder "{pergunta}".\n')

    def listar_perguntas(self):
        if not self.base_respostas:
            print("\nAinda não tenho nenhuma pergunta armazenada.\n")
            return
        print(f"\n Perguntas que {self.nome} conhece:")
        for i, pergunta in enumerate(self.base_respostas.keys(), start=1):
            print(f"  {i}. {pergunta.capitalize()}")
        print()


def menu(assistente):
    print(f"\n Bem-vindo! Eu sou {assistente.nome}, sua assistente virtual.\n")
    while True:
        print("=" * 35)
        print("Menu:")
        print("  [1] Fazer pergunta")
        print("  [2] Ensinar nova resposta")
        print("  [3] Listar perguntas")
        print("  [4] Sair")
        print("=" * 35)

        opcao = input("> ").strip()

        if opcao == "1":
            print("\n[1] Fazer Pergunta")
            pergunta = input("> ").strip()
            print(assistente.responder(pergunta))
            print()

        elif opcao == "2":
            print("\n[2] Ensinar Nova Resposta")
            pergunta = input("Qual é a pergunta? > ").strip()
            resposta = input("Qual é a resposta? > ").strip()
            if pergunta and resposta:
                assistente.adicionar_resposta(pergunta, resposta)
            else:
                print("\n Pergunta e resposta não podem ser vazias.\n")

        elif opcao == "3":
            assistente.listar_perguntas()

        elif opcao == "4":
            print(f"\n Encerrando... Até mais!\n")
            break

        else:
            print("\n  Opção inválida. Digite 1, 2, 3 ou 4.\n")


if __name__ == "__main__":
    assistente = Assistente("Lara")
    menu(assistente)