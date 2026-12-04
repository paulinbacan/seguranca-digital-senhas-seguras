
import secrets
import string

def gerar_senha(tamanho):
    if tamanho < 8:
        return "A senha deve ter pelo menos 8 caracteres."

    caracteres = (
        string.ascii_letters +
        string.digits +
        "!@#$%&*?"
    )

    senha = ''.join(
        secrets.choice(caracteres)
        for _ in range(tamanho)
    )

    return senha
