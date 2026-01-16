"""CSC111 Project 1: Text Adventure Game - Simulator

Instructions (READ THIS FIRST!)
===============================

This Python module contains code for Project 1 that allows a user to simulate an entire
playthrough of the game. Please consult the project handout for instructions and details.

You can copy/paste your code from the ex1_simulation file into this one, and modify it as needed
to work with your game.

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
from proj1_event_logger import Event, EventList
from adventure import AdventureGame
from game_entities import Location


class AdventureGameSimulation:
    """A simulation of an adventure game playthrough.
    """
    # Private Instance Attributes:
    #   - _game: The AdventureGame instance that this simulation uses.
    #   - _events: A collection of the events to process during the simulation.
    _game: AdventureGame
    _events: EventList

    def __init__(self, game_data_file: str, initial_location_id: int, commands: list[str]) -> None:
        """Initialize a new game simulation based on the given game data, that runs through the given commands.

        Preconditions:
        - len(commands) > 0
        - all commands in the given list are valid commands at each associated location in the game
        """
        self._events = EventList()
        self._game = AdventureGame(game_data_file, initial_location_id)

        # Hint: self._game.get_location() gives you back the current location
        initial_location = self._game.get_location()

        # Hint: Call self.generate_events with the appropriate arguments
        self._events.add_event(Event(initial_location.id_num, initial_location.long_description, None))
        self.generate_events(commands, initial_location)

    def generate_events(self, commands: list[str], current_location: Location) -> None:
        """Generate all events in this simulation.

        Preconditions:
        - len(commands) > 0
        - all commands in the given list are valid commands at each associated location in the game
        """

        # Hint: current_location.available_commands[command] will return the next location ID
        # which executing <command> while in <current_location_id> leads to
        for command in commands:
            if command in current_location.available_commands:
                next_location_id = current_location.available_commands[command]
                next_location = self._game.get_location(next_location_id)
                self._events.add_event(Event(next_location.id_num, next_location.long_description, command))
                current_location = next_location
            else:
                self._events.add_event(Event(current_location.id_num, current_location.long_description, command))

    def get_id_log(self) -> list[int]:
        """
        Get back a list of all location IDs in the order that they are visited within a game simulation
        that follows the given commands.

        >>> sim = AdventureGameSimulation('game_data.json', 1, ["go east"])
        >>> sim.get_id_log()
        [1, 2]

        >>> sim = AdventureGameSimulation('game_data.json', 1, ["go east", "go east", "buy coffee"])
        >>> sim.get_id_log()
        [1, 2, 3, 3]
        """

        # Note: We have completed this method for you. Do NOT modify it for ex1.

        return self._events.get_id_log()

    def run(self) -> None:
        """Run the game simulation and log location descriptions."""

        # Note: We have completed this method for you. Do NOT modify it for ex1.

        current_event = self._events.first  # Start from the first event in the list

        while current_event:
            print(current_event.description)
            if current_event is not self._events.last:
                print("You choose:", current_event.next_command)

            # Move to the next event in the linked list
            current_event = current_event.next


if __name__ == "__main__":
    # When you are ready to check your work with python_ta, uncomment the following lines.
    # (Delete the "#" and space before each line.)
    # IMPORTANT: keep this code indented inside the "if __name__ == '__main__'" block
    import python_ta
    python_ta.check_all(config={
        'max-line-length': 120,
        'disable': ['R1705', 'E9998', 'E9999']
    })

    win_walkthrough = ["take", "usb drive", "go east", "go east", "go east", "go east", "take", "laptop charger",
                       "go south", "go west", "go west", "go west", "answer", 28, "take", "lucky mug", "go west",
                       "drop", "laptop charger", "go south", "go west", "go east", "go east", "inspect note",
                       "enter code", 11235813, "go east", "answer", "keyboard", "take", "project notes", "go east",
                       "take", "lecture notes", "drop", "project notes", "go north", "go west", "open notebook",
                       "enter code", "13243546", "open map", "go north", "go east", "inventory", "drop", "lucky mug",
                       "go west", "go west", "go west", "go west", "open notebook", "enter code", "1491625",
                       "go south", "go south", "go south", "inventory", "drop", "usb drive", "open notebook",
                       "enter code", 412618927, "go east", "inventory", "drop", "lecture notes", "go east",
                       "drop", "project report", "go east", "go east", "go south", "go west", "go west", "answer",
                       "map", "take", "simulation code", "go west", "go west", "drop", "simulation code"]

    expected_log = [1, 1, 1, 2, 3, 4, 5, 5, 5, 10, 9, 8, 7, 7, 7, 7, 7, 6, 6, 6, 11, 11, 12,
                    13, 13, 13, 13, 14, 14, 14, 14, 14, 15, 15, 15, 15, 15, 10, 9, 9, 9, 9, 9,
                    4, 5, 5, 5, 5, 4, 3, 2, 1, 1, 1, 1, 6, 11, 16, 16, 16, 16, 16, 16, 16, 17, 17,
                    17, 17, 18, 18, 18, 19, 20, 25, 24, 23, 23, 23, 23, 23, 22, 21, 21, 21]

    assert expected_log == AdventureGameSimulation('game_data.json', 1, win_walkthrough).get_id_log()

    lose_demo = ["go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east",
                 "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west",
                 "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east",
                 "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west",
                 "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east",
                 "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west",
                 "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east",
                 "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west",
                 "go east", "go west", "go east", "go west", "go east", "go west", "go east", "go west", "go east",
                 "go west", "go east", "go west"]
    expected_log = [1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1,
                    2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1,
                    2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1]

    assert expected_log == AdventureGameSimulation('game_data.json', 1, lose_demo).get_id_log()

    inventory_demo = ["inventory", "take", "usb drive", "inventory", "go south",
                      "go south", "go south", "drop", "usb drive", "inventory"]
    expected_log = [1, 1, 1, 1, 1, 6, 11, 16, 16, 16, 16]
    assert expected_log == AdventureGameSimulation('game_data.json', 1, inventory_demo).get_id_log()

    scores_demo = ["score", "take", "usb drive", "score", "go south",
                   "go south", "go south", "drop", "usb drive", "score"]
    expected_log = [1, 1, 1, 1, 1, 6, 11, 16, 16, 16, 16]
    assert expected_log == AdventureGameSimulation('game_data.json', 1, scores_demo).get_id_log()

    one_answer_puzzle_demo = ["go south", "go east", "take", "lucky mug", "answer", 28, "take", "lucky mug"]
    expected_log = [1, 6, 7, 7, 7, 7, 7, 7, 7]
    assert expected_log == AdventureGameSimulation('game_data.json', 1, one_answer_puzzle_demo).get_id_log()

    code_puzzle_demo = ["go south", "go south", "go east", "go east", "inspect note", "open notebook",
                        "enter code", 11235813, "open notebook", "go north", "go east", "enter code",
                        13243546, "open notebook", "go north", "go west", "go west", "go west", "enter code",
                        1491625, "go south", "go south", "go south", "inventory", "enter code",
                        412618927, "inventory"]
    expected_log = [1, 6, 11, 12, 13, 13, 13, 13, 13, 13, 8, 9, 9, 9, 9, 4, 3, 2, 1, 1, 1, 6, 11, 16, 16, 16, 16, 16]
    assert expected_log == AdventureGameSimulation('game_data.json', 1, code_puzzle_demo).get_id_log()

    check_time_demo = ["check time", "take", "usb drive", "check time", "go south", "check time"]
    expected_log = [1, 1, 1, 1, 1, 6, 6]
    assert expected_log == AdventureGameSimulation('game_data.json', 1, check_time_demo).get_id_log()

    open_map_demo = ["open map", "go south", "open map", "go east", "open map"]
    expected_log = [1, 1, 6, 6, 7, 7]
    assert expected_log == AdventureGameSimulation('game_data.json', 1, open_map_demo).get_id_log()
