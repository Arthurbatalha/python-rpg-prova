import tkinter as tk
from game.ui import GameUI
from game.player import Player
from game.story import escolher_classe

class Game:
    def start(self):
        self.root = tk.Tk()
        self.iniciar_novo_jogo()
        self.root.mainloop()

    def iniciar_novo_jogo(self):
        self.player = Player()
        self.ui = GameUI(self.root, self.player)
        escolher_classe(self)

    def reiniciar(self):
        self.player = Player()
        self.ui.player = self.player
        escolher_classe(self)