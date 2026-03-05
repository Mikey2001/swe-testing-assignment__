# Quick-Calc

## Project Description
Quick-Calc is a simple calculator application developed for the Advanced Software Engineering course. The application performs basic arithmetic operations including addition, subtraction, multiplication, division, and clearing the result. The project demonstrates good software engineering practices such as version control using GitHub, unit testing, integration testing, and proper documentation.

The main focus of the project is to implement a multi-layered testing strategy to ensure that the calculator functions correctly and handles edge cases such as division by zero.

---

## Features
The Quick-Calc application supports the following operations:

- Addition (e.g., 5 + 3 = 8)
- Subtraction (e.g., 10 − 4 = 6)
- Multiplication (e.g., 6 × 7 = 42)
- Division (handles division by zero gracefully)
- Clear function to reset the result

---

## Setup Instructions

### 1 Clone the Repository
```bash
git clone https://github.com/Mikey2001/swe-testing-assignment__.git
cd swe-testing-assignment

Testing Framework Research
Pytest

Pytest is a modern testing framework for Python that allows developers to write simple and readable test cases. It supports powerful features such as fixtures, parameterized tests, and detailed test result reporting. Pytest is widely used because it requires less boilerplate code and allows developers to focus more on testing logic rather than test structure.

Unittest

Unittest is Python's built-in testing framework inspired by Java's JUnit. It provides a structured way to write and organize test cases using classes and methods. While it is powerful and part of the standard library, it often requires more boilerplate code compared to pytest.

Why Pytest Was Chosen

For this project, pytest was chosen because it is easier to write and read tests, requires less setup, and provides better error messages when tests fail. These advantages make pytest ideal for small to medium-sized projects like Quick-Calc.

Project Structure
swe-testing-assignment
│
├── calculator.py
├── README.md
├── TESTING.md
└── tests
    └── test_calculator.py
Version

Current Release: v1.0.0

This version includes:

Full calculator functionality

Unit tests

Integration tests

Documentation


---

# Step 3: Save the File

Press:


CTRL + S


Then close Notepad.

---

# Step 4: Add README to GitHub

Run these commands:

```cmd
git add README.md
git commit -m "docs: add README documentation"
git push origin main