# DSA — Data Structures and Algorithms in Python

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.14%2B-blue.svg)](https://www.python.org)
[![pytest](https://img.shields.io/badge/pytest-8.x-green.svg)](https://docs.pytest.org/)
[![CI](https://github.com/mThanuj/dsa/actions/workflows/ci.yml/badge.svg)](https://github.com/mThanuj/dsa/actions/workflows/ci.yml)
[![Contributor Covenant](https://img.shields.io/badge/Contributor%20Covenant-v2.1-ff69b4.svg)](CODE_OF_CONDUCT.md)

A personal collection of classic **Data Structures and Algorithms** implemented in **Python**, organized as a Python package. Each algorithm is written from scratch (no third-party libraries) and paired with **pytest** tests to verify correctness.

> 🎯 The goal of this repository is to build a clean, well-tested, and easy-to-read reference library of fundamental algorithms, one topic at a time.

> 🧠 **Note to contributors:** This is a **learning project**. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) — especially the **no-AI policy** and the **use-existing-packages** rule — before opening a PR.

---

## 📑 Table of Contents

- [DSA — Data Structures and Algorithms in Python](#dsa--data-structures-and-algorithms-in-python)
  - [📑 Table of Contents](#-table-of-contents)
  - [🔍 Overview](#-overview)
  - [✨ Features](#-features)
  - [📂 Project Structure](#-project-structure)
  - [✅ Prerequisites](#-prerequisites)
  - [🚀 Getting Started](#-getting-started)
    - [1. Clone the repository](#1-clone-the-repository)
    - [2. Verify the setup](#2-verify-the-setup)
  - [🛠 Running Tests & Linting](#-running-tests--linting)
    - [Run all unit tests](#run-all-unit-tests)
    - [Run a specific test file](#run-a-specific-test-file)
    - [Run linters (ruff & mypy)](#run-linters-ruff--mypy)
    - [Run benchmarks](#run-benchmarks)
  - [📚 Implemented Algorithms](#-implemented-algorithms)
    - [📦 Arrays](#-arrays)
  - [🤝 Contributing](#-contributing)
  - [📄 License](#-license)
  - [🌟 Acknowledgements](#-acknowledgements)

---

## 🔍 Overview

This repository contains implementations of common algorithms, starting with **array algorithms**. Every implementation:

- Lives in its own module under a topic-specific package (e.g., `dsa.arrays`).
- Follows a simple, consistent API (a function or method for the main operation).
- Reuses shared helpers where appropriate.
- Ships with unit tests using **pytest**.

The project is intentionally lightweight — just **Python + pytest** — so you can clone, install dependencies, and run the tests in seconds.

---

## ✨ Features

- ✅ **Pure Python** implementations (no external algorithm libraries).
- ✅ **pytest** unit tests for every algorithm with comprehensive edge-case coverage.
- ✅ **Topic-based packaging** (e.g., `arrays`, `searching`, `sorting`, …) for scalability.
- ✅ **Ruff** for fast linting and **mypy** for static type checking.
- ✅ **Python 3.14+** — uses the latest language features.
- ✅ **Clean & readable** code, ideal for learning and interview prep.

---

## 📂 Project Structure

```
dsa/
├── pyproject.toml
├── .gitignore
├── LICENSE
├── README.md
├── CONTRIBUTING.md
├── conftest.py
├── requirements-dev.txt
├── create-probem.py
└── src/
    └── dsa/
        ├── __init__.py
        └── <topic>/              # One package per existing topic
            ├── __init__.py
            └── <algorithm>.py     # One module per algorithm
└── tests/
    └── <topic>/                  # Mirror of the source package structure
        ├── __init__.py
        └── test_<algorithm>.py    # Tests for the corresponding algorithm
```

| Path | Purpose |
| --- | --- |
| `pyproject.toml` | Project configuration (dependencies, tool settings, Python version). |
| `conftest.py` | Pytest configuration and shared fixtures. |
| `requirements-dev.txt` | Development dependencies (pytest, pytest-benchmark, ruff, mypy). |
| `src/dsa/<topic>/` | Production source code (algorithm implementations), grouped by topic. |
| `tests/<topic>/` | Unit tests for the corresponding implementations. |

---

## ✅ Prerequisites

Make sure you have the following installed:

- **Python 3.14** or newer
  - Check with: `python --version`
- **Git** (to clone the repository)

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mThanuj/dsa.git
cd dsa
```

### 2. Verify the setup

```bash
# (Optional but recommended) Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt

# Run the test suite
pytest
```

If all tests pass, you're ready to go! 🎉

---

## 🛠 Running Tests & Linting

### Run all unit tests

```bash
pytest
```

### Run a specific test file

```bash
pytest tests/arrays/test_sort_an_array_of_0_1_2.py
```

### Run linters (ruff & mypy)

```bash
ruff check src/
mypy src/
```

### Run benchmarks

```bash
pytest --benchmark-only
```

---

## 📚 Implemented Algorithms

Every algorithm lives in its own module under a topic-specific package (e.g., `dsa.arrays`) and follows a uniform API: call the function (or method) with the input.

```python
from dsa.arrays.maximum_subarray_sum import maximum_subarray_sum

arr = [ -2, 1, -3, 4, -1, 2, 1, -5, 4 ]
result = maximum_subarray_sum(arr)
```

The tables below are the **source of truth** for what's implemented. New topics and entries are added here as they're solved — keep the columns consistent: a **name → file link**, a short **description**, **pointers** on how the algorithm is meant to be reasoned about (key invariant, core idea, common pitfalls), a **time complexity**, and a **space complexity**.

> 💡 **Adding a new entry?** Append a new row to the relevant topic's table, or create a new `### <Topic>` section with the same five columns. Keep the package link right under the topic heading.

### 📦 Arrays

> 📖 Package: [`dsa.arrays`](src/dsa/arrays/)

| Name | Description | Pointers | Time | Space |
| --- | --- | --- | --- | --- |
| [maximum_subarray_sum](src/dsa/arrays/maximum_subarray_sum.py) | Finds the contiguous subarray with the largest sum using Kadane's algorithm. | Maintain `max_ending_here` and `max_so_far`; update `max_ending_here = max(num, max_ending_here + num)` at each step; track the global maximum in `max_so_far`. | `O(n)` | `O(1)` |
| [sort_an_array_of_0_1_2](src/dsa/arrays/sort_an_array_of_0_1_2.py) | Sorts an array containing only 0s, 1s, and 2s in-place using the Dutch National Flag algorithm. | Three-pointer approach: `low`, `mid`, `high`. When `arr[mid] == 0`, swap with `low` and advance both; when `arr[mid] == 1`, advance `mid`; when `arr[mid] == 2`, swap with `high` and decrement `high`. | `O(n)` | `O(1)` |
| [majority_element_I](src/dsa/arrays/majority_element_I.py) | Finds the element that appears more than ⌊n/2⌋ times using Boyer-Moore majority vote algorithm. | Track a `candidate` and `count`; increment count when the current element matches the candidate, decrement otherwise; when count reaches 0, pick the current element as the new candidate. | `O(n)` | `O(1)` |
| [stock_buy_and_sell](src/dsa/arrays/stock_buy_and_sell.py) | Finds the maximum profit from buying and selling a stock once (single transaction). | Track `min_price` seen so far and `max_profit` = max(current price - min_price). Single linear scan. | `O(n)` | `O(1)` |
| [rearrange_array_elements_by_sign_equal_positives_and_negatives](src/dsa/arrays/rearrange_array_elements_by_sign_equal_positives_and_negatives.py) | Rearranges an array with equal numbers of positive and negative integers so that they alternate in sign. | Two-pointer approach: place positives at even indices and negatives at odd indices by iterating through the input and filling a result array. | `O(n)` | `O(n)` |
| [longest_subarray_with_sum_k](src/dsa/arrays/longest_subarray_with_sum_k.py) | Finds the length of the longest subarray whose sum equals a given target `k`. | Use a prefix sum and hash map; for each prefix sum, check if `prefix_sum - k` exists in the map to find subarrays summing to `k`; update max length accordingly. | `O(n)` | `O(n)` |

---

## 🤝 Contributing

Contributions are welcome! But this is a **learning project**, so please take a moment to read **[`CONTRIBUTING.md`](CONTRIBUTING.md)** before opening an issue or PR. The guide covers:

- 🧠 **The no-AI policy** — write the **code (logic)** of your contribution yourself. AI is fine as a tutor (explaining concepts, reviewing your approach, etc.), and AI help is also welcome for **non-logic tasks** like drafting **documentation** (e.g., the README entries for the algorithm tables) or commit messages. The "no-AI author" rule applies to the implementation itself — never paste AI-generated algorithm code, tests, or business logic into this repo.
- 📦 **Use existing packages** — add your `.py` files to the packages already in the repo (e.g., `dsa.arrays`). Don't create new topic packages; if you think one is needed, open an issue first.
- 🛠 **Development setup** (Python 3.14, pytest, ruff, mypy)
- 📏 **Coding conventions** (Python style, naming, type hints, docstrings)
- ✅ **Testing guidelines** (typical, edge, and adversarial cases)
- 💬 **Commit message conventions** (Conventional Commits)
- 🔁 **Pull request process** (branching, review, merge)

Quick start:

1. **Fork** the repository.
2. **Create a feature branch** from `main`:

   ```bash
   git checkout -b feat/your-algorithm-name
   ```

3. **Add your new algorithm** as a `.py` file inside one of the **existing** topic packages (and a matching `test_<algorithm>.py` in the parallel test directory).
4. **Run the full test suite** locally:

   ```bash
   pytest
   ```

5. **Open a Pull Request** against `main`.

> 📖 The full guide ([`CONTRIBUTING.md`](CONTRIBUTING.md)) is the source of truth — please give it a read before opening your first PR.

---

## 📄 License

This project is licensed under the **MIT License** — a short, permissive license that lets people do almost anything they want with the code, including using it commercially, as long as the copyright notice and license terms are preserved.

See the full license text in the [`LICENSE`](LICENSE) file.

```
MIT License

Copyright (c) 2026 mThanuj

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🌟 Acknowledgements

- Inspired by classic algorithm textbooks (CLRS, _Introduction to Algorithms_).
- Powered by [pytest](https://docs.pytest.org/) and [ruff](https://docs.astral.sh/ruff/).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/mThanuj">@mThanuj</a>
</p>
