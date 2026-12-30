"""Annual compounding example. Original exercise by Upkar Lidder (IBM)."""

from decimal import Decimal, InvalidOperation


def compound_interest(p, t, r):
    """Return the final balance, including principal, as in the original API."""
    return p * (1 + r / 100) ** t


def main():
    try:
        p = Decimal(input("Enter the principal amount: "))
        t = Decimal(input("Enter the time period in years: "))
        r = Decimal(input("Enter the annual interest rate (%): "))
        if not all(
            x.is_finite() and 0 <= x <= cap
            for x, cap in ((p, 1_000_000_000), (t, 100), (r, 100))
        ):
            raise ValueError
        total = compound_interest(p, t, r)
        print(f"Compound interest earned: {total - p:.2f}")
        print(f"Final balance: {total:.2f}")
    except (EOFError, InvalidOperation, ValueError):
        raise SystemExit(
            "Use non-negative numbers up to 1 billion, 100 years and 100%."
        )


if __name__ == "__main__":
    main()
