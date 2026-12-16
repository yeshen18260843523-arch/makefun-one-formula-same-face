"""Reusable same-face image prompt formula."""

import os

LOCK_BLOCK = (
    "Mara, 30, oval face, copper bob, green eyes, mole on left cheek, "
    "watercolor style, teal-and-amber palette, soft window light, 85mm"
)

FORMULA_LINES = [
    "ONE FORMULA, SAME FACE",
    "LOCK (paste verbatim): [name, age, face, hair, eyes, mark, style, palette, light/lens].",
    "TEMPLATE: Portrait of [LOCK], wearing [outfit], in [scene], [expression], same face.",
    f"Example lock: {LOCK_BLOCK}.",
    "1) Mara [lock], yellow raincoat, rainy bookshop, laughing, same face.",
    "2) Mara [lock], navy suit, rooftop garden, calm half-smile, same face.",
    "3) Mara [lock], cream sweater, dawn kitchen, sleepy smile, same face.",
    "Swap [lock] for the full block; change only outfit, scene, expression.",
    "CHECKLIST: Likeness drift? Re-paste lock first, cut scene detail. Light mismatch? Repeat locked light/lens last. Palette creep? Delete new colors, restate palette. One slot at a time; reuse seed/reference if available.",
]

ENTRY = "\n".join(FORMULA_LINES)


def audit_formula(text: str) -> str:
    if len(text) > 950:
        raise ValueError("formula exceeds 950 characters")
    for marker in ("LOCK", "TEMPLATE", "CHECKLIST", "Mara"):
        if marker not in text:
            raise ValueError(f"formula missing {marker}")
    if text.count("same face") < 4:
        raise ValueError("each scene must repeat the same-face anchor")
    if text.endswith("\n"):
        raise ValueError("formula must not end with a newline")
    return text


def emit_formula() -> None:
    body = audit_formula(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(body)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as sink:
            sink.write(body)


if __name__ == "__main__":
    emit_formula()
