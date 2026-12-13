# Snake AI: Reinforcement Learning vs. Human Play

High school research project (*Treball de Recerca*, 2022–2023, La Salle Manresa) on
**Artificial Intelligence in Entertainment**, by **Màxim Peláez Peralta** and
**Sergi Creus Clapers**, supervised by Gerard Gràcia Sala.

**Research question:** how does an AI that learns to play Snake compare with a human player?

The project includes two versions of the game: one played by a human and one played by an
agent trained with **Deep Q-Learning**.

## How the agent works

| Element | Design |
|---|---|
| State | 11 binary features: nearby danger, current heading, food position |
| Actions | Go straight, turn right, turn left |
| Reward | +10 for eating, −10 for dying or looping too long |
| Policy | Exploration decays to zero over the first 80 games |
| Model | Neural network (11 → 512 → 3) in PyTorch, with experience replay |

## Original results (2022–2023)

| Games | Behaviour |
|---|---|
| 1–50 | Mostly exploration; scores usually 0–2, best 6 |
| 50–100 | Rapid improvement; best score around 50 |
| 100–150 | Best score 62, mean score about 15 and still rising |

New runs will differ, since training is random.

**Observations:** as training progressed, the agent took more direct paths to the food and
showed movement patterns similar to human strategies, such as folding its body compactly
to keep room to manoeuvre.

## How to run

### 1. Requirements

Python 3 and these libraries:

| Library | Used for |
|---|---|
| `pygame` | Game window, graphics and keyboard input |
| `numpy` | State and action arrays |
| `torch` (PyTorch) | Neural network and training |
| `matplotlib` | Training plot |
| `ipython` | Refreshing the training plot |

Install them from the project folder:

```bash
pip install -r requirements.txt
```

### 2. Font

Both games load `arial.ttf` from the project folder. The font is not included in this
repository: copy it from your system (on Windows, `C:\Windows\Fonts\arial.ttf`).

### 3. Run

Run these commands from the project folder:

```bash
python snake_game_human.py   # play with the arrow keys
python agent.py              # train the agent and watch it learn
```

Training runs until you close the game window or press `Ctrl+C`. The model with the best
score is saved to `model/model.pth`.

## Project structure

- `snake_game_human.py`: playable Snake
- `game.py`: game environment for the agent
- `agent.py`: state, exploration strategy and training loop
- `model.py`: neural network and Q-learning update
- `helper.py`: live training plot
- `Bellman.py`: notes on the Q-function (comments only, in Catalan)
