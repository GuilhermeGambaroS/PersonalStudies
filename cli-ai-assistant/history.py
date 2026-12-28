import main


while True:
    mensagem = input("Você: ")

    if mensagem.lower() in ["sair", "exit", "quit"]:
        print("Encerrando a conversa...")
        break

    print("Você digitou:", mensagem)
    main.response(mensagem)