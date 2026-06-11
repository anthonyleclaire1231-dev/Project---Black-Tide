game_running = True
yellow = "\033[93m"
red = "\033[91m"
green = "\033[92m"
reset = "\033[0m"
underline = "\033[4m"
bold = "\033[1m"


def box_print(text):
    border = 150 * "-"
    print(text)
    print(border)

def box_print2(text):
    border = 150 * "-"
    print(border)
    print(text)
    print(border)

def move(direction, rooms):
    global current_room
    if direction in rooms[current_room]:
        current_room = rooms[current_room][direction]
        box_print2(f"You move {direction} to the {current_room.title()}.")
    else:
        box_print2("You can't go that way.")

def grab(item, rooms):
    if item in rooms[current_room].get("items", []):
        inventory.append(item)
        rooms[current_room]["items"].remove(item)
        
        box_print2(f"You have picked up the {item.title()}.")
        
    else:      
        box_print2("Item is not in the room. Did you mean " + ", ".join(rooms[current_room].get("items", [])))        

def get_fresh_map():
    return {
        "holo barrier room": {
            "east": "cargo bay",
            "items": []
        },

        "cargo bay": {
            "west": "holo barrier room",
            "east": "alien infirmary",
            "south": "manufacturing machines room",
            "north": "bio reactor room",
            "items": ["odd glowing cube"]
        },

        "alien infirmary": {
            "west": "cargo bay",
            "north": "genetics experimentation room",
            "items": ["alien biology diagrams"]
        },

        "manufacturing machines room": {
            "north": "cargo bay",
            "east": "vehicle bay",
            "items": ["datapad"]
        },

        "vehicle bay": {
            "west": "manufacturing machines room",
            "items": ["alien vehicle ai chip"]
        }, 

        "bio reactor room": {
            "south": "cargo bay",
            "east": "living quarters",
            "items": ["alien power module"]
        },

        "living quarters": {
            "west": "bio reactor room",
            "items": ["giant mutated rabid alien"]
        }, 
        
        "genetics experimentation room": {
            "south": "alien infirmary",
            "items": ["viral genetic samples"]
        }    
    }        

def current_room_desc():
    room_items = rooms[current_room].get("items", [])
    
    descriptions = {
        "holo barrier room": (
            "You are in a dimly lit room with a circular forcefield-like door. "
            "The walls are covered in strange symbols and there is a faint humming sound coming from the door."
        ),
        
        "cargo bay": (
            "The cargo bay is filled with crates and containers. Some of them are open, revealing skeletons of an unknown creature. You notice scratch marks on the insides of the containers.\n"
            "In the corner of the room, there is a workbench with tools and an odd green glowing cube with the same inscriptions on it as near the holo barrier."
            if "odd glowing cube" in room_items else
            "The cargo bay is filled with crates and containers. Some of them are open, revealing skeletons of an unknown creature. You notice scratch marks on the insides of the containers.\n"
            "In the corner of the room, there is a workbench with tools and an empty spot where the odd green glowing cube used to be."
        ),
        
        "alien infirmary": (
            "The infirmary is sterile and cold. There are medical equipment and alien specimens in glass containers.\n"
            "On an odly shaped operating table you notice a datapad with some alien biology diagrams on it. It contains more than one species."
            if "alien biology diagrams" in room_items else
            "The infirmary is sterile and cold. There are medical equipment and alien specimens in glass containers.\n"
            "On an odly shaped operating table you notice an empty spot where the datapad with some alien biology diagrams used to be."
        ),
        
        "manufacturing machines room": (
            "This room is filled with large machines that seem to be manufacturing some strange liquid. Automated dispensers click rhythmically and centrifuge units spin to refine the liquid.\n"
            "There is a datapad in here on a table that seems to be displaying some sort of schematics or blueprints."
            if "datapad" in room_items else
            "This room is filled with large machines that seem to be manufacturing some strange liquid. Automated dispensers click rhythmically and centrifuge units spin to refine the liquid.\n"
            "There was a datapad in here on a table that seems to be displaying some sort of schematics or blueprints, but the datapad is missing now."
        ),
        
        "vehicle bay": (
            "The vehicle bay contains an alien vehicle that looks like a cross between a submarine and a spaceship. It has sleek, aerodynamic lines and glowing blue lights.\n"
            "In the center of the vehicle there is a control panel with a weird looking chip inserted."
            if "alien vehicle ai chip" in room_items else
            "The vehicle bay contains an alien vehicle that looks like a cross between a submarine and a spaceship. It has sleek, aerodynamic lines and glowing blue lights.\n"
            "In the center of the vehicle there was a control panel with a weird looking chip inserted, but the chip is missing now."
        ),
        
        "bio reactor room": (
            "The bio reactor room is filled with large tanks of strange liquid. There are tubes and wires connecting the tanks to various machines.\n"
            "On the center machine there is a glowing blue sphere that seems to be pulsing with energy."
            if "alien power module" in room_items else
            "The bio reactor room is filled with large tanks of strange liquid. There are tubes and wires connecting the tanks to various machines.\n"
            "On the center machine there was a glowing blue sphere that seemed to be pulsing with energy, but the sphere is missing now."
        ),
        
        "genetics experimentation room": (
            "This room is filled with cages and containment units, some of them broken and empty. There are various alien creatures being experimented on.\n"
            "In one of the broken containment units there are viral genetic samples that seem to be glowing with a strange energy."
            if "viral genetic samples" in room_items else
            "This room is filled with cages and containment units, some of them broken and empty. There are various alien creatures being experimented on.\n"
            "In one of the broken containment units there were viral genetic samples that seemed to be glowing with a strange energy, but the samples are missing now."
        )
    }
    
    return descriptions.get(current_room)

