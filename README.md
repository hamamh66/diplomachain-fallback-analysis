# DiplomaChain fallback analysis

**H. Hamam · Software 1.0.0 · Analysis notebook v4**

This standalone analysis accompanies the DiplomaChain incident-response study. Open DiplomaChain_MAS_v4.ipynb in Jupyter and run all cells with Python 3.10 or later, or run `python3 verify.py` in this directory. No package installation is required for the command-line run. CSV exports are included.

## When does the benefit disappear?

In 3,600 matched comparisons with a guard and three attempts, fallback converted 638 failures into successes and 294 successes into failures. The two incident types responsible for the losses were legitimate traffic peaks and probe failures. Assigning those two types equal shares of a combined weight p and dividing the remaining weight equally among the other 16 types gives an expected change of 0.199375(1−p) − 0.735p. It crosses zero at 21.34%. This exploratory result depends on the trial mix. It is not a measured production threshold.

## Scope

The notebook embeds matched binary success outcomes derived from the main DiplomaChain factorial replay (ten policies, 18 types, 20 seeds, four guard and attempt settings, fallback off and on). A separate fixed-validator replay includes two local Qwen3-VL 4B checkpoints, H and J, and two controls. Identical prompts reused decisions. No model weights, raw network traces, credentials or live infrastructure are needed. The analysis starts from recorded outcomes. It cannot reproduce inference or independently validate the simulator. The notebook documents the encoding and verifies the decoded data digest.

The file transitions.csv covers the main guard-on, three-attempt configuration. Each row accounts for 20 seeds. The curve.csv file reports percentage-point changes for 101 hypothetical incident mixes. Software authorship concerns this analysis package only. The study is a collaborative work.

MIT License. AI assistance was used for code preparation and verification.
