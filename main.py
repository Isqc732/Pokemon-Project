import random

shinyrate = random.randint(1,64)

class pokemon:
    def __init__(self, name:str, hp:int, attack:int,) -> None:
        self.name = name
        self.hp = hp
        self.attack = attack
        self.shiny = random.randint(1,64) == 1

    def __str__(self):
        if self.shiny:
            return f"Shiny{self.name}"
        return self.name

pokemon_db = {
    "Bulbasaur ": {"hp": 12, "attack": 3},
    "Charmander": {"hp": 12, "attack": 3},
    "Squirtle": {"hp": 12, "attack":3},
    "Pikachu": {"hp": 12, "attack":3}
}

def spawn_pokemon():
    name = random.choice(list(pokemon_db))
    stats = pokemon_db[name]

    return pokemon(name, stats["hp"], stats["attack"])

wild = spawn_pokemon()

print("A wild pokemon has appeared")
print(wild)