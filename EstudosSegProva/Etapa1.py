runas_mural: list = ["OSSO", "KOOPA", "ARARA", "YOSHI", "RADAR", "CASTELO", "SALAS"]
pergaminhos_cifrados: list = ["WSTETSW", "FSAWIV", "VIZMZIV", "QEVMS", "QMVMQ", "TIEGL"]

def eh_palindromo(p:str) -> int:
    p_ao_contrario: str = ""
    for i in range(len(p)-1, -1, -1):
        p_ao_contrario = p_ao_contrario + p[i] 
    if p_ao_contrario == p:
        return 1
    else:
        return 0

quantidade_de_palindromos: int = 0

for palavra in runas_mural:
    quantidade_de_palindromos += eh_palindromo(palavra)

print(quantidade_de_palindromos)

# etapa 2
ALFABETO: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def get_index(caracter: str) -> int:
    for i in range(len(ALFABETO)):
        if caracter == ALFABETO[i]:
            return i

def cifra_cesar(p_crip: str, k: int):
    palavra_decifrada: str = ""
    for caractere in p_crip:
        novo_indice: int = get_index(caractere) + k
        palavra_decifrada += ALFABETO[novo_indice % len(ALFABETO)]
    return palavra_decifrada

print(cifra_cesar("WSTETSW", quantidade_de_palindromos))
