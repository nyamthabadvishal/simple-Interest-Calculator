"""Core calculations for the Simple Interest Calculator."""


def calculate_simple_interest(principal, rate, time):
    """
    Calculate simple interest.

    Formula: SI = (P * R * T) / 100

    P = principal, R = annual rate (percent), T = time in years.
    """
    values = (principal, rate, time)
    if any(not isinstance(value, (int, float)) for value in values):
        raise TypeError("Principal, rate, and time must be numbers.")
    if any(value < 0 for value in values):
        raise ValueError("Principal, rate, and time cannot be negative.")

    return (principal * rate * time) / 100


def calculate_total_amount(principal, interest):
    """Return the principal plus the calculated interest."""
    if not isinstance(principal, (int, float)) or not isinstance(interest, (int, float)):
        raise TypeError("Principal and interest must be numbers.")
    if principal < 0 or interest < 0:
        raise ValueError("Principal and interest cannot be negative.")

    return principal + interest
