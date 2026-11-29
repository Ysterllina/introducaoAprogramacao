# Etapa 1
def eh_palindromo(p:str) -> int:
    nova_palavra:str = ""
    contador_de_caracteres: int = 0
    for _ in p :
        contador_de_caracteres = contador_de_caracteres + 1
    for _ in p:
        nova_palavra += p[contador_de_caracteres-1]
        contador_de_caracteres = contador_de_caracteres - 1
    if nova_palavra == p:
        return 1
    else:
        return 0
    
contador_de_palindromos = 0
runas_mural = ["OSSO", "KOOPA", "ARARA","YOSHI", "RADAR", "CASTELO", "SALAS"]
pergaminhos_cifrados = ["WSTETSW","FSAWJV", "VIZMZIV", "QEVMS","QVMVQ", "TIEGL"]

# contador dos palindromos
for palavra in runas_mural:
    contador_de_palindromos += eh_palindromo(palavra) 


# etapa 2
chave_K = contador_de_palindromos
alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def get_index(caracter: str):
    for i in range(len(alfabeto)):
        if alfabeto[i] == caracter:
            return i

def cifra_cesar(texto: str, k: int):
    palavra_cifrada: str = ""
    for c in texto:
        novo_indice: int = get_index(c) + k
        palavra_cifrada+=alfabeto[novo_indice % len(alfabeto)]
    return palavra_cifrada
    


posicao = get_index('Y')