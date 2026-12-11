PLACEHOLDER = "[Placeholder: write this advice from approved sources]"

ADVICE = {
    "Demo species (placeholder)": {
        "about": PLACEHOLDER,
        "by_location": {
            "In stored product": PLACEHOLDER,
            "On packaging": PLACEHOLDER,
            "Floor or walls": PLACEHOLDER,
            "In a trap": PLACEHOLDER,
            "On equipment": PLACEHOLDER,
            "Other": PLACEHOLDER,
        },
        "by_quantity": {
            "One": PLACEHOLDER,
            "A few": PLACEHOLDER,
            "Many": PLACEHOLDER,
        },
    }
}


def get_advice(species, location, quantity):
    rules = ADVICE.get(species)
    if rules is None:
        return None
    return [
        rules["about"],
        rules["by_location"][location],
        rules["by_quantity"][quantity],
    ]
