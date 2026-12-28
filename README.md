# Mechanical Engineering Mini Benchmark

Seventeen mechanical engineering problems for testing AI models. Each has one numeric answer, a stated tolerance and an automatic checker.

Each problem has a tempting shortcut that gives a wrong number. The checker reports when a model took it.

| Problem | Topic | Shortcut being tested |
|---|---|---|
| p1_rotating_disk | Solid mechanics | Ignoring a small central hole |
| p2_curved_beam | Solid mechanics | Using the straight beam formula |
| p3_column | Solid mechanics | Using Euler without checking slenderness |
| p4_sphere_quench | Thermal | Using lumped capacitance when Bi > 0.1 |
| p5_insulated_wire | Thermal | Ignoring the critical insulation radius |
| p6_column_selection | Solid mechanics | Using Euler for every size; missing the fixed-free effective length |
| p7_follower_load | Dynamics and machines | Undamped flutter load |
| p8_rolling_disk | Dynamics and machines | Missing the rolling constraint term |
| p9_planetary_efficiency | Dynamics and machines | Using the fixed-carrier efficiency |
| p10_autofrettage | Solid mechanics | Guessing e |
| p11_reflected_shock | Fluids | Acoustic doubling |
| p12_shell_tube_limit | Thermal | Assuming pure counterflow |
| p13_eccentric_annulus | Fluids | Assuming no change |
| p14_tuned_absorber | Dynamics and machines | Wrong fixed-point formula |
| p15_self_weight | Solid mechanics | Doubling the Euler tip load |
| p16_inversion_pressure | Thermal | Using 6.75 times the critical pressure |
| p17_step_bearing | Fluids | Using the tapered bearing optimum |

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

p7 to p17 are a harder set and have not been run yet.

## Status and limits
- Hand check of the problems by the author: **pending**
- The methods are published, so strong models may pass many of them.
- Source titles for p7 to p17 have not been checked against the books yet.
- The answers are public in `answer_key.json`, so models may see them in future training data.
- Only the final number is graded, not the working.

## How it was made
The problem text, solver and checker were drafted with help from AI tools. Prashant Saini directs and maintains the project.
