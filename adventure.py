"""CSC111 Project 1: Text Adventure Game - Game Manager

Instructions (READ THIS FIRST!)
===============================

This Python module contains the code for Project 1. Please consult
the project handout for instructions and details.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC111 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC111 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2025 CSC111 Teaching Team
"""
from __future__ import annotations
import json
from typing import Optional

from game_entities import Location, Item
from proj1_event_logger import Event, EventList

# Note: You may add in other import statements here as needed

# Note: You may add helper functions, classes, etc. below as needed


class AdventureGame:
    """A text adventure game class storing all location, item and map data.

    Instance Attributes:
        - current_location: The current location the player is in
        - inventory: A list of items in the game
        - ongoing: A boolean flag indicating whether the game is still running
        - turns: The number of turns for keeping track of time
        - map: A nested list of strings showing the map of the game
        - note: Text written on player's notebook

    Representation Invariants:
        - self.current_location_id in self._locations
        - all(isinstance(item, Item) for item in self._items)
    """

    # Private Instance Attributes (do NOT remove these two attributes):
    #   - _locations: a mapping from location id to Location object.
    #                       This represents all the locations in the game.
    #   - _items: a list of Item objects, representing all items in the game.

    _locations: dict[int, Location]
    _items: list[Item]
    current_location: Location  # Suggested attribute, can be removed
    ongoing: bool  # Suggested attribute, can be removed
    inventory: list[Item]
    turns: int
    map: list[list[str]]
    note: str

    def __init__(self, game_data_file, initial_location_id: int) -> None:
        """
        Initialize a new text adventure game, based on the data in the given file, setting starting location of game
        at the given initial location ID.
        (note: you are allowed to modify the format of the file as you see fit)

        Preconditions:
        - game_data_file is the filename of a valid game data JSON file
        """

        # NOTES:
        # You may add parameters/attributes/methods to this class as you see fit.

        # Requirements:
        # 1. Make sure the Location class is used to represent each location.
        # 2. Make sure the Item class is used to represent each item.

        # Suggested helper method (you can remove and load these differently if you wish to do so):
        self._locations, self._items = self._load_game_data(game_data_file)

        # Suggested attributes (you can remove and track these differently if you wish to do so):
        self.current_location = self.get_location(initial_location_id)  # game begins at this location
        self.ongoing = True  # whether the game is ongoing
        self.turns = 0
        self.inventory = []
        self.map = [
            ["1 Robarts Library", "2 Rotman School of Management",
             "3 Graham Library", "4 Trinity College", "5 Victoria College"],
            ["6 Ramsay Wright Laboratories", "7 Sir Daniel Wilson Residence",
             "8 University College", "9 Hart House", "10 Saint Michael's College"],
            ["11 Sidney Smith Hall", "12 Knox College", "13 Front Campus",
             "14 Sigmund Samuel Library", "15 Kelly Library"],
            ["16 McLennan Laboratories", "17 Myhal Centre", "18 Convocation Hall",
             "19 Med Sci Building West", "20 Med Sci Building East"],
            ["21 Bahen Centre", "22 Wallberg Building", "23 Mechanical Engineering Building",
             "24 Health Sciences Building", "25 Pharmacy Building"]
        ]
        self.note = ""

    @staticmethod
    def _load_game_data(filename: str) -> tuple[dict[int, Location], list[Item]]:
        """Load locations and items from a JSON file with the given filename and
        return a tuple consisting of (1) a dictionary of locations mapping each game location's ID to a Location object,
        and (2) a list of all Item objects."""

        with open(filename, 'r') as f:
            data = json.load(f)  # This loads all the data from the JSON file

        locations = {}
        for loc_data in data['locations']:  # Go through each element associated with the 'locations' key in the file
            location_obj = (
                Location(loc_data['id'],
                         loc_data['name'],
                         loc_data['brief_description'],
                         loc_data['long_description'],
                         loc_data['available_commands'],
                         target_answer=loc_data.get('target_answer', None),
                         code=loc_data.get('code', None),
                         message=loc_data.get('message', None)
                         )
            )
            locations[loc_data['id']] = location_obj

        items = []
        for item_data in data['items']:
            item_obj = Item(
                item_data['name'],
                item_data['description'],
                item_data['start_position'],
                item_data['current_position'],
                item_data['target_position'],
                item_data['target_points'],
                item_data['hidden']
            )
            items.append(item_obj)
            if item_data['start_position'] in locations:
                locations[item_data['start_position']].items.append(item_obj)

        return locations, items

    def get_location(self, loc_id: Optional[int] = None) -> Location:
        """Return Location object associated with the provided location ID.
        If no ID is provided, return the Location object associated with the current location.
        """

        if loc_id is None:
            loc_id = self.current_location.id_num
        return self._locations[loc_id]

    def get_items(self) -> list[Item]:
        """Returns a list of items in the game"""
        return self._items

    def take(self, item_name: str) -> None:
        """Allow the player to take an item from the current location."""
        if item_name not in [x.name.lower() for x in location.items]:
            print("Item not found.")
        else:
            for itm in location.items:
                if itm.name.lower() == item_name and getattr(itm, 'hidden', True):
                    print("The item is hidden. You must solve the puzzle first.")
                    return
                elif itm.name.lower() == item_name:
                    self.inventory.append(itm)
                    location.items.remove(itm)
                    print("You took", itm.name)
                    print(itm.description)
                    self.turns += 1
                    return

    def drop(self, item_name: str) -> None:
        """Allow the player to drop an item to a certain location."""
        if item_name not in [x.name.lower() for x in self.inventory]:
            print("Item not in inventory")
        for itm in self.inventory:
            if itm.name.lower() == item_name:
                if itm.target_position == location.id_num:
                    self.inventory.remove(itm)
                    location.items.append(itm)
                    itm.current_position = location.id_num
                    print("You dropped", itm.name)
                    self.turns += 1
                    return
                else:
                    print("You need to drop another item")

    def get_score(self) -> int:
        """Calculates and returns the score of the player"""
        return sum(itm.target_points for itm in self.get_items() if itm.target_position == itm.current_position)


