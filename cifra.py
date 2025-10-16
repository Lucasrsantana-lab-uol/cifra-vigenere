
alfabeto = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789áéíóúâêôã ,;._#*\"-+"

def validar_texto(texto):
    for char in texto:
        if char not in alfabeto:
            raise ValueError(f"Caractere inválido encontrado: '{char}'")

def cifrar(mensagem, chave):
    validar_texto(mensagem)
    validar_texto(chave)
    resultado = ""
    tam = len(alfabeto)
    for i, c in enumerate(mensagem):
        m_index = alfabeto.index(c)
        k_index = alfabeto.index(chave[i % len(chave)])
        novo_index = (m_index + k_index) % tam
        resultado += alfabeto[novo_index]
    return resultado

def decifrar(mensagem_cifrada, chave):
    validar_texto(mensagem_cifrada)
    validar_texto(chave)
    resultado = ""
    tam = len(alfabeto)
    for i, c in enumerate(mensagem_cifrada):
        c_index = alfabeto.index(c)
        k_index = alfabeto.index(chave[i % len(chave)])
        novo_index = (c_index - k_index) % tam
        resultado += alfabeto[novo_index]
    return resultado

if __name__ == "__main__":
    mensagem = "Esta é a mensagem Cifrada"
    chave = "Segredo"
    print("Mensagem original:", mensagem)
    cifrada = cifrar(mensagem, chave)
    print("Cifrada:", cifrada)
    decifrada = decifrar(cifrada, chave)
    print("Decifrada:", decifrada)
