# Contributing to Simple Interest Calculator

Thank you for considering contributing! Contributions such as bug reports, documentation improvements, tests, and code changes are welcome.

## Getting Started

1. Fork this repository on GitHub.
2. Clone your fork:

   ```bash
   git clone https://github.com/YOUR-USERNAME/simple-interest-calculator.git
   cd simple-interest-calculator
   ```

3. Make sure Python 3.8 or later is installed if you are working on the Python version.
4. Create a branch for your change:

   ```bash
   git checkout -b feature/your-change
   ```

## Making Changes

- Keep code simple and readable.
- Use clear function and variable names.
- Explain non-obvious logic with comments.
- Keep the simple-interest formula correct: `SI = (P * R * T) / 100`.
- Validate user input and handle invalid values gracefully.
- Add or update tests when changing Python calculation logic.
- Update the README if commands or project behavior change.

## Running Tests

Run the Python tests from the project root:

```bash
python -m unittest discover -s tests -v
```

Try the Bash calculator with:

```bash
bash simple-interest.sh
```

## Submitting a Pull Request

1. Check your changes and run the relevant tests.
2. Commit with a clear message:

   ```bash
   git add .
   git commit -m "Describe your change"
   ```

3. Push your branch:

   ```bash
   git push origin feature/your-change
   ```

4. Open a pull request against the original repository.
5. Describe what you changed and why. Include sample output for user-facing changes.

## Reporting Bugs

When opening an issue, include:
- A clear description of the problem.
- Steps to reproduce it.
- Expected and actual behavior.
- Your operating system and relevant Python or Bash version.

Please follow the project's [Code of Conduct](CODE_OF_CONDUCT.md).