if __name__ == "__main__":

    # When you are ready to check your work with python_ta, uncomment the following lines.
    # (Delete the "#" and space before each line.)
    # IMPORTANT: keep this code indented inside the "if __name__ == '__main__'" block

    import python_ta
    python_ta.check_all(config={
        'max-line-length': 120,
        'disable': ['R1705', 'E9998', 'E9999']
    })

    print("Game score shows your project grade. "
          "\n You need to finish your project before 16:00 "
          "\n You need to get at least 50 to pass the project. "
          "\n Your goal is to collect items that will help you with your project "
          "and drop them to target locations to use them.")
    game_log = EventList()  # This is REQUIRED as one of the baseline requirements
    game = AdventureGame('game_data.json', 1)  # load data, setting initial location ID to 1
    game_log.add_event(Event(game.current_location.id_num, game.get_location(1).long_description, None))
    location = game.current_location

    # Regular menu options available at each location
    menu = ["look", "inventory", "score", "undo", "log", "quit", "check time", "open map", "open notebook"]
    choice = None

    # Note: You may modify the code below as needed; the following starter code is just a suggestion
    while game.ongoing:

        if not location.visited:
            print(location.name, ":")
            print(location.long_description)
            location.visited = True
        else:
            print(location.name, ":")
            print(location.brief_description)

        # Display possible actions at this location
        print("What to do? Choose from: look, inventory, score, undo, log, quit, check time, open map, open notebook")
        print("At this location, you can also:")
        for action in location.available_commands:
            print("-", action)

        # Validate choice
        choice = input("\nEnter action: ").lower().strip()
        while choice not in location.available_commands and choice not in menu:
            print("That was an invalid option; try again.")
            choice = input("\nEnter action: ").lower().strip()

        print("========")
        print("You decided to:", choice)

        if choice in menu:

            if choice == "log":
                game_log.display_events()

            elif choice == "inventory":
                if not game.inventory:
                    print("inventory is empty")
                else:
                    print([itm.name + " (Target Location: " + str(itm.target_position) + " " + str(
                        game.get_location(itm.target_position).name) + ")" for itm in game.inventory])

            elif choice == "score":
                print("Your current score is:", game.get_score())

            elif choice == "open notebook":
                if not game.note:
                    print("Your notebook is empty")
                else:
                    print(game.note)

            elif choice == "undo":
                last_event = game_log.last
                if last_event.next_command is None:
                    print("Can't undo")
                else:
                    last_choice = last_event.next_command
                    print("Successful undo for", last_choice)

                    if last_choice == "take":
                        location.items.append(game.inventory[-1])
                        game.inventory.pop()
                        game.turns -= 1

                    elif last_choice == "drop":
                        game.inventory.append(location.items[-1])
                        location.items.pop()
                        game.turns -= 1

                    elif last_choice in {'go south', 'go north', 'go east', 'go west'}:
                        location = game.get_location(last_event.id_num)
                        game.turns -= 2

                    elif last_choice == "answer":
                        for item in location.items:
                            item.hidden = True
                        game.turns -= 1

                    elif last_choice == "inspect note":
                        game.turns -= 1

                    elif last_choice == "enter code":
                        game.turns -= 1
                        game.note = ""

                game_log.remove_last_event()

            elif choice == "check time":
                minutes = game.turns * 5
                hours = minutes // 60
                print(9 + hours, ": ", minutes % 60)

            elif choice == "open map":
                mp = game.map
                i = 1
                for row in mp:
                    for j in range(len(row)):
                        lc = game.get_location(i)
                        if lc.visited and "visited" not in row[j]:
                            row[j] += " (visited)"
                        i += 1
                for row in mp:
                    print(row)

            elif choice == "look":
                location.visited = False

            elif choice == "quit":
                game.ongoing = False

        else:
            # Handle non-menu actions
            if choice in {'go south', 'go north', 'go east', 'go west'}:
                game.turns += 2
                location = game.get_location(location.available_commands[choice])

            elif choice == "take":
                name = input("Which item do you want to take? ").lower().strip()
                game.take(name)

            elif choice == "drop":
                name = input("Which item do you want to drop? ").lower().strip()
                game.drop(name)

            elif choice == "answer":
                game.turns += 1
                answer = input("What's the answer to the puzzle? ")
                if location.check_answer(answer):
                    for item in location.items:
                        item.hidden = False
                        print("The answer is correct. You can take the", item.name)
                else:
                    print("Your answer is wrong")

            elif choice == "enter code":
                game.turns += 1
                code = int(input("What's the code? "))
                if code == location.code and location.code == 412618927:
                    game.inventory.append(game.get_items()[-1])
                    print("This was the last code. You found the hidden project report!")
                elif code == location.code:
                    print(location.message)
                    game.note = location.message
                    print("You recorded this message to your notebook")
                else:
                    print("The code is wrong, try again!")

            elif choice == "inspect note":
                game.turns += 1
                print("I hid the project report to avoid plagiarism issues. "
                      "\n You must navigate a series of hidden vaults to find it. "
                      "\n The first code is an 8-digit number following this pattern: 1,1,2,3,5...")

            game_log.add_event(Event(location.id_num, location.long_description, None), choice)

        if game.turns > 84 or game.get_score() == 100:
            if game.get_score() < 50:
                print("You couldn't complete the assignment on time, You lost")
            else:
                print("You completed the assignment on time, You won. You got ", game.get_score(),
                      " from the assignment!")
            game.ongoing = False
