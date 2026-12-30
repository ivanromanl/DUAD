"""Display each Pokémon's attack, defense, and speed from a JSON file."""

import json
from pathlib import Path


def read_pokemon(file_path):
    """Read the Pokémon list from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def show_stats(pokemon_list):
    """Print the main stats for each Pokémon."""
    for pokemon in pokemon_list:
        if not isinstance(pokemon, dict):
            print("Skipping an invalid entry.")
            continue

        print(f"Name: {pokemon.get('name', 'Unknown')}")
        stats = pokemon.get("stats")
        if isinstance(stats, dict):
            print(f"Attack: {stats.get('attack', 'N/A')}")
            print(f"Defense: {stats.get('defense', 'N/A')}")
            print(f"Speed: {stats.get('speed', 'N/A')}")
        else:
            print("Stats unavailable.")
        print()


def main():
    """Load the saved Pokémon and display their stats."""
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
    elif not pokemon_list:
        print("The Pokémon list is empty.")
    else:
        show_stats(pokemon_list)


if __name__ == "__main__":
    main()
