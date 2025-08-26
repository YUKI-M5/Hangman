import random

class Hangman:
    
    def __init__(self, name):
        self.name = name
        self.wordlist =[
            "python",
            "java",
            "kotlin",
            "swift",
            "variable",
            "function",
            "object",
            "class",
            "inheritance",
            "composition",
            "encapsulation",
            "polymorphism",
            "abstraction",
            "algorithm",
            "recursion",
            "iteration",
            "syntax",
            "compiler",
            "interpreter",
            "debugger"
            ]
        self.score = {
            'wins' : 0,
            'loss': 0
        }
        
    def setup(self):
        self.ran = random.choice(self.wordlist)
        self.select = self.ran.lower()
        self.leng = len(self.select)
        self.lives = 7
        self.guessed = set()
        self.underscorelist = ['_' for _ in range(self.leng)]
        self.underscore = ' '.join(self.underscorelist)
        self.is_game_over = False
        self.used_hint = False
        
    def display_state(self):
        print()
        print(self.underscore)
        print(f'Guessed letters: {' '.join(self.guessed)}')
        print(f'You have {self.lives} lives remaining')
    
    def use_hint(self):
        possible_hint = [ch for ch in self.select if ch not in self.guessed]
        if not self.used_hint:
            print(f'HINT: The word contains {random.choice(possible_hint)}')
            self.used_hint = True
        else:
            print('Hint not available')
            
    def get_guess(self):
        while True:
            guess = input('Enter your guess: ').strip().lower()
            if  not guess.isalpha() or len(guess) != 1 and guess != 'hint':
                print('Invalid Input, Please Input a single letter!')
            elif guess in self.guessed:
                print('You have alredy Guessed that letter!')
            elif guess == 'hint':
                self.use_hint()
            else:
                self.guessed.add(guess)
                return guess
                
    def update_state(self, guess):
        if guess in self.select:
            print('Correct guess!')
            for i, ch in enumerate(self.select):
                if ch == guess:
                    self.underscorelist[i] = guess
            self.underscore = ' '.join(self.underscorelist)
        else:
            print('Wrong guess!')
            self.lives -= 1 
            
    def check_win(self):
        if ''.join(self.underscorelist) == self.select:
            print()
            print(self.select)
            print('You win!')
            self.score['wins'] += 1 
            self.is_game_over = True
                
    def check_loss(self):
        if self.lives <= 0:
            print('You Loose!')
            print(f'Correct answer was: {self.select}')
            self.score['loss'] += 1 
            self.is_game_over = True
                
    def greet(self):
        print(f'Hello {self.name} \nThis is hangman \nYou have 7 lives\nGuess all tge letters of the word before you run out of lives')
                
    def run(self):
        self.setup()
        while not self.is_game_over:
            print()
            self.display_state()
            guess = self.get_guess()
            self.update_state(guess)
            self.check_win()
            self.check_loss()
                
    def play(self):
        self.greet()
        while True:
            self.run()
            print()
            again = input('Do you want to play again? (y/n): ')
            if again != 'y':
                break
        print(self.score)
            
name = input('Enter your name: ')
game = Hangman(name)
game.play()
