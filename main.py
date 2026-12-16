"""Prompt-formula entry built from lock, style, and scene blocks."""

LOCK_BLOCK = "LOCK: same woman, 32, oval face, dark bob with left side part, amber eyes, small mole below left lip, beige trench coat."
STYLE_BLOCK = "STYLE: soft 35mm photo, warm daylight from camera-left, muted teal-and-cream palette, shallow depth of field."
TEMPLATE_LINE = "TEMPLATE: [LOCK] + [STYLE] + [SCENE: place/action] + [WARDROBE CHANGE: none unless listed] + [CAMERA: eye-level, 50mm]. Negative: no new face, no hairstyle change, no extra people, no text."
SCENE_LINES = [
    "SCENE 1: [LOCK][STYLE] reading in a sunlit library.",
    "SCENE 2: [LOCK][STYLE] holding an umbrella at a rainy market.",
    "SCENE 3: [LOCK][STYLE] laughing on a rooftop at golden hour.",
]
CHECK_LINE = "CHECK: mole and bob unchanged? Light still warm from left? Palette still teal/cream? If any answer is no, regenerate with LOCK first and lower scene detail."


def audit_formula(blocks):
    joined = "\n".join(blocks)
    assert len(joined) <= 950, len(joined)
    for marker in ("LOCK:", "STYLE:", "TEMPLATE:", "SCENE 3:", "CHECK:"):
        assert marker in joined, marker
    assert joined.count("[LOCK][STYLE]") == 3
    if "mole" not in joined or "camera-left" not in joined:
        raise ValueError("identity anchor or light direction went missing")
    return joined


def main():
    formula = audit_formula([LOCK_BLOCK, STYLE_BLOCK, TEMPLATE_LINE, *SCENE_LINES, CHECK_LINE])
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(formula)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as out:
            out.write(formula)


if __name__ == "__main__":
    main()
