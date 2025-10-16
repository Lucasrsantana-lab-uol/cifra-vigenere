# Cifra de Substituição estilo Vigenère com alfabeto personalizado

# Alfabeto permitido (na ordem exata pedida na atividade)
alfabeto = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789áéíóúâêôã ,;._#*\"-+"

# Verifica se a mensagem só tem caracteres válidos
def validar_texto(texto):
    for char in texto:
        if char not in alfabeto:
            raise ValueError(f"Caractere inválido encontrado: '{char}'")

# Função para cifrar (criptografar)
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

# Função para decifrar (descriptografar)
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

# Teste prático
if __name__ == "__main__":
    mensagem = "Esta é a mensagem Cifrada"
    chave = "Segredo"
    print("Mensagem original:", mensagem)
    cifrada = cifrar(mensagem, chave)
    print("Cifrada:", cifrada)
    decifrada = decifrar(cifrada, chave)
    print("Decifrada:", decifrada)
