import random

words = ("anime", "games", "manga", "movies")

hangman_art = {0: ("   ",
                   "   ",
                   "   "),
               1: (" o ",
                   "   ",
                   "   "),
               2: (" o ",
                   " | ",
                   "   "),
               3: (" o ",
                   "/| ",
                   "   "),
               4: (" o ",
                   "/|\\",
                   "   "),
               5: (" o ",
                   "/|\\",
                   "/  "),
               6: (" o ",
                   "/|\\",
                   "/ \\")}



def show_man(wrong_guesses):
    print("*******************")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("*******************")

def display_letter(letter):
    print(" ".join(letter))

def display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    letter = ["_"] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        show_man(wrong_guesses)
        display_letter(letter)
        guess = input("enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("INVALID input")
            continue

        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue
        
        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    letter[i] = guess
        else:
            wrong_guesses += 1
            
        guessed_letters.add(guess)


        if "_" not in letter:
            print("YOU WIN")
            print(f"wrong gesses= {wrong_guesses}")
            show_man(wrong_guesses)
            display_answer(answer)
            is_running = False
        elif wrong_guesses >= len(hangman_art) - 1:
            print("YOU LOSE")
            show_man(wrong_guesses)
            display_answer(answer)
            is_running = False

if __name__ == '__main__':
    main()