def print_intro():
    box_print(
        f'{underline}{bold}{green}Welcome to Project:{reset} {underline}{bold}{red}Black Tide{reset}\n\n\n'
        f'{green}You are an experienced deep sea diver, 2 days ago you recieved a job offer from an unheard of three letter agency.\n'
        'It sounded interesting and the pay is phenominal so you said yes.\n'
        'You are now approaching a ship in the middle of the atlantic ocean after being flown across the world, you can see this through the window of the military helicopter you are in.\n'
        'You have just landed on the deck helipad and before being able to set your bags down men in suits are trying to suit you up to go under.\n'
        'They wont offer any explanation as to whats going on and just say its above your security clearance.\n'
        f'So... you suit up and head towards the port side of the ship to clip to the dive rope. Here goes nothing!\n{reset}'
    )
    box_print(
        f'{green}You descend into the darkness of the ocean and find a glowing blue light in the distance, you swim towards it and find a large underwater structure.\n'
        'you have no idea what this building is but you know you have to explore it.\n'
        'Upon getting closer you can see that the building is overgrown so much with vegetation it just looks like a massive boulder on the sea floor.\n'
        'As you come around to the blue glow you notice it\'s some weird circular forcefield-like door, holding the water out but acting as if its not there when touched.\n'
        f'You disconnect your dive line even though you know you shouldn\'t and enter the holo barrier to figure out more\n{reset}'
    )    
    box_print(
        f'{red}Your goals are:\n'
        '1. Explore the underwater structure and find out what it is.\n'
        '2. Collect all 6 items that may help you understand the structure and its purpose.\n'
        f'3. Avoid any dangers that may be lurking inside the structure.{reset}'
    )

def reset_game():
    global current_room, inventory, holo_room_visited, rooms, game_running, replay_choice
    
    if replay_choice == "yes":
        current_room = "holo barrier room"
        holo_room_visited = False
        inventory = []
        rooms = get_fresh_map()
        print_intro()
        game_running = True
    else:
        box_print2("Thanks for playing!")
        game_running = False  
   

