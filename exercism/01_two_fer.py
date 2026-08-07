def two_fer(name="you"):
    """
    Desafio: Two-Fer (Exercism)
    Instruções: Retorne "One for {name}, one for me."
    Se nenhum nome for passado, use "you".
    """
    return f"One for {name}, one for me."

# Testando a função
if __name__ == "__main__":
    print(two_fer("Alice"))  # One for Alice, one for me.
    print(two_fer())         # One for you, one for me.
