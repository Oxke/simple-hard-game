import re
from random import random

def sgn(x):
    if x == 0: return 0
    elif x > 0: return 1
    return -1

class Game:
    def __init__(self, state="x", player=-1):
        """
        Args:
            state:  string of 'x's and 'o's with the current state of the game
            player: the index of the player who has to move (1 or -1)
        """
        self.state = state
        self.player = player
    
    def __repr__(self):
        return str(self.state)
    
    def __len__(self):
        return len(self.state)

    def __lt__(self, other):
        return len(self.state) < len(other.state)

    def __eq__(self, other):
        return self.status() == other.status() and len(self) == len(other)

    @property
    def best(self):
        if self.player == 1: return max 
        return min

    def copy(self):
        return Game(self.state, self.player)

    def value(self, depth=40):
        for d in range(depth+1):
            p, l = self._value(d)(self.player)
            if p != 0 or abs(l) < d: break
        return p, abs(l)

    def optimal(self, depth=40):
        for d in range(depth+1):
            p, l, g = self._optimal(d)(self.player)
            if p != 0 or abs(l) < d: break
        return p, abs(l), g

    def longest_games(self, depth=40):
        """
        finds the longest possible game starting from here
        """
        if depth <= 0: return [self]
        if self.status() != 0: return [self]
        games_x = self.move('x').longest_games(depth-1)
        games_o = self.move('o').longest_games(depth-1)
        if len(games_x[0]) == len(games_o[0]):
            return games_x + games_o
        return max(games_x, games_o, key=lambda x: len(x[0]))

    def number_games(self, depth=40):
        if depth <= 0: return None
        if self.status() != 0: return 1
        return self.move('x').number_games(depth-1) + \
               self.move('o').number_games(depth-1)

    def _value(self, depth=40):
        if depth <= 0: return lambda p: (0, -p * len(self))
        status = self.status()
        if status == 2:
            return lambda p: (0, -p * len(self))
        if status ==  1:  return lambda p: (1, -len(self))
        if status == -1: return lambda p: (-1, len(self))
        return lambda p: self.best((
                   self.move('x')._value(depth-1)(self.player),
                   self.move('o')._value(depth-1)(self.player)
               ))

    def _best_move(self, depth=40):
        if depth <= 0: return lambda p: (0, -p * len(self), '.')
        status = self.status()
        if status == 2:
            return lambda p: (0, -p * len(self), '.')
        if status ==  1:  return lambda p: (1, -len(self), '.')
        if status == -1: return lambda p: (-1, len(self), '.')
        return lambda p: self.best((
            (*self.move('x')._best_move(depth-1)(self.player)[:2], 'x'),
            (*self.move('o')._best_move(depth-1)(self.player)[:2], 'o')
        ))

    def _optimal(self, depth=40):
        if depth <= 0: return lambda p: (0, -p * len(self), [self.state])
        status = self.status()
        if status == 2:
            return lambda p: (0, -p * len(self), [self.state])
        if status ==  1: return lambda p: (1, -len(self), [self.state])
        if status == -1: return lambda p: (-1, len(self), [self.state])
        games_x = self.move('x')._optimal()(self.player)
        games_o = self.move('o')._optimal()(self.player)
        if games_o[:2] == games_x[:2]:
            return lambda p: (*games_o[:2], games_o[2] + games_x[2])
        return lambda p: self.best((games_x, games_o))


    def move(self, move, inplace=False):
        game = self if inplace else self.copy()
        game.state += move
        game.player *= -1
        return game

    def status(self):
        """
        Status of the game:
            1: Player  1 won
           -1: Player -1 won
            2: Tie
            0: Game is not finished
        """
        wp1  = re.match(r".*(.{5}).*\1", self.state)
        wp_1 = re.match(r".*(.{3}).*\1.*\1.*\1", self.state)
        if wp1 and wp_1:
            v = wp1.span()[-1] - wp_1.span()[-1]
            if v == 0: return 2
            return v // abs(v)
        if wp1: return 1
        if wp_1: return -1
        return 0

    def best_move(self, move=True):
        if len(self) == 0:
            m = 'xo'[random() < .5]
            p, l = self.move(m).value()
        else:
            p, l, m = self._best_move()(self.player)
        if move:
            assert self.status() == 0, "Game is finished"
            self.move(m, inplace=True)
        return p, abs(l), m

    def play_against_computer(self, verbose=False, p_mistake=0):
        print(f"{'Current sequence':<20}: {self.state}")
        computer = self.player
        print(f"\nOk, we'll start from here the game. I'll be player " \
              f"{(3-self.player)>>1} and move now, and you'll be player " \
              f"{(3+self.player)>>1}")
        result_map = {
            1: f"Player 1 ({['me', 'you'][computer == -1]}) wins",
            -1: f"Player 2 ({['me', 'you'][computer == 1]}) wins",
            2: "It's a draw",
            0: "It's a draw"
        }
        p, l, computer_move = self.best_move(False)
        while computer_move != '.':
            if verbose: print(f"If optimal play, {result_map[p]} in {l} moves")
            if random() < p_mistake:
                computer_move = {'x':'o','o':'x'}[computer_move]
            print(f"{'\nMy move':<20}: {computer_move}")
            self.move(computer_move, inplace=True)
            print(f"{'Current sequence':<20}: {self.state}")
            if self.status() != 0: break
            player_move = input(f"{'\nYour move':<20}: ").lower()
            assert player_move in 'ox', "Wrong move"
            self.move(player_move, inplace=True)
            print(f"{'Current sequence':<20}: {self.state}")
            p, l, computer_move = self.best_move(False)


        print(f"\nGame is finished, {result_map[self.status()]} "
              f"in {len(self)} moves")
        return self

