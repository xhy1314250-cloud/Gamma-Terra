"""Public consistency check. Uses aggregates, no data credentials or orders."""
from decimal import Decimal as D


def run():
    both, future_only, option_only, neither = 18, 3, 0, 15
    n = both + future_only + option_only + neither
    assert n == 36
    for name, wins, total, expected in (
        ("ES", both + future_only, "1945.00", "54.03"),
        ("SPXW", both + option_only, "2793.20", "77.59"),
    ):
        mean = D(total) / n
        assert round(mean, 2) == D(expected)
        print(f"{name}  {wins}/{n}  {wins/n:.1%}  mean USD {mean:.2f}")
    # Extra ES tick on each side, on top of the original assumptions.
    stressed = D("1945.00") / n - 2 * D("12.50")
    assert round(stressed, 2) == D("29.03")
    print(f"ES stressed mean USD {stressed:.2f}")


if __name__ == "__main__":
    run()
