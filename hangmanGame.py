import random
def hangmans() :
    words = ['apple', 'banana', 'cherry', 'durian', 'grapes', 'jackfruit']
    word = random.choice(words)
    guessed = []
    hangman = {1:'''|
                  |
                  |
                  |
                  |''',

               2:'''|
                 |
                 |
                 |
                 |
                 __''',

               3:'''____
                 |
                 |
                 |
                 |
                 |
                 __''',

                4:'''____
                  |  |
                  |
                  |
                  |
                  |
                  __''',

                5:'''____
                  |  |
                  |  O
                  |
                  |
                  |
                  __''',

                6:'''____
                  |  |
                  |  O
                  |  |
                  |
                  |
                  __''',

                7:'''____
                  |  |
                  |  O
                  | /|
                  |
                  |
                  __''',

                8:'''____
                  |  |
                  |  O
                  | /|\\
                  |
                  |
                  __''',

                9:'''____
                  |  |
                  |  O
                  | /|\\
                  | /
                  |
                  __''',

                10:'''____
                   |  |
                   |  O
                   | /|\\
                   | / \\
                   |
                   __'''
                   }

print('Welcome to Hangman!')
guess = input('What is your choice of alphabet?')
guessed.append(guess) 