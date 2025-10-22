
print("Seja bem vindo ao nosso quiz")
usuario = ""
tema = 0
# valida se o usuario está usando s ou n como resposta atraves de um laço while( usado pelo fato de não ter um valor pré estabelecido)
nome = input("digite seu nome: ")
while usuario not in ["S","N"]:
    
    usuario = input(f" {nome}, Você quer participar? (S/N): ").upper().strip()
    if usuario == "N":
        quit()
    if usuario not in ["S","N"]:
       print("digite um valor valido")
#valida se o usuario colocou um tema valido, atraves das opções que foram dadas a ele pelo int tema
while tema not in [1,2,3]:
    tema = int(input("Qual tema você quer jogar? \n(1)Videogames \n(2)Filmes/Series \n(3)Futebol: "))
    if tema not in [1,2,3]:
        print("digite um tela valido")

# caso seja N, o quiz não inicia


# feedback que o quiz tá iniciando
print("começando o quiz")

# armazena os pontos do usuario
pontos = 0

# tema videogame
if tema == 1:
    print("Tema: Videogame")
    
    print("1. Quem criou o Minecraft? \n (A) Rockstar Games \n (B) Mojang \n (C) Ubisoft")
    resposta1 = input("Digite a resposta: ").upper().strip()
    while resposta1 not in ["A", "B", "C"]:
        resposta1 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta1 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("2. Quem criou o GTA? \n (A) Rockstar Games \n (B) Mojang \n (C) Ubisoft")
    resposta2 = input("Digite a resposta: ").upper().strip()
    while resposta2 not in ["A", "B", "C"]:
        resposta2 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta2 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("3. Quem é o protagonista de Minecraft? \n (A) CJ \n (B) Steve \n (C) Kratos")
    resposta3 = input("Digite a resposta: ").upper().strip()
    while resposta3 not in ["A", "B", "C"]:
        resposta3 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta3 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("4. Qual é o nome do protagonista de 'The Legend of Zelda'? \n (A) Link \n (B) Zelda \n (C) Ganondorf")
    resposta4 = input("Digite a resposta: ").upper().strip()
    while resposta4 not in ["A", "B", "C"]:
        resposta4 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta4 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("5. Qual estúdio desenvolveu 'The Witcher 3'? \n (A) CD Projekt Red \n (B) Bethesda \n (C) Bioware")
    resposta5 = input("Digite a resposta: ").upper().strip()
    while resposta5 not in ["A", "B", "C"]:
        resposta5 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta5 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("6. Qual foi o primeiro console de mesa da Nintendo? \n (A) Atari 2600 \n (B) SNES \n (C) NES")
    resposta6 = input("Digite a resposta: ").upper().strip()
    while resposta6 not in ["A", "B", "C"]:
        resposta6 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta6 == "C":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("7. 'Counter-Strike' surgiu originalmente como um mod de qual jogo? \n (A) Half-Life \n (B) Quake III \n (C) Doom")
    resposta7 = input("Digite a resposta: ").upper().strip()
    while resposta7 not in ["A", "B", "C"]:
        resposta7 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta7 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("8. Em que jogo surgiu pela primeira vez o personagem 'Solid Snake'? \n (A) Metal Gear Solid \n (B) Metal Gear \n (C) Snake Eater")
    resposta8 = input("Digite a resposta: ").upper().strip()
    while resposta8 not in ["A", "B", "C"]:
        resposta8 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta8 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("9. Qual desses jogos é conhecido por sua dificuldade e foi criado pela FromSoftware? \n (A) Elden Ring \n (B) God of War \n (C) Devil May Cry")
    resposta9 = input("Digite a resposta: ").upper().strip()
    while resposta9 not in ["A", "B", "C"]:
        resposta9 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta9 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("10. Qual desses jogos é exclusivo do PlayStation? \n (A) The Last of Us \n (B) God of War Ragnarök \n (C) Bloodborne")
    resposta10 = input("Digite a resposta: ").upper().strip()
    while resposta10 not in ["A", "B", "C"]:
        resposta10 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta10 == "C":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")


    if pontos <= 2:
        print(f"{nome}, sua pontuação foi {pontos}/10, tente outra vez, você ainda é noob")
    elif pontos > 2 and pontos < 10:
        print(f"{nome}, sua pontuação foi {pontos}/10, quase lá")
    else:
        print(f"uau {nome}, você é pro player, fez pontuação maxima")
