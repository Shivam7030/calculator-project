Python Calculator Project (Beginner Friendly)

This is a simple Python project where I built a Calculator class and wrote pytest tests for it.
The project also includes GitHub Actions CI to automatically run tests when I push code.

* Project Structure
calculator-project/
│
├── Calculator/
│   ├── __init__.py
│   └── calculator.py
│
├── tests/
│   └── test_calculator.py
│
├── requirements.txt
└── README.md

* Features

Add two numbers

Subtract numbers

Divide numbers

Prevent divide-by-zero

Unit tests using pytest

Mocking using monkeypatch

GitHub Actions CI Pipeline

* How to Run Locally
1 Clone the project
git clone <YOUR-GITHUB-REPO-URL>
cd calculator-project

2 Create a Virtual Environment (Windows)
python -m venv .venv
.venv\Scripts\activate

3 Install dependencies
pip install -r requirements.txt

4 Run tests
pytest -q

* GitHub Actions CI

This project uses GitHub Actions to run tests automatically when:

Code is pushed

A pull request is created

CI file is inside:

.github/workflows/python-tests.yml

* What I Learned

Working with Python packages

Creating a virtual environment

Using pytest for testing

Mocking with monkeypatch

Creating a CI pipeline

Organizing code professionally

 * Contributions

This project is beginner-friendly.
You are welcome to contribute or suggest improvements!

* End of README
