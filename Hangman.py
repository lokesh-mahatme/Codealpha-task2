import random



WORDS = ["apple", "banana", "chair", "table", "house"]



def pick_word():

    return random.choice(WORDS)



def show_word(secret, guessed):

    display = ''

    for letter in secret:

        if letter in guessed:

            display += letter + ' '

        else:

            display += '_ '

    return display.strip()



def show_man(tries):

    stages = [

        """

  +---+

  |   |

      |

      |

      |

      |

=========""",

        """

  +---+

  |   |

  O   |

      |

      |

      |

=========""",

        """

  +---+

  |   |

  O   |

 /    |

      |

      |

=========""",

        """

  +---+

  |   |

  O   |

 /|   |

      |

      |

=========""",

        """

  +---+

  |   |

  O   |

 /|\\  |

      |

      |

=========""",

        """

  +---+

  |   |

  O   |

 /|\\  |

 /    |

      |

=========""",

        """

  +---+

  |   |

  O   |

 /|\\  |

 / \\  |

      |

========="""

    ]

    print(stages[tries])



def get_guess(guessed):

    while True:

        guess = input('Guess a letter: ').lower().strip()

        if len(guess) == 1 and guess.isalpha() and guess not in guessed:

            return guess

        print('Enter a single new letter (a-z).')



def play():

    secret = pick_word()

    guessed = []

    wrong = 0

    max_wrong = 6



    print('Welcome to Hangman! Guess the word (6 wrong guesses max).')



    while wrong < max_wrong:

        show_man(wrong)

        print(show_word(secret, guessed))

        print(f'Wrong: {wrong}/6 | Guessed: {" ".join(guessed) or "none"}')



        if all(letter in guessed for letter in secret):

            show_man(wrong)

            print('You WIN!')

            print('Word:', secret)

            break



        guess = get_guess(guessed)

        guessed.append(guess)

        if guess not in secret:

            wrong += 1

            print(f'{guess} not in word.')



    else:

        show_man(wrong)

        print('You LOSE!')

        print('Word was:', secret)



play()
