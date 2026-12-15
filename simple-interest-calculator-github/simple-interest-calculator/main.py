"""Command-line interface for the Simple Interest Calculator."""

from calculator import calculate_simple_interest, calculate_total_amount


def get_positive_number(prompt):
    """Read a non-negative number from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def should_calculate_again():
    """Ask whether to start another calculation."""
    while True:
        answer = input("\nCalculate another amount? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def calculate_once():
    """Collect inputs and display one calculation result."""
    principal = get_positive_number("Enter principal amount: ")
    rate = get_positive_number("Enter annual interest rate (%): ")
    time = get_positive_number("Enter time (in years): ")

    interest = calculate_simple_interest(principal, rate, time)
    total = calculate_total_amount(principal, interest)

    print("\n---------- RESULT ----------")
    print(f"Principal amount : {principal:,.2f}")
    print(f"Interest rate    : {rate:.2f}% per year")
    print(f"Time             : {time:g} year(s)")
    print(f"Simple interest  : {interest:,.2f}")
    print(f"Total amount     : {total:,.2f}")
    print("----------------------------")


def main():
    print("=" * 42)
    print("       SIMPLE INTEREST CALCULATOR")
    print("=" * 42)

    while True:
        calculate_once()
        if not should_calculate_again():
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
