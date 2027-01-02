# 2 January 2027

- `quantum/small_errors_add_up.py`: what five errors per million means for a long calculation. Plain Python, a simple model. Source of the input: [arXiv 2610.24077](https://arxiv.org/abs/2610.24077).
- `generative-ai/runs_or_right.py`: three functions that all run, and a test showing that only one is right. Hand-written examples. Background: [arXiv 2612.12651](https://arxiv.org/abs/2612.12651).
- `cybersecurity/check_workflows.py`: a read-only check of GitHub Actions workflow files. Needs `pip install pyyaml`. It does not detect the flaw that GitHub fixed on 30 December 2026. The two files in `samples/` are for trying it out: copy them to a test folder's `.github/workflows/`.
