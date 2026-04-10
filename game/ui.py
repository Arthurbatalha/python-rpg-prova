import tkinter as tk
from game.cutscene import texto_animado

class GameUI:
    def __init__(self, root, player):
        self.root = root
        self.player = player

        self.root.title("Destino Sombrio")
        self.root.geometry("600x400")

        self.texto = tk.Label(root, text="", wraplength=500, justify="left")
        self.texto.pack(pady=20)

        self.status = tk.Label(root, text="")
        self.status.pack()

        self.frame_botoes = tk.Frame(root)
        self.frame_botoes.pack(pady=20)

    def atualizar_status(self):
        self.status.config(
            text=f"Classe: {self.player.classe} | Vida: {self.player.vida} | Inventário: {self.player.inventario}"
        )

    def mostrar_texto(self, texto):
        texto_animado(self.texto, texto)

    def limpar_botoes(self):
        for widget in self.frame_botoes.winfo_children():
            widget.destroy()

    def adicionar_botao(self, texto, comando):
        btn = tk.Button(self.frame_botoes, text=texto, command=comando, width=30)
        btn.pack(pady=5)