#tema cinema

elif tema == 2:
    print("1. Nos filmes de Harry Potter qual o nome da escola em que ele estuda? \n (A) Hogwarts \n (B) Uagatou \n (C) Instituto Durmstrang")
    resposta1 = input("Digite a resposta: ").upper().strip()
    while resposta1 not in ["A", "B", "C"]:
        resposta1 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta1 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("2. Qual a casa que o Harry Potter foi escolhido em Hogwarts? \n (A) Grifinoria \n (B) Sonserina \n (C) Lufa-Lufa")
    resposta2 = input("Digite a resposta: ").upper().strip()
    while resposta2 not in ["A", "B", "C"]:
        resposta2 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta2 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("3. Qual dos filmes abaixo não tem continuação? \n (A) Gente Grande \n (B) Gigantes de Aço \n (C) Alvin e os Esquilos")
    resposta3 = input("Digite a resposta: ").upper().strip()
    while resposta3 not in ["A", "B", "C"]:
        resposta3 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta3 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("4. Qual dos filmes a seguir tem recorde de maior bilheteria no cinema? \n (A) Avatar \n (B) Vingadores Ultimato \n (C) Velozes e Furiosos 10")
    resposta4 = input("Digite a resposta: ").upper().strip()
    while resposta4 not in ["A", "B", "C"]:
        resposta4 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta4 == "A":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("5. Qual ator é o protagonista do filme Titanic? \n (A) Brad Pitt \n (B) Paul Walker \n (C) Leonardo DiCaprio")
    resposta5 = input("Digite a resposta: ").upper().strip()
    while resposta5 not in ["A", "B", "C"]:
        resposta5 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta5 == "C":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("6. Qual foi o filme que ganhou o Oscar de 2025? \n (A) Ainda Estou Aqui \n (B) Anora \n (C) 1917")
    resposta6 = input("Digite a resposta: ").upper().strip()
    while resposta6 not in ["A", "B", "C"]:
        resposta6 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta6 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("7. Qual o nome do vilão em 'Vingadores: Guerra Infinita'? \n (A) Loki \n (B) Thanos \n (C) Ultron")
    resposta7 = input("Digite a resposta: ").upper().strip()
    while resposta7 not in ["A", "B", "C"]:
        resposta7 = input("Resposta inválida. Digite novamente (A, B ou C): ").upper().strip()
    if resposta7 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("8. Qual obra dos games foi adaptada para live action? \n (A) Donkey Kong \n (B) Grand Theft Auto \n (C) Super Mario")
    resposta8 = input("Digite a resposta: ").upper().strip()
    while resposta8 not in ["A", "B", "C"]:
        resposta8 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta8 == "C":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("9. Qual ator é o protagonista do filme 'Brilho Eterno de uma Mente sem Lembranças' que interpreta o Joel? \n (A) Brad Pitt \n (B) Jim Carrey \n (C) Leonardo DiCaprio")
    resposta9 = input("Digite a resposta: ").upper().strip()
    while resposta9 not in ["A", "B", "C"]:
        resposta9 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta9 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    print("10. Qual ator é o protagonista da série 'The Last of Us' que interpreta o Joel? \n (A) Brad Pitt \n (B) Pedro Pascal \n (C) Ryan Gosling")
    resposta10 = input("Digite a resposta: ").upper().strip()
    while resposta10 not in ["A", "B", "C"]:
        resposta10 = input("Resposta inválida! Digite A, B ou C: ").upper().strip()
    if resposta10 == "B":
        pontos += 1
        print("Certa resposta!")
    else:
        print("Resposta errada!")

    if pontos <= 2:
        print(f"{nome}, sua pontuação foi {pontos}/10, tente outra vez.")
    elif pontos > 2 and pontos < 10:
        print(f"{nome}, sua pontuação foi {pontos}/10, quase lá")
    else:
        print(f"uau {nome}, fez pontuação maxima")

