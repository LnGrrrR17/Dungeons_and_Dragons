import random

#Race and class lists

# races = ["Dragonborn", "Dwarf", "Elf", "Gnome", "Half-elf", "Half-orc", "Halfling", "Human", "Tiefling"]

# classes = ["Barbarian", "Bard", "Cleric", "Druid", "Fighter", "Monk", "Paladin", "Ranger", "Rogue", "Sorceror", "Warlock", "Wizard"]

abilities = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]

 # Data Dictionaries

classes_data = {

    "Barbarian": {"hit_dice": 12, "starting_gold": 50},

    "Bard": {"hit_dice": 8, "starting_gold": 100},

    "Cleric": {"hit_dice": 8, "starting_gold": 125},

    "Druid": {"hit_dice": 8, "starting_gold": 50},

    "Fighter": {"hit_dice": 10, "starting_gold": 125},

    "Monk": {"hit_dice": 8, "starting_gold": 25},

    "Paladin": {"hit_dice": 10, "starting_gold": 125},

    "Ranger": {"hit_dice": 10, "starting_gold": 125},

    "Rogue": {"hit_dice": 8, "starting_gold": 100},

    "Sorceror": {"hit_dice": 6, "starting_gold": 75},

    "Warlock": {"hit_dice": 8, "starting_gold": 100},

    "Wizard": {"hit_dice": 6, "starting_gold": 100}

}

