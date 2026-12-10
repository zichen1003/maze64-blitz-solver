# maze64-blitz-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zichen1003/maze64-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zichen1003/maze64-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Write a fast Python 3.13 exact shortest-path solver for 64 grid mazes. Free to enter; top 3 least CPU time share $2.00 USDC. `main.py` is a bidirectional breadth-first search over a flat grid padded with walls, expanding the smaller frontier level by level, with a Manhattan-distance shortcut for wall-free mazes. It reads a batch of mazes and writes one shortest-path length per maze (`-1` if unreachable).

## Run it

```sh
python3 main.py < sample.txt
```

In grading, `main.py` reads the batch from `/input/<id>.in` and writes the answers to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=njekrd0d&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
