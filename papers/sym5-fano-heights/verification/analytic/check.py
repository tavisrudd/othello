"""Check the interval and agreement of the two rounded analytic certificates."""

import json
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(directory, mode, settings):
    data = json.loads((directory / f"{mode}.json").read_text())
    fields = ("cutoff", "bits", "inverse_step", "grid_half_width",
              "coefficient_line", "log_taylor_order")
    require(tuple(data[key] for key in fields) == settings, f"{mode} settings")
    require(data["schema"] == 1 and data["denominator_power_of_ten"] == 52,
            f"{mode} schema")
    require(data["curve"] == [0, -1, 0, -77, 289], f"{mode} curve")
    require(data["conductor"] == 2**12 * 11**5 and data["root_number"] == 1,
            f"{mode} functional equation")
    denominator = 10**data["denominator_power_of_ten"]
    constant = tuple(map(int, data["completed_constant"]))
    require(constant[0] < 0 < constant[1], f"{mode} central value")
    lower, upper = map(int, data["uncompleted_quadratic"])
    require(20 * denominator < lower < upper < 21 * denominator,
            f"{mode} derivative magnitude")
    require((upper - lower) * 10**37 < upper + lower,
            f"{mode} relative radius")
    # The companion paper bounds the second derivative independently of vanishing.
    require(200733055 * denominator < lower * 10**7
            and upper * 10**7 < 200734855 * denominator, f"{mode} companion paper derivative")
    # The full interval also fits the range the companion derives assuming L(3)=0.
    # This containment tests consistency and cannot establish vanishing.
    require(200733950 * denominator < lower * 10**7
            and upper * 10**7 < 200733965 * denominator, f"{mode} companion paper leading term")
    return lower, upper


def main(directory):
    primary = read(directory, "primary", (9000000, 192, 20, 800, 43, 54))
    control = read(directory, "control", (11000000, 224, 22, 920, 46, 60))
    require(max(primary[0], control[0]) < min(primary[1], control[1]),
            "the two certificates must overlap")
    print("Both relative radii are below 1e-37. The two enclosures overlap.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
