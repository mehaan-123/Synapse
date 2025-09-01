from itertools import combinations
pokedex = {
    "Pikachu": ("Electric",),
    "Charizard": ("Fire", "Flying"),
    "Lapras": ("Water", "Ice"),
    "Machamp": ("Fighting",),
    "Mewtwo": ("Psychic", "Fighting"),
    "Hoopa": ("Psychic", "Ghost", "Dark"),
    "Lugia": ("Psychic", "Flying", "Water"),
    "Squirtle": ("Water",),
    "Gengar": ("Ghost", "Poison"),
    "Onix": ("Rock", "Ground")
}

def strongest_team(pokedex, k):
    max = 0
    best = []
    for squad in combinations(pokedex.keys(), k):
        combined_types = set()
        for pokemon in squad:
            combined_types.update(pokedex[pokemon])
        if len(combined_types) > max:
            max = len(combined_types)
            best = [(squad, combined_types)]
        elif len(combined_types) == max:
            best.append((squad, combined_types))

    return best, max

k = int(input("Enter value of k:"))
teams, max_types = strongest_team(pokedex, k)

print(f"Maximum number of types covered: {max_types}\n")
print("Strongest squads are:")
for squad, types in teams:
    print(f"Squad: {squad} -> Types: {types}")