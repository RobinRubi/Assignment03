"""
File: hangman.py
Name:
-----------------------------
This program plays a console-based Hangman game.

The user is shown a word represented by dashes and tries to
guess the hidden word by entering one character in each round.
If the guessed character is correct, the program updates and
displays the word on the console.

The player has a limited number of chances, defined by
N_TURNS, to successfully guess the word and win the game.
"""


import random


# This constant controls the number of guess the player has.
N_TURNS = 7


def main():
    answer = random_word()
    dash = "-" * len(answer)
    remaining_lives = N_TURNS

    print("The word is like: " + dash)

    while remaining_lives != 0:
        input_ch = input("Your guess: ").upper()

        if not input_ch.isalpha():
            print("Illegal format.")
            continue

        if len(input_ch) != 1:
            print("Illegal format.")
            continue

        if input_ch in answer:

            for i in range(len(answer)):
                ch = answer[i]

                if ch == input_ch: #dash要翻牌
                    dash = dash[:i] + ch + dash[i+1:]

        else:
            remaining_lives -= 1

        print("The word is like: " + dash)

    if dash.find("-") == -1:
        print("You win!")
        print("The answer is: " + answer)

    else:
        print("You are completely hung :(")
        print("The answer is: " + answer)






def random_word():
    num = random.choice(range(9))
    if num == 0:
        return "NOTORIOUS"
    elif num == 1:
        return "GLAMOROUS"
    elif num == 2:
        return "CAUTIOUS"
    elif num == 3:
        return "DEMOCRACY"
    elif num == 4:
        return "BOYCOTT"
    elif num == 5:
        return "ENTHUSIASTIC"
    elif num == 6:
        return "HOSPITALITY"
    elif num == 7:
        return "BUNDLE"
    elif num == 8:
        return "REFUND"


# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
