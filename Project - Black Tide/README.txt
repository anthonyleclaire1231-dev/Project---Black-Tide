# version 1.1.0 
# - added ability to check inventory 
# - changed print intro from generic beginning to story plot.

# version 1.1.1 
# - fixed not being able to move by removing rooms variable from main gameplay loop by placing them in a new function get_fresh_map for later use in resetting. 
# - added description of rooms to be printed before current_room 

# version 1.1.2 
# - added victory and loss ending conditions 
# - added descriptions of rooms. 
# - added possible user commands to the end of the print current room and item line.
# - fixed items not being removed from rooms after picking up by removing variable items from main gameplay loop to prevent constant updating to the original list and placing them into get_fresh_map for later use in resetting items with the map.

# version 1.1.4 
# - updated descriptions of rooms to change for before and after items have been collected in current_room 
# - changed ending descriptions from generic to story plot.

# version 1.1.5 
# - added list of available directions for current room 
# - fixed and improved formatting of output by creating function box_print.

# Version 1.1.6 
# - added replay ability
# - improved readability of descriptions of current_rooms_desc function 
# - changed color of some of the text using ANSI.

# Version 1.1.7 
# - fixed typos in intro function 
# - improved player_command input prompt from "->" to "What is your command? -> with a yellow arrow to match Commands:

# Version 1.1.8
# - added holo_room_visited as validation for a print statement and placed it's if statement at top of gameplay loop.
# - created function box_print 2 to cleanly item grabbed or direction moved by playing another line of "-" above it.
# - took statements that reset game from winning or losing and put them into a function so chunky code isn't repeated twice. 

# - Version 1.9
# - fixed bugs when trying to break by adding replay_choice to global variables in reset_game()
# - fixed ending not generating bug by changing ending condition from current_room_items == mutated alien boss to if current_room == living quarters

# Version 2.0
# - Removed description of living quarters from room_descriptions because it should never print anyways and the description is baked into the ending
# - cleaned code A TON
# - moved game lose and win conditions to top of main game loop to make sure they get checked first (game was already working fully but just to be on the safe side)