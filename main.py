"""The Fridge at 3 A.M. — the cake pleads innocent.

One frame, one joke, readable at thumbnail size: under the cold fridge
light, a chocolate cake with a huge bite missing shrugs with crumbs all
over its guilty face and sweat on its brow, while the milk carton and the
pickle jar point at it in unison from the shelf above. The leftover pizza
and the eggs keep quiet. The tribunal has already reached its verdict;
the cake is the only one still pretending.

The program writes the single entry image to /output/entry.png. The image
is a 1024x1024 JPEG, comfortably under the 1 MiB gate, shipped beside this
file as entry.jpg and copied out byte for byte.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
DESTINATION = Path("/output/entry.png")
GATE_BYTES = 1_048_576  # 1 MiB, the scorer's ceiling
JPEG_MAGIC = b"\xff\xd8\xff"


def load_entry() -> bytes:
    """Read the shipped image and check it against the gate before writing."""
    data = SOURCE.read_bytes()
    if not data.startswith(JPEG_MAGIC):
        raise ValueError("entry.jpg is not a JPEG")
    if len(data) > GATE_BYTES:
        raise ValueError(f"entry image is {len(data)} bytes, over the 1 MiB gate")
    return data


def main() -> None:
    data = load_entry()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(data)


if __name__ == "__main__":
    main()
