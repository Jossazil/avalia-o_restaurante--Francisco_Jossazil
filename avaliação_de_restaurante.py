class Restaurante:
    def __init__(self, nome, avaliacoes):
        self.nome = nome
        self.avaliacoes = avaliacoes

    def calcular_media(self):
        return sum(self.avaliacoes) / len(self.avaliacoes)

    def verificar_avaliacao(self):
        media = self.calcular_media()
        if media >= 7.0:
            return "Bem avaliado"
        else:
            return "Mal avaliado"

restaurantes = [
    Restaurante("Sabor Caseiro", [8, 9, 7, 10]),
    Restaurante("Delícia Express", [6, 5, 7]),
    Restaurante("Bom Paladar", [9, 8, 10, 9])
]

for r in restaurantes:
    print(f"Restaurante: {r.nome}")
    print(f"Média das avaliações: {r.calcular_media()}")
    print(f"Situação: {r.verificar_avaliacao()}")
    print("_" * 30)
