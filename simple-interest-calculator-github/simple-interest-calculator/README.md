# Simple Interest Calculator (Python)

A beginner-friendly Python project that calculates simple interest and the total amount payable using the principal, annual interest rate, and time in years.

## Formula

**Simple Interest (SI) = (P × R × T) / 100**

Where:
- `P` = Principal amount
- `R` = Annual rate of interest (in percent)
- `T` = Time (in years)

**Total Amount = Principal + Simple Interest**

## Features

- Accepts principal, annual interest rate, and time from the user.
- Calculates simple interest and total amount.
- Checks for invalid text input and negative values.
- Includes unit tests for the calculation functions.
- Uses only Python's standard library; no external packages are required.

## Project structure

```text
simple-interest-calculator/
├── main.py
├── calculator.py
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── simple-interest.sh
└── tests/
    └── test_calculator.py
```

## Requirements

- Python 3.8 or later
- No third-party Python packages

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## Example

```text
==========================================
       SIMPLE INTEREST CALCULATOR
==========================================
Enter principal amount: 10000
Enter annual interest rate (%): 5
Enter time (in years): 2

---------- RESULT ----------
Principal amount : 10,000.00
Interest rate    : 5.00% per year
Time             : 2 year(s)
Simple interest  : 1,000.00
Total amount     : 11,000.00
----------------------------
```

## Run the tests

From the project folder, run:

```bash
python -m unittest discover -s tests -v
```

## Upload this project to GitHub

Create a new empty repository on GitHub. Then open a terminal in this project folder and run:

```bash
git init
git add .
git commit -m "Add simple interest calculator project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/simple-interest-calculator.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use your repository's actual URL.

## License

This project is available under the MIT License. See [LICENSE](LICENSE).


## Run the Bash calculator

On Linux, macOS, or Windows using Git Bash or WSL:

```bash
bash simple-interest.sh
```

The script asks for principal, annual interest rate, and time in years, then displays the simple interest and total amount. It uses `awk` for decimal calculations.

## Community guidelines

Please read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before participating. Contribution instructions are in [CONTRIBUTING.md](CONTRIBUTING.md).
