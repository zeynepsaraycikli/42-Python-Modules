def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "grams":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} total")
    elif unit == "area":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} meters")
    elif unit == "packets":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} available")
