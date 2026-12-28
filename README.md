# Mechanical Engineering Mini Benchmark

Six solid mechanics and thermal problems for testing AI models. Each has one numeric answer, a stated tolerance and an automatic checker.

Each problem has a tempting shortcut that gives a wrong number. The checker reports when a model took it.

| Problem | Topic | Shortcut being tested |
|---|---|---|
| p1_rotating_disk | Solid mechanics | Ignoring a small central hole |
| p2_curved_beam | Solid mechanics | Using the straight beam formula |
| p3_column | Solid mechanics | Using Euler without checking slenderness |
| p4_sphere_quench | Thermal | Using lumped capacitance when Bi > 0.1 |
| p5_insulated_wire | Thermal | Ignoring the critical insulation radius |
| p6_column_selection | Solid mechanics | Using Euler for every size; missing the fixed-free effective length |

## How to use it
Python 3.8 or later. Nothing to install.

1. Give a model the text of one file from `problems/`, in a new chat with no tools.
2. Save its full reply as `answers/<model name>/<problem id>.txt`. For repeat runs, use `<problem id>_run2.txt` and so on.
3. Run `python check.py`.

`python solve.py` recalculates every answer. `python -m unittest discover tests` tests the checker.

## Results
One run per model, in the chat apps, on 28 December 2026. p1 to p5 were asked together in one chat and p6 in its own chat. The prompt told the model not to use web search or run code.

| Model | p1 | p2 | p3 | p4 | p5 | p6 |
|---|---|---|---|---|---|---|
| ChatGPT, free version (model name not shown; Think setting not recorded) | pass | pass | pass | pass | pass | pass |
| Claude Opus 5.6 | not run | not run | not run | not run | not run | pass |

ChatGPT passed all six and Claude Opus 5.6 passed p6, so these problems do not yet separate strong models. p6 was asked in its own chat.

## Status and limits
- Hand check of the problems by the author: **pending**
- These are standard textbook methods, so strong models may pass all of them. Harder versions are planned.
- The answers are public in `answer_key.json`, so models may see them in future training data.
- Only the final number is graded, not the working.

## How it was made
The problem text, solver and checker were drafted with help from AI tools. Prashant Saini directs and maintains the project.
