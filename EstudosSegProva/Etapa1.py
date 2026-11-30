runas_mural: list = ["OSSO", "KOOPA", "ARARA", "YOSHI", "RADAR", "CASTELO", "SALAS"]
pergaminhos_cifrados: list = ["WSTETSW", "FSAWIV", "VIZMZIV", "QEVMS", "QMVMQ", "TIEGL"]

def eh_palindromo(p:str) -> bool:
    p_ao_contrario: str = ""
    for i in range(len(p)-1, -1, -1):
        p_ao_contrario = p_ao_contrario + p[i] 
    if p_ao_contrario == p:
        return True
    else:
        return False

quantidade_de_palindromos: int = 0

for palavra in runas_mural:
    if eh_palindromo(palavra):
        quantidade_de_palindromos += 1

print(quantidade_de_palindromos)

# etapa 2
ALFABETO: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def get_index(caracter: str) -> int:
    for i in range(len(ALFABETO)):
        if caracter == ALFABETO[i]:
            return i

def cifra_cesar(p_cifra: str, k: int):
    palavra_decifrada: str = ""
    for caractere in p_cifra:
        novo_indice: int = get_index(caractere) - k
        palavra_decifrada += ALFABETO[novo_indice % len(ALFABETO)]
    return palavra_decifrada

# etapa 3

def desbloquear_cofre():
    resposta: str = ""
    for palavra in pergaminhos_cifrados:
        decifrada: str = cifra_cesar(palavra, quantidade_de_palindromos)
        if eh_palindromo(decifrada) == True:
            resposta += decifrada + " - "

    print(resposta)

desbloquear_cofre()
        
