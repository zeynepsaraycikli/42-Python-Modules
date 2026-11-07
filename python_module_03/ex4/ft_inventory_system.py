import sys


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")

    raw_args = sys.argv[1:]
    inventory: dict[str, int] = {}

    for arg in raw_args:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue

        parts = arg.split(":", 1)
        item_name = parts[0]
        qty_str = parts[1]

        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue

        try:
            qty = int(qty_str)
            inventory[item_name] = qty
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")

    print(f"Got inventory: {inventory}")

    item_names = list(inventory.keys())
    print(f"Item list: {item_names}")

    total_items = len(inventory)
    total_qty = sum(inventory.values())
    print(f"Total quantity of the {total_items} items: {total_qty}")

    for item, qty in inventory.items():
        if total_qty > 0:
            pct = (qty / total_qty) * 100.0
            print(f"Item {item} represents {round(pct, 1)}%")
        else:
            print(f"Item {item} represents 0.0%")

    if inventory:
        most_item = None
        most_qty = -1
        least_item = None
        least_qty = None

        for item, qty in inventory.items():
            if qty > most_qty:
                most_qty = qty
                most_item = item
            if least_qty is None or qty < least_qty:
                least_qty = qty
                least_item = item

        print(f"Item most abundant: {most_item} with quantity {most_qty}")
        print(f"Item least abundant: {least_item} with quantity {least_qty}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    inventory_system()
