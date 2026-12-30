"""Calculate the average Pokémon level for each type in a JSON file."""

import json
from pathlib import Path


def read_pokemon(file_path):
    """Read the Pokémon list from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def group_levels_by_type(pokemon_list):
    """Collect the levels for each Pokémon type."""
    groups = {}

    for pokemon in pokemon_list:
        if not isinstance(pokemon, dict):
            continue

        level = pokemon.get("level")
        types = pokemon.get("type")
        if not isinstance(level, int) or isinstance(level, bool):
            continue

        if isinstance(types, str):
            types = [types]
        if not isinstance(types, list):
            continue

        seen_types = set()
        for item in types:
            if not isinstance(item, str):
                continue
            name = item.strip().title()
            if not name or name in seen_types:
                continue

            seen_types.add(name)
            if name not in groups:
                groups[name] = []
            groups[name].append(level)

    return groups


def show_averages(groups):
    """Display each type and its average level to one decimal place."""
    for name, levels in groups.items():
        average = sum(levels) / len(levels)
        print(f"Type: {name} -> Average level: {average:.1f}")


def main():
    """Read the saved Pokémon and report the averages."""
    file_path = Path(__file__).with_name("pokemon.json")
    try:
        pokemon_list = read_pokemon(file_path)
    except FileNotFoundError:
        print("File not found. Place pokemon.json next to this script.")
        return
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Invalid JSON. Check pokemon.json.")
        return
    except OSError:
        print("Could not read pokemon.json. Check the file permissions.")
        return

    if not isinstance(pokemon_list, list):
        print("Expected a list in pokemon.json.")
        return

    groups = group_levels_by_type(pokemon_list)
    if not groups:
        print("No valid Pokémon levels found.")
        return

    show_averages(groups)


if __name__ == "__main__":
    main()
