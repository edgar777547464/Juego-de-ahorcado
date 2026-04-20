

# Programa para jugar el juego del ahorcado
import random

# Función que obtiene palabra según categoría
def get_word(categoria):
    archivo = ""
    if categoria == "1":
        archivo = "./app/personajes_Marvel.txt"
    elif categoria == "2":
        archivo = "./app/personajes_videojuegos.txt"
    elif categoria == "3":
        archivo = "./app/comida.txt"
    elif categoria == "4":
        archivo = "./app/palabras_al_azar.txt"
    else:
        archivo = "./app/palabras_al_azar.txt"

    with open(archivo, "r") as f:
        words = f.read().split("\n")
    index = random.randint(0, len(words)-1)
    return words[index].lower()

# Función que dibuja el ahorcado paso a paso
def draw(errors):
    hangman = ""
    match(errors):
        case 0:
            hangman = """
            _______
            |     |
            |
            |
            |
            |
            """
        case 1:
            hangman = """
            _______
            |     |
            |     O
            |
            |
            |
            """
        case 2:
            hangman = """
            _______
            |     |
            |     O
            |     |
            |
            |
            """
        case 3:
            hangman = """
            _______
            |     |
            |     O
            |    /|
            |
            |
            """
        case 4:
            hangman = """
            _______
            |     |
            |     O
            |    /|\\
            |
            |
            """
        case 5:
            hangman = """
            _______
            |     |
            |     O
            |    /|\\
            |    /
            |
            """
        case 6:
            hangman = """
            _______
            |     |
            |     O
            |    /|\\
            |    / \\
            |
            =========
            """
    print(hangman)

# Función que escribe palabra con guiones y letras
def write_word(word, chars=""):
    new_word = ""
    for i in range(len(word)):
        if word[i] == " ":
            new_word += " "   # Mantener espacios
        elif word[i] in chars:
            new_word += word[i]
        else:
            new_word += "-"
    return new_word

# Función principal del juego
def game():
    # Menú de categorías con validación
    while True:
        print("-------MENU--------")
        print("1. Personajes de Marvel")
        print("2. Videojuegos")
        print("3. Comida")
        print("4. Palabras al azar")
        print("---------------------------")
        categoria = input("Elige una opción: ")

        if categoria in ["1", "2", "3", "4"]:
            break
        else:
            print("Vuelve a intentarlo\n")
            print("---------------------------")

    # Elige palabra según categoría
    word = get_word(categoria)

    print('¡Juego del ahorcado!!!')
    print('¡Encuentra la palabra!')
    print('La palabra oculta es:')
    print(write_word(word))

    errors = 0
    chars = ""

    # Ciclo principal del juego
    while True:
        char = input('Escribe una letra: ')
        if (len(char) == 1 and char in word) or char == word:
            chars += char
            dashed_word = write_word(word, chars)
            print(dashed_word)

            if dashed_word == word:
                print("Ganaste")
                break
        else:
            errors += 1
            draw(errors)
            if errors == 6:
                print("Perdiste")
                print("La palabra era:", word)
                break

# Inicio del programa
if __name__ == '__main__':
    game()
