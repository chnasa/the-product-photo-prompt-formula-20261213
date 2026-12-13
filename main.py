"""The Product Photo Prompt Formula — make.fun entry.

One reusable AI image prompt formula that turns any small product into a
studio-quality e-commerce photo: a fill-in template with every photographic
decision locked (lighting, background, camera angle, lens, style) plus one
filled example on a specific small product, under 120 words in all.

Only the bracketed words change per product; every other decision stays
locked, so a seller swaps one or two words and pastes the formula into an
image tool. The text is final; this module writes it out byte-for-byte,
deterministically, every run.
"""

import os

ENTRY = (
    "FORMULA, the 30/85 studio lock (swap only brackets): one product, "
    "one shadow, zero distractions. Studio e-commerce photo of "
    "[PRODUCT: color + material], centered, three-quarter view from 30 "
    "degrees above, 85mm lens at f/8, label and edges tack-sharp, "
    "proportions undistorted. Lighting: softbox key 45 degrees left, "
    "white bounce-card fill right, slim rim light behind, one soft shadow "
    "beneath. Background: seamless [warm white] sweep, no horizon line; "
    "no props, hands, text, or logos. Style: premium catalogue, "
    "true-to-life color, soft contrast, square crop, product fills 70% "
    "of frame.\n"
    "EXAMPLE: matte sage-green ceramic mug, handle right, on a warm-white "
    "sweep; softbox left, bounce fill right, rim light behind; 30-degree "
    "three-quarter view, 85mm f/8, square catalogue shot."
)

# Brief limits, kept next to the text so a future edit that breaks them
# fails loudly instead of silently failing the gate.
assert 1 <= len(ENTRY) <= 780, len(ENTRY)  # gate: 1-780 characters
assert len(ENTRY.split()) < 120, len(ENTRY.split())  # brief: under 120 words


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
