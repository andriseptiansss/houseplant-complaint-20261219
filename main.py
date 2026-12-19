"""The fern on the bathroom shelf finally texts back."""

import os

# Draft notes, kept honest:
# - "please water me" was too polite, nobody laughs at a request.
# - the cactus bragging angle felt used up.
# What stuck was the mirror. A thirsty plant licking condensation
# at dawn is a picture you can see. Rent as the sting read vague
# out loud though. Petty revenge landed harder: it has been
# telling the cactus the owner is dead.

DAY_COUNT = 7
WAKE_UP = "6am"


def complaint() -> str:
    opener = f"day {DAY_COUNT}. no water."
    confession = f"i've been licking condensation off your bathroom mirror at {WAKE_UP}"
    sting = "and telling the cactus you're dead"
    return f"{opener} {confession} {sting}"


def main() -> None:
    line = complaint()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    out_dir = "/output" if os.path.isdir("/output") else "."
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} chars -> {target})")


if __name__ == "__main__":
    main()
