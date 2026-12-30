"""Display the name, type, and level of each Pokémon in a JSON file."""

import json
from pathlib import Path


def read_pokemon(file_path):
    """Read the Pokémon list from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def show_pokemon(pokemon_list):
    """Print the details of each Pokémon."""
    for pokemon in pokemon_list:
        if not isinstance(pokemon, dict) or not all(
            key in pokemon for key in ("name", "type", "level")
        ):
            print("Skipping an entry with missing Pokémon details.")
            continue

        print(f"Name: {pokemon['name']}")
        print(f"Type: {pokemon['type']}")
        print(f"Level: {pokemon['level']}")
        print()


def main():
    """Load and display the saved Pokémon."""
    file_path = Path(__file__).with_name("pokemon.json")
    try:
        pokemon_list = read_pokemon(file_path)
    except FileNotFoundError:
        print("File not found. Place pokemon.json next to list_pokemon.py.")
        return
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Invalid JSON. Check pokemon.json.")
        return
    except OSError:
        print("Cannot read pokemon.json. Check the file permissions.")
        return

    if not isinstance(pokemon_list, list):
        print("Expected a list in pokemon.json.")
    elif not pokemon_list:
        print("The Pokémon list is empty.")
    else:
        show_pokemon(pokemon_list)


if __name__ == "__main__":
    main()