elif tema == 3:
    print("1. Qual jogador ganhou a Bola de Ouro mais vezes até 2024? \n (A) Lionel Messi \n (B) Cristiano Ronaldo \n (C) Kaká")
resposta1 = input("Digite a resposta: ").upper().strip()
while resposta1 not in ["A", "B", "C"]:
    resposta1 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta1 == "A":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("2. Quantos jogadores, no mínimo, um time precisa para que a partida continue? \n (A) 7 \n (B) 9 \n (C) 6")
resposta2 = input("Digite a resposta: ").upper().strip()
while resposta2 not in ["A", "B", "C"]:
    resposta2 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta2 == "A":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("3. Em que ano a Seleção Brasileira ganhou sua primeira Copa do Mundo? \n (A) 1958 \n (B) 1962 \n (C) 1970")
resposta3 = input("Digite a resposta: ").upper().strip()
while resposta3 not in ["A", "B", "C"]:
    resposta3 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta3 == "A":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("4. Qual time venceu a Liga dos Campeões da UEFA 2022/2023? \n (A) Manchester City \n (B) Real Madrid \n (C) Barcelona")
resposta4 = input("Digite a resposta: ").upper().strip()
while resposta4 not in ["A", "B", "C"]:
    resposta4 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta4 == "A":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("5. Qual seleção foi campeã da Primeira Copa do Mundo? \n (A) Uruguai \n (B) França \n (C) Brasil")
resposta5 = input("Digite a resposta: ").upper().strip()
while resposta5 not in ["A", "B", "C"]:
    resposta5 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta5 == "A":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("6. Quantos títulos da Copa do Mundo possui a Alemanha? \n (A) 3 \n (B) 4 \n (C) 5")
resposta6 = input("Digite a resposta: ").upper().strip()
while resposta6 not in ["A", "B", "C"]:
    resposta6 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta6 == "B":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("7. Qual a distância entre a marca do pênalti e o gol? \n (A) 11 metros \n (B) 13 metros \n (C) 9 metros")
resposta7 = input("Digite a resposta: ").upper().strip()
while resposta7 not in ["A", "B", "C"]:
    resposta7 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta7 == "A":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("8. Quem ganhou a Bola de Ouro em 2024? \n (A) Bellingham \n (B) Vini Jr. \n (C) Rodri")
resposta8 = input("Digite a resposta: ").upper().strip()
while resposta8 not in ["A", "B", "C"]:
    resposta8 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta8 == "C":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("9. Qual jogador possui a maior quantidade de gols oficiais? \n (A) Messi \n (B) Cristiano Ronaldo \n (C) Romário")
resposta9 = input("Digite a resposta: ").upper().strip()
while resposta9 not in ["A", "B", "C"]:
    resposta9 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta9 == "B":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

print("10. Qual é o atual campeão da Champions League? \n (A) Barcelona \n (B) Real Madrid \n (C) PSG")
resposta10 = input("Digite a resposta: ").upper().strip()
while resposta10 not in ["A", "B", "C"]:
    resposta10 = input("Resposta inválida! Digite apenas A, B ou C: ").upper().strip()
if resposta10 == "C":
    pontos += 1
    print("Certa resposta!")
else:
    print("Resposta errada!")

# local que, atraves de if e else, a pontuação do usuario será demonstrada.        
if pontos <= 2:
    print(f"{nome}, sua pontuação foi {pontos}/10, tente outra vez")
elif pontos > 2 and pontos < 10:
    print(f"{nome}, sua pontuação foi {pontos}/10, quase lá")
else:
    print(f"uau {nome}, você fez pontuação maxima")

