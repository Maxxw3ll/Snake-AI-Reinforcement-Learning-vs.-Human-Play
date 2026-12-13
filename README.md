# Snake-AI-Reinforcement-Learning-vs.-Human-Play
# Snake AI: Reinforcement Learning vs. Human Play

High school research project on
**Artificial Intelligence in Entertainment**, by **Màxim Peláez Peralta** and
**Sergi Creus Clapers**, supervised by Gerard Gràcia Sala.

**Research question:** how does an AI that learns to play Snake compare with a human player?

The project includes two versions of the game: one played by a human and one played by an
agent trained with **Deep Q-Learning**.

> The code in this repository is a cleaned-up re-implementation of the programs described
> in the original report.

## How the agent works

| Element | Design |
|---|---|
| State | 11 binary features: nearby danger, current heading, food position |
| Actions | Go straight, turn right, turn left |
| Reward | +10 for eating, −10 for dying or looping too long |
| Policy | Epsilon-greedy (exploration decays over the first 80 games) |
| Model | Neural network (11 → 256 → 3) in PyTorch, with experience replay |

## Original results (2022–2023)

| Games | Behaviour |
|---|---|
| 1–50 | Mostly exploration; scores usually 0–2, best 6 |
| 50–100 | Rapid improvement; best score around 50 |
| 100–150 | Best score 62, mean score about 15 and still rising |

These figures come from the original training runs. New runs will differ, since training
is random.

**Observations:** as training progressed, the agent took more direct paths to the food and
showed movement patterns similar to human strategies, such as folding its body compactly
to keep room to manoeuvre.

## Run it

Requires Python 3 (the human version uses Tkinter, included with most installations).

```bash
python human_snake.py          # play with the arrow keys

pip install -r requirements.txt
python agent.py                # watch the agent learn
python agent.py --games 150 --no-render   # faster, text output only
```

## Project structure

- `human_snake.py`: playable Snake
- `game.py`: game environment for the agent
- `agent.py`: state, exploration strategy and training loop
- `model.py`: neural network and Q-learning update

## Acknowledgements

The AI version follows the approach of Python Engineer's tutorial on teaching an AI to play
Snake. Thanks also to CodeLearn for the introduction to Python, Joan Gort for technical help,
and our supervisor Gerard Gràcia.
