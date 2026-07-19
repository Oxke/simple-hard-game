# simple-hard-game

Small collection of Python scripts for studying a sequence game introduced in [this video by @webgoatguy](https://youtu.be/A-lh1-bTzTw).

## Game overview

The game is played on a shared string (the *game state*) over the alphabet `{x, o}`.

- Two players alternate turns.
- On each turn, the current player appends either `x` or `o` to the current state.
- **Player 1 wins** when the state contains **two disjoint identical sequences of length 5**.
- **Player 2 wins** when the state contains **four disjoint identical sequences of length 3**.

In this implementation, the current state is represented as a plain Python string such as `xoxoo...`.

## Implementation in `xoxox_game.py`

The repository’s core logic is in `xoxox_game.py`, centered on the `Game` class.

Main features include:

- **Game state representation** (`Game.state`, `Game.player`)
- **Move application** (`move`)
- **Win/draw detection** (`status`)
- **Game-tree evaluation** (`value`, `_value`)
- **Optimal-play extraction** (`optimal`, `_optimal`, `_best_move`, `best_move`)
- **Enumeration utilities** (`number_games`, `longest_games`)
- **Human vs computer CLI play** (`play_against_computer`)
- **Summary/statistics reporting** (`statistics`, `print_statistics`)

The script uses regular expressions to detect each player's pattern condition and minimax-like recursion to evaluate best outcomes under optimal play.

## How to use the script

Run from the repository root:

```bash
python xoxox_game.py
```

You will be prompted with:

- `s` → show statistics and optimal-play summaries
- `g` → play an interactive game against the computer
- `q` → quit

---

## Analyze games with the short Python file

### 1) Built-in statistics mode (`s`)

Choosing `s` prints:

- optimal result when P1 starts,
- optimal result when P2 starts,
- optimal game lengths,
- sample optimal lines (up to complement / zugzwang reduction),
- total number of terminal games,
- examples of longest games.

This is the fastest way to inspect the game globally.

### 2) Interactive play mode (`g`)

Choosing `g` lets you test positions and strategies:

- provide a starting position,
- choose whether to play as Player 1 or 2,
- enable/disable “spoilers” (predicted optimal outcome),
- set difficulty (controls intentional mistake probability for the bot).

This mode is useful for probing specific states and understanding tactical transitions.

### 3) Import as a module for custom analysis

You can also script your own experiments:

```python
from xoxox_game import Game

# Start from initial position used by the script
g = Game("x", -1)

# Optimal result from current state
result, length = g.value()
print(result, length)

# One optimal continuation set
result, length, lines = g.optimal()
print(result, length)
print(lines[:5])

# Count terminal games up to default search depth
print(g.number_games())
```

Interpretation of result values:

- `1`  -> Player 1 wins
- `-1` -> Player 2 wins
- `0`  -> draw/undecided at searched depth

## Notes

- The script is intentionally compact and oriented to experimentation.
- For reproducible analysis, run with the same starting state and settings.
- Computational cost grows quickly with depth due to branching (`x` or `o` each move).
