# Desafio: 1001 - Extremamente Básico (Beecrowd)
# Leia 2 valores inteiros e armazene-os nas variáveis A e B.
# Efetue a soma de A e B atribuindo o seu resultado na variável X.
# Imprima X conforme apresentado abaixo.

def main():
    # No Beecrowd, a leitura é feita por stdin/input()
    try:
        a = int(input())
        b = int(input())
        x = a + b
        print(f"X = {x}")
    except (IOError, ValueError):
        pass

if __name__ == "__main__":
    main()
