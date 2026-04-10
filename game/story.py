def escolher_classe(game):
    ui = game.ui
    ui.limpar_botoes()

    ui.mostrar_texto("Escolha sua classe:")

    ui.adicionar_botao("Guerreiro (Espada)", lambda: iniciar_jogo(game, "Guerreiro"))
    ui.adicionar_botao("Defensor (Escudo)", lambda: iniciar_jogo(game, "Defensor"))
    ui.adicionar_botao("Mago (Cajado)", lambda: iniciar_jogo(game, "Mago"))


def iniciar_jogo(game, classe):
    game.player = game.player.__class__(classe)
    game.ui.player = game.player
    cena_inicial(game)


def cena_inicial(game):
    ui = game.ui
    ui.limpar_botoes()
    ui.atualizar_status()

    ui.mostrar_texto("Você acorda em uma floresta sombria...")

    ui.adicionar_botao("Explorar ruínas", lambda: ruinas(game))
    ui.adicionar_botao("Entrar na caverna", lambda: caverna(game))


def ruinas(game):
    ui = game.ui
    ui.limpar_botoes()

    ui.mostrar_texto("Você encontra um altar antigo.")

    ui.adicionar_botao("Tocar no altar", lambda: altar(game))
    ui.adicionar_botao("Ir para caverna", lambda: caverna(game))


def caverna(game):
    ui = game.ui
    ui.limpar_botoes()

    ui.mostrar_texto("Uma criatura aparece!")

    ui.adicionar_botao("Lutar", lambda: lutar(game))
    ui.adicionar_botao("Fugir", lambda: final_covarde(game))


def lutar(game):
    ui = game.ui
    player = game.player
    ui.limpar_botoes()

    if "Espada" in player.inventario:
        ui.mostrar_texto("Você derrotou o monstro!")
        final_heroi(game)
    elif "Escudo" in player.inventario:
        ui.mostrar_texto("Você resistiu...")
        final_sobrevivente(game)
    elif "Cajado" in player.inventario:
        ui.mostrar_texto("Magia poderosa!")
        final_mago(game)
    else:
        final_morte(game)


def altar(game):
    ui = game.ui
    player = game.player
    ui.limpar_botoes()

    if "Cajado" in player.inventario:
        ui.mostrar_texto("Portal aberto!")
        final_verdadeiro(game)
    else:
        ui.mostrar_texto("Nada acontece...")
        caverna(game)


# FINAIS
def final_heroi(game):
    fim(game, "FINAL HERÓI 🏆")

def final_mago(game):
    fim(game, "FINAL ARCANO 🔮")

def final_sobrevivente(game):
    fim(game, "FINAL SOBREVIVENTE 😐")

def final_covarde(game):
    fim(game, "FINAL COVARDE 🏃")

def final_morte(game):
    fim(game, "FINAL TRÁGICO 💀")

def final_verdadeiro(game):
    fim(game, "FINAL VERDADEIRO 🌌")


def fim(game, texto):
    ui = game.ui
    ui.limpar_botoes()
    ui.mostrar_texto(texto)
    ui.adicionar_botao("Jogar novamente", lambda: game.reiniciar())