races_data = {

    "Dragonborn": {"base_bonus": {"STR": 2, "CHA": 1}},

    "Dwarf": {"base_bonus": {"CON": 2}, "subraces": {"Hill Dwarf": {"WIS": 1}, "Mountain Dwarf": {"STR": 2}}},

    "Elf": {"base_bonus": {"DEX": 2}, "subraces": {"High Elf": {"INT": 1}, "Wood Elf": {"WIS": 1}, "Drow Elf": {"CHA": 1}}},

    "Gnome": {"base_bonus": {"INT": 2}, "subraces": {"Forest Gnome": {"DEX": 1}, "Rock Gnome": {"CON": 1}}},

    "Half-Elf": {"base_bonus": {"CHA": 2}},

    "Half-Orc": {"base_bonus": {"STR": 2, "CON": 1}},

    "Halfling": {"base_bonus": {"DEX": 2}, "subraces": {"Lightfoot Halfling": {"CHA": 1}, "Stout Halfling": {"CON": 1}}},

    "Human": {"base_bonus": {"STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1}},

    "Tiefling": {"base_bonus": {"CHA": 2, "INT": 1}}

}




racial_bonuses = {

    "Dragonborn": {"STR": 2, "CHA": 1},

    "Hill Dwarf": {"CON": 2, "WIS": 1},

    "Mountain Dwarf": {"CON": 2, "STR": 2},

    "High Elf": {"DEX": 2, "INT": 1},

    "Wood Elf": {"DEX": 2, "WIS": 1},

    "Drow Elf": {"DEX": 2, "CHA": 1},

    "Forest Gnome": {"DEX": 1, "INT": 2},

    "Rock Gnome": {"CON": 1, "INT": 2},

    "Half-elf": {"CHA": 2},

    "Half-orc": {"STR": 2, "CON": 1},

    "Halfling": {"DEX": 2},

    "Human": {"STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1},

    "Tiefling": {"INT": 1, "CHA": 2}

}

 

subrace_options = {

    "Dwarf": ["Hill Dwarf", "Mountain Dwarf"],

    "Elf": ["High Elf", "Wood Elf", "Drow Elf"],

    "Halfling": ["Lightfoot", "Stout"],

    "Gnome": ["Forest Gnome", "Rock Gnome"]

}

 

# hit_dice = {

#    "Barbarian": 12, "Bard": 8, "Cleric": 8, "Druid": 8, "Fighter": 10, "Monk": 8,

#    "Paladin": 10, "Ranger": 10, "Rogue": 8, "Sorcerer": 6, "Warlock": 8, "Wizard": 6

#}

 

ability_names = {

    "STR": "Strength", "DEX": "Dexterity", "CON": "Constitution",

    "INT": "Intelligence", "WIS": "Wisdom", "CHA": "Charisma"

}

 

items = {

    "studded_leather": {"base_ac": 12, "type": "armor", "cost": 45, "slot": "torso", "desc": "Filled with buckles and straps, this armor is perfect for a rogue, druid, or punk rocker."},

    "chainmail": {"base_ac": 14, "type": "armor", "cost": 400, "slot": "torso", "desc": "This armor is sturdy, made up of interlocking metal rings. You can imagine how much time it took to create and why they charge so much."},

    "plate": {"base_ac": 18, "type": "armor", "cost": 1500, "slot": "torso", "desc": "This armor is solid metal. When you lift it up, you realize that someone would have to be mighty strong to even walk while wearing this."},

    "shield": {"ac_bonus": 2, "type": "shield", "cost": 10, "slot": "hand", "desc": "A tall tower shield. If you aren't using both hands already, picking up one of these makes sense."},

    "torch": {"type": "item", "cost": 5, "slot": "backpack", "desc": "Great for dark dungeons, especially if you don't have night vision."},

    "potion_of_healing": {"type": "potion", "cost": 50, "slot": "backpack", "desc": "Good for what ails ye!"},

    "dagger": {"damage": 4, "type": "weapon", "cost": 2, "slot": "hand", "desc": "Small, sharp and pointy."},

    "longsword": {"damage": 8, "type": "weapon", "cost": 15, "slot": "hand", "desc": "The classic weapon for an adventurer. Long enough to hit the bad guys without getting hit yourself... hopefully."},

}

 

#Character Dictionary

character_sheet = {

    "character_name": "unnamed",

    "character_race": "unknown",

    "character_class": "citizen",

    "base_ability_scores": {

        "STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1

    },

    "final_ability_scores": {

        "STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1

    },

    "max_hp": 0,

    "inventory": [],

    "equipped_armor": [],

    "gold": 0

}

 

# Helper Functions

def roll_ability():

    rolls = [random.randint(1, 6) for _ in range(4)]

    rolls.remove(min(rolls))

    return sum(rolls)

 

def roll_scores():

    return [roll_ability() for _ in range(6)]

 

def score_assignment(scores):

    for ability in abilities[:-1]:

        ability_full = ability_names[ability]

        while True:

            print(f"\nYour scores are: {scores}")

            user_choice = input(f"Which score would you like to assign to {ability_full}, {character_sheet['character_race']} {character_sheet['character_class']}?")

            try:

                user_choice_int = int(user_choice)

                if user_choice_int in scores:

                    character_sheet["base_ability_scores"][ability] = user_choice_int

                    scores.remove(user_choice_int)

                    break

                else:

                    print("That is not one of your scores.")

            except ValueError:

                print("That is not a valid number.")

    final_score = scores[0]

    character_sheet["base_ability_scores"]["CHA"] = final_score

    print(f"\nLast score {final_score} automatically assigned to CHA.")

 

def display_race():

    print("\n--- Character Races ---")

    for number, race_name in enumerate(races_data, start=1):

        print(f"{number}. {race_name}")

    print("---------------------")

 

def display_class():

    print("\n--- Character Classes ---")

    for number, class_name in enumerate(classes_data, start=1):

        print(f"{number}. {class_name}")

    print("---------------------")

 

def calculate_final_scores():

    current_race = character_sheet["character_race"]

    for ability in abilities:

        base = character_sheet["base_ability_scores"][ability]

        race_data = racial_bonuses.get(current_race, {})

        bonus = race_data.get(ability, 0)

        character_sheet["final_ability_scores"][ability] = base + bonus

 

def calculate_hit_points():

    current_class = character_sheet["character_class"]

    classes_info = classes_data.get(current_class, 1)

    base_hp = classes_info.get("hit_dice", 1)

    con_score = character_sheet["final_ability_scores"]["CON"]

    con_modifier = (con_score - 10) // 2

    total_hp = max(base_hp + con_modifier, 1)

    character_sheet["max_hp"] = total_hp

 

def get_user_choice(prompt, max_limit):

    while True:

        user_input = input(prompt)

        if user_input.lower() == 'q':

            return 'q'

        try:

            choice_index = int(user_input) - 1

            if 0 <= choice_index < max_limit:

                return choice_index

            else:

                print(f"Please enter a number between 1 and {max_limit}.")

        except ValueError:

            print("That is not a valid number! Please try again.")

 

# Main Game Loop

while True:

    calculate_final_scores()

    print("\n--- Character Creation ---")

    print(f"1. Name ({character_sheet['character_name']})")

    print(f"2. Ability Scores\n {character_sheet['final_ability_scores']}")

    print(f"3. Races ({character_sheet['character_race']})")

    print(f"4. Classes ({character_sheet['character_class']})")

    print("5. Items")

    print("6. Character Sheet")

    print("7. Exit the Program")

 

    choice = input("Enter your choice (1-7): ")

 

    if choice == "7":

        print("Goodbye, brave adventurer!")

        break

    elif choice == "1":

        character_name = input("\nWhat is your character's name? ")

        character_sheet["character_name"] = character_name

    elif choice == "2":

        dice_pool = roll_scores()

        score_assignment(dice_pool)

        print("\nYour scores are assigned!")

    elif choice == "3":
    # Logic for choosing a race
    display_race()
    races_keys = list(races_data.keys())
    races_index = get_user_choice("Enter the number for your character's race or 'q' to quit.", len(races_keys))
    
    if races_index != 'q':
        selected_race = races_keys[races_index]
        character_sheet["character_race"] = selected_race
        races_info = races_data.get(selected_race)
        
        if "subraces" in races_info:
            available_subraces = races_info["subraces"]
            subraces_keys = list(available_subraces.keys())
            print(f"\n {selected_race} Subraces")
            for number, subrace_name in enumerate(subraces_keys, start=1):
                print(f"{number}. {subrace_name}")
                subrace_index = get_user_choice("Enter the number for your character's subrace.", len(subraces_keys))
                if subrace_index != 'q':
                    selected_subrace = subraces_keys[subrace_choice_int]
                    character_sheet["character_race"] = selected_subrace
        print(f"\nYou have chosen {character_sheet['character_race']}!")

    elif choice == "4":

        # Logic for choosing a class

        display_class()

        classes_keys = list(classes_data.keys())

        classes_index = get_user_choice("Enter the number for your character's class or 'q' to quit.", len(classes_keys))

        if classes_index != 'q':

            selected_class = classes_keys[classes_index]

            character_sheet["character_class"] = selected_class

            classes_info = classes_data.get(selected_class)

            starting_gold = classes_info.get("starting_gold")

            character_sheet["gold"] = starting_gold

            print(f"\nYou have chosen {selected_class}!")

    elif choice == "5":

        while True:

            item_keys = list(items.keys())

            print("\n--- Available Items ---")

            for number, item in enumerate(item_keys, start=1):

                cost = items[item].get("cost", 0)

                print(f"{number}. {item.replace('_', ' ')} ({cost} gold)")

            print("-----------------------")

            item_index = get_user_choice("Choose the item you would like to look at, or type 'q' to quit.", len(item_keys))
            if item_index == 'q':
                print("Returning you to the Character Creation menu!")
                break

            if item_index != 'q':

                selected_item = item_keys[item_index]

                item_details = items[selected_item]

                print(f"\n--- {selected_item.replace('_', ' ').capitalize()} ---")

                for key, value in item_details.items():

                    # Replace underscores with spaces in keys (like 'base_ac' -> 'Base ac')

                    print(f"  {key.replace('_', ' ')}: {value}")

                print("---------------------------------")

           

                confirm_choice = input(f"Would you like to add {selected_item.replace('_', ' ')} to your inventory? (y/n): ")

           

                if confirm_choice.lower() == 'y':

                    character_sheet["inventory"].append(selected_item)

                    print(f"\nAdded {selected_item.replace('_', ' ')} to your inventory!")

                    print(f"Current Inventory: {character_sheet['inventory']}")

                else:

                    print("\nItem was not added. Returning to main menu.")

 

    elif choice == "6":

        calculate_hit_points()

        print(f"\nYou are {character_sheet['character_name']}, a {character_sheet['character_race']} {character_sheet['character_class']}!")

        print(f"\nCharacter HP: {character_sheet['max_hp']}")

        print("\n---ABILITY SCORES---")

        for ability in abilities:

            base_score = character_sheet["base_ability_scores"][ability]

            final_score = character_sheet["final_ability_scores"][ability]

            bonus = final_score - base_score

            print(f"{ability}: {final_score} (Base: {base_score} + Bonus: {bonus})")
