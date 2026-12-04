
def avaliar_senha(senha):
    pontos = 0

    if len(senha) >= 8:
        pontos += 1

    if len(senha) >= 12:
        pontos += 1

    if any(c.islower() for c in senha):
        pontos += 1

    if any(c.isupper() for c in senha):
        pontos += 1

    if any(c.isdigit() for c in senha):
        pontos += 1

    if any(not c.isalnum() for c in senha):
        pontos += 1

    if pontos <= 2:
        return "Senha fraca!"

    elif pontos <= 4:
        return "Senha média!"

    else:
        return "Senha forte!"

