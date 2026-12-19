"""Wide Plate Steam Off: a three step rescue for scorched rice.

The cold bath stops the base cooking further, the guard layer keeps
char out of the spoon, and spreading the saved rice thin lets the
smoke steam away instead of settling back into the grains.
"""

STEPS = (
    "Off heat, stand pot in sink in 2 cm cold water, lid on, 2 minutes; never stir.",
    "Spoon pale top onto a wide plate, leaving 1 cm above crust; burnt base is lost.",
    "Spread 1 cm thin for 3 minutes to vent smoke, fork fluff once, serve fluffy at once.",
)

MAX_CHARS = 280


def render(steps):
    """Number the steps, one per line, in serving order."""
    return "\n".join(
        f"{number}. {step}" for number, step in enumerate(steps, start=1)
    )


def validate(text):
    """Hold the entry to the gate: three steps, 1 to 280 characters."""
    lines = text.splitlines()
    assert len(lines) == 3, "entry must hold exactly three steps"
    for number, line in enumerate(lines, start=1):
        assert line.startswith(f"{number}. "), "steps must stay in order"
        assert len(line) > 12, "each step must say something useful"
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the length gate"
    return text


def output_path():
    """Prefer the harness output folder, fall back beside this file."""
    import os
    from pathlib import Path

    target = Path("/output/entry.txt")
    try:
        os.makedirs(target.parent, exist_ok=True)
    except OSError:
        return Path(__file__).resolve().parent / "entry.txt"
    if os.access(target.parent, os.W_OK):
        return target
    return Path(__file__).resolve().parent / "entry.txt"


def main():
    entry = validate(render(STEPS))
    path = output_path()
    path.write_text(entry, encoding="utf-8")
    print(entry)
    print(f"[{len(entry)} characters -> {path}]")


if __name__ == "__main__":
    main()
