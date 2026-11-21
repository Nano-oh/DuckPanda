# PyDuck 🐤
Initial Description (Jeo)
>PyDuck or we can call it so "DuckReport" is an object-oriented data science library inspired by rubber duck debugging. Import .ipynb or .py files, explain your code, and get a duck Score evaluating how accurately your explanation matches your code's actual logic

[![Python](https://img.shields.io/badge/python-3.15%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/badge/pypi-pyduck-orange.svg)](https://pypi.org/)

**Explain your code to the duck and see if your explanation actually matches what your code does.**

> Initial Plan note sa team (remove lang later)
>* **Notebook & Script Support:** Load `.ipynb` or `.py` files and pair code blocks with written explanations.
>* **Code vs. Explanation Evaluation:** Analyze code structure and compare it against the user's explanation
>* **0–100 Duck Rating System:** Score explanations from **0 Ducks** (completely unrelated to the code) to **100 Ducks** (accurate, thorough explanation), paired >with helpful feedback on missed details.
>* **Modular OOP Design:** Built around extensible components like `BaseScorer` and `DuckReport` so new scoring rules can be added cleanly.
