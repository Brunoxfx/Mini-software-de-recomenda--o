from models.perfil import Perfil
from services.recomendador import Recomendador
from services.competencia_loader import carregar_competencias_unicas

def menu():
    perfis = []
    recomendador = Recomendador()
    lista_competencias = carregar_competencias_unicas()

    while True:
        print("\n==== Future Skills Lab ====")
        print("1 - Criar novo perfil")
        print("2 - Ver perfis cadastrados")
        print("3 - Gerar recomendação")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do usuário: ")
            perfil = Perfil(nome)

            print("\nAvalie suas competências de 0 a 10:")
            for comp in lista_competencias:
                while True:
                    try:
                        nivel = int(input(f"{comp.capitalize()}: "))
                        if nivel < 0 or nivel > 10:
                            print("Digite um valor entre 0 e 10!")
                            continue
                        break
                    except ValueError:
                        print("Digite um número válido!")
                
                perfil.adicionar_competencia(comp, nivel)

            perfis.append(perfil)
            print("Perfil criado com sucesso!")

        elif opcao == "2":
            if not perfis:
                print("Nenhum perfil cadastrado.")
            else:
                for p in perfis:
                    print(f"\nPerfil: {p.nome}")
                    p.listar_competencias()

        elif opcao == "3":
            if not perfis:
                print("Nenhum perfil cadastrado.")
                continue

            print("\nEscolha o perfil:")
            for i, p in enumerate(perfis):
                print(f"{i} - {p.nome}")

            escolha = int(input("Número: "))
            perfil = perfis[escolha]

            print("\nRecomendações:")
            rec = recomendador.recomendar(perfil)

            for carreira, score in rec:
                print(f"- {carreira} (Score: {score})")

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

if __name__ == '__main__':
    menu()