if __name__ == "__main__":
    print_intro()
    current_room = "holo barrier room"
    holo_room_visited = False
    inventory = []
    rooms = get_fresh_map()

   
    while True:

        if current_room == "living quarters":
            box_print(
                f"{red}{bold}[ WARNING: VITAL SIGNS CRITICAL ]\n{reset}"
                "You step into the Living Quarters, and a heavy electric door whirs and slams shut behind you.\n"
                "The air here is warm and completely breathable like the rest of the facility, but it smells heavily of copper and ancient decay.\n"
                "Suddenly, a towering nightmare lunges from the rafters into the dim light.\n"
                "Before you can even react, its massive, razor-sharp claws swing through the dark, slashing deep through your chest and pinning you instantly to the steel floorboards.\n"
                "As you gasp for air, its jaw splits wide open into four horrifying segments, revealing rows of blood stained, jagged teeth.\n"
                "The creature lets out a guttural, vibrating hiss, leans down, and bites your head completely off in one violent snap, leaving your body limp in the silent facility.\n"
                f"{red}{bold}YOU DID NOT SURVIVE THE DEPTHS. GAME OVER.{reset}"
            )
            box_print("Would you like to play again? (yes/no)")
            replay_choice = input("-> ").strip().lower()
            reset_game()

        if len(inventory) == 6:
            box_print(
                "After exploring the facility, you make your way to the vehicle bay with all 6 items in your inventory.\n"
                "All the items seem to resonate with the alien vehicle in some way, and you have a strong feeling that they are meant to be used together.\n"
                f"{green}{bold}[ ACCESS GRANTED - ALL SYSTEMS OPERATIONAL ]\n{reset}"
                "The 6 alien components lock into the vehicle's control panel with a heavy, magnetic hiss. "
                "The ship's AI chip sparks to life, blinding white light flooding the cockpit as the engine purrs with an alien energy.\n"
                "The hangar doors beneath you groan open, exposing the black abyss of the Atlantic trench. "
                "With a violent jolt, the vessel launches into the dark, effortlessly slicing through the crushing deep sea pressure.\n"
                "As you shoot toward the surface, you look down at the data pads glowing in your lap. "
                "You came down here as just another diver... but you are returning with secrets that will change human history forever.\n"
                f"{green}{bold}MISSION ACCOMPLISHED. YOU WIN!{reset}"
            )
            box_print("Would you like to play again? (yes/no)")
            replay_choice = input("-> ").strip().lower()
            reset_game()  
        
        if game_running == False:
            break

        current_room_items = rooms[current_room].get('items', [])

        if current_room == "holo barrier room" and not holo_room_visited:
            box_print("You step through the holo barrier. It is dry in here and the room is depressurized. Your scans show the air is breathable so you remove your mask")
            holo_room_visited = True
            
        print(current_room_desc() + "\n\n")
        
        available_directions = [dir.title() for dir in rooms[current_room] if dir != "items"]

        item_text = f"There is a {current_room_items[0].title()} here." if current_room_items else "There are no items here."
        
        box_print(
            f"\nYou are currently in the {current_room.title()}. {item_text} "
            f"Available directions: {', '.join(available_directions)}.\n\n"
            f"{yellow}Commands:{reset} grab [item], walk or move [direction], inventory, quit.{reset}"
        )
        
        player_command = input(f"What is your command?\n{yellow}-> {reset}").lower().strip()

        parts = player_command.split(" ", 1)
        action = parts[0]

        if action == "quit":
            box_print("Thanks for playing!")
            break

        elif action == "walk" or action == "move":
            if len(parts) > 1:
                specifics = parts[1]
                move(specifics, rooms) 
            else:
                box_print("Move where? (e.g., 'move east')")

        elif action == "grab":    
            if len(parts) > 1:
                specifics = parts[1]
                grab(specifics, rooms)       
            else:
                box_print("Grab what? (e.g., 'grab odd glowing cube')")
                
        elif action == "inventory":
            if inventory:
                box_print2(f"Your inventory: {', '.join(item.title() for item in inventory)}")
            else:
                box_print2("Your inventory is empty.")        
        else:
            box_print2("Invalid command. Please use 'move <direction>', 'grab <item>', 'inventory', or 'quit'.")