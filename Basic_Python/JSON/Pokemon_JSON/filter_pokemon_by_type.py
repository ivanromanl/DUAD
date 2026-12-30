"""Find all Pokémon of a given type in a JSON file."""

import json
from pathlib import Path


def read_pokemon(file_path):
    """Read the Pokémon list from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def normalize_type(value):
    """Normalize English and Spanish type names."""
    translations = {
        "agua": "water",
        "fuego": "fire",
        "eléctrico": "electric",
        "electrico": "electric",
        "planta": "grass",
        "veneno": "poison",
    }
    value = value.strip().lower()
    return translations.get(value, value)


def filter_by_type(pokemon_list, requested_type):
    """Return the names of all matching Pokémon."""
    matches = []
    target = normalize_type(requested_type)

    for pokemon in pokemon_list:
        if not isinstance(pokemon, dict) or not pokemon.get("name"):
            continue

        types = pokemon.get("type", [])
        if isinstance(types, str):
            types = [types]

        if isinstance(types, list):
            for item in types:
                if isinstance(item, str) and normalize_type(item) == target:
                    matches.append(pokemon["name"])
                    break

    return matches


def main():
    """Ask for a type and display the matching Pokémon."""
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

    requested_type = input("Enter a Pokémon type (Fire, Water, Electric): ").strip()
    while not requested_type:
        requested_type = input("Please enter a Pokémon type: ").strip()

    matches = filter_by_type(pokemon_list, requested_type)
    if matches:
        print("Matching Pokémon:")
        for name in matches:
            print(name)
    else:
        print("No Pokémon found for this type.")


if __name__ == "__main__":
    main()
