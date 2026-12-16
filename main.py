"""Save the Oversalted Soup - make.fun entry."""

ENTRY = (
    "1. Ladle 2 cups of salty broth into a jug; set aside.\n"
    "2. Add 3 cups hot water, 1 diced potato, 1 chopped carrot, "
    "and 1/2 cup red lentils to the pot.\n"
    "3. Simmer 12 minutes until lentils soften; stir twice.\n"
    "4. Stir in 1 teaspoon lemon juice and 1 teaspoon sugar; taste.\n"
    "5. Still salty? Add reserved broth back only 1/2 cup at a time, "
    "or more hot water.\n"
    "6. Finish with a knob of butter and fresh herbs; serve.\n"
    "Why it works: extra water and unsalted vegetables dilute the salt "
    "in every spoonful instead of masking it."
)


def validate():
    assert 1 <= len(ENTRY) <= 780, "gate: 1-780 characters"
    assert len(ENTRY.split()) <= 120, "brief: at most 120 words"
    assert "http" not in ENTRY, "no links"
    return True


def main():
    validate()
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
