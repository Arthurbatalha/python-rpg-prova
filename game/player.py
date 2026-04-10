class Player:
    def __init__(self, classe="Sem classe"):
        self.classe = classe
        self.vida = self._atribuir_vida(classe)
        self.inventario = self._atribuir_inventario(classe)

    def _atribuir_vida(self, classe):
        if classe == "Guerreiro":
            return 120
        if classe == "Defensor":
            return 140
        if classe == "Mago":
            return 90
        return 100

    def _atribuir_inventario(self, classe):
        if classe == "Guerreiro":
            return ["Espada"]
        if classe == "Defensor":
            return ["Escudo"]
        if classe == "Mago":
            return ["Cajado"]
        return []