def separator(title, width=60, sep="="):
    print()
    print(sep * width)
    print(title.center(width))
    print(sep * width)


def print_statistics(player, result, length, optimal_games):
    result_map = {
        1: "P1 wins",
        -1: "P2 wins",
        0: "Draw"
    }

    print(f"{'Starting player':<22}: {'P1' if player == 1 else 'P2'}")
    print(f"{'If optimal play':<22}: {result_map[result]}")
    print(f"{'Length optimal games':<22}: {length}")
    print(f"{'Optimal games':<22}: {2 * len(optimal_games)}")

    if optimal_games:
        opt_up_to_zugzwang = set()
        # reduce up to zugzwang
        for game in optimal_games:
            if player*(1-2*(len(game)%2)) == result: # then win was forced
                opt_up_to_zugzwang.add(game[:-1] + '-')
            else: opt_up_to_zugzwang.add(game)

        print("\nOptimal game(s) up to complement and zugzwang:")
        for i, game in enumerate(opt_up_to_zugzwang, 1):
            print(f"  {i:>2}. {game}")

def statistics():
    separator("STATISTICS - P1 PLAYS FIRST")

    game = Game("x", -1)
    result, length, optimal_games = game.optimal()
    print_statistics(1, result, length, optimal_games)

    separator("STATISTICS - P2 PLAYS FIRST")

    game = Game("x", 1)
    result, length, optimal_games = game.optimal()
    print_statistics(-1, result, length, optimal_games)

    separator("GLOBAL STATISTICS")

    number_of_games = 2 * game.number_games()
    longest_games = game.longest_games()

    print(f"{'Total games':<22}: {number_of_games}")
    print(f"{'Longest games':<22}: {2 * len(longest_games)}")

    if longest_games:
        print("\nExamples longest game(s) starting with x:")
        for i, g in enumerate(longest_games, 1):
            if random() < 8/len(longest_games):
                print(f"  {i:>2}. {g}")

def game():
    start_game = input('\nPlease input the starting game position (with your'
                       'move included, computer will play next one) [""]: '
                 ).lower()
    computer = input('Do you want to play Player 1 or 2? [1]: ')
    computer = 1 if computer == "" else int(computer)
    computer = 2*computer - 3

    verbose = input('Do you want game spoilers? (y/[n]): ').lower() in ['yes', 'y']
    p_mistake = input('What difficulty do you want? (0-10) [8]: ')
    p_mistake = 8 if p_mistake == '' else float(p_mistake)
    p_mistake = 1 - p_mistake/10
    game = Game(start_game, computer)
    game.play_against_computer(verbose, p_mistake)

if __name__ == "__main__":
    choice = '.'
    while choice != "q":
        choice = input("\nDo you want to get statistics (s), play a game (g), or exist (q)?: ")
        if choice == 's':
            statistics()
        if choice == 'g':
            game()
        if choice == 'q':
            print('Bye then')


