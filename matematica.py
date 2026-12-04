
def calcular_combinacoes(tamanho):
    caracteres = 26 + 26 + 10 + 8

    combinacoes = caracteres ** tamanho

    print("\n===== CÁLCULO MATEMÁTICO =====")
    print("Caracteres disponíveis:", caracteres)
    print("Tamanho da senha:", tamanho)
    print("Combinações possíveis:", combinacoes)
    print("Quantidade em notação científica:",
          f"{combinacoes:.2e}")
