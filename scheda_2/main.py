from reader import Reader
from creature import Creature
from json_manager import JSON_Manager

reader = Reader()
json_manager = JSON_Manager()

path_variables = input("Enter the creature name or ID: ")
data = reader.get_data(path_variables)

if "error" in data:
    print(f"Error: {data['error']}")
else:
    json_manager.save(data)
    creature = Creature(**data)
    print(creature)

choice = input("Do you want to load a creature from a JSON file? (y/n): ")

if choice.lower() == 'y':
    name = input("Enter the creature name: ")
    loaded_data = json_manager.load(name)

    if "error" in loaded_data:
        print(f"Error: {loaded_data['error']}")
    else:
        loaded_creature = Creature(**loaded_data)
        print(loaded_creature.summary())