"""CSC111 Project 1: Text Adventure Game - Game Entities

Instructions (READ THIS FIRST!)
===============================

This Python module contains the entity classes for Project 1, to be imported and used by
 the `adventure` module.
 Please consult the project handout for instructions and details.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC111 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC111 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2025 CSC111 Teaching Team
"""
from dataclasses import dataclass
from typing import Optional, Union


@dataclass
class Item:
    """An item in our text adventure game world.

    Instance Attributes:
        - name: The name of the item.
        - description: A short description of the item.
        - start_position: The location ID where the item initially appears.
        - target_position: The location ID where the item should be used or placed.
        - target_points: The number of points awarded when the item is correctly used.

    Representation Invariants:
        - self.name != ""
        - self.description != ""
        - self.start_position >= 0
        - self.target_position >= 0
        - self.target_points >= 0
    """

    name: str
    description: str
    start_position: int
    current_position: int
    target_position: int
    target_points: int
    hidden: bool


@dataclass
class Location:
    """A location in our text adventure game world.

    Instance Attributes:
        - id_num: The unique identifier for this location
        - name: Name of the location
        - brief_description: A short description of the location, shown after the first visit
        - long_description: A detailed description of the location, shown on the first visit
        - available_commands: A mapping of available commands at this location
        to the location executing that command would lead to
        - items: A list of items available in this location
        - visited: A boolean indicating whether the location has been visited before
        - target answer: The solution of the puzzle in the location
        - code: The code needed to solve the complex puzzle
        - message: The message received after entering the correct code

    Representation Invariants:
        - self.id_num >= 0
        - self.brief_description != ""
        - self.long_description != ""
        - all(isinstance(item, Item) for item in self.items)
    """

    id_num: int
    name: str
    brief_description: str
    long_description: str
    available_commands: dict[str, int]
    items: list[Item]
    visited: bool
    target_answer: str
    code: int
    message: str

    def __init__(self, location_id: int, name: str, brief_description: str,
                 long_description: str, available_commands: dict[str, int],
                 target_answer: Optional[Union[str, int]] = None, code: Optional[int] = None,
                 message: Optional[str] = None) -> None:
        """Initialize a new location."""

        self.id_num = location_id
        self.name = name
        self.brief_description = brief_description
        self.long_description = long_description
        self.available_commands = available_commands
        self.items = []
        self.visited = False
        self.target_answer = target_answer
        self.code = code
        self.message = message

    def check_answer(self, answer: str) -> bool:
        """Prints the brief description of the location"""
        return answer.lower() == self.target_answer.lower()


if __name__ == "__main__":
    # When you are ready to check your work with python_ta, uncomment the following lines.
    # (Delete the "#" and space before each line.)
    # IMPORTANT: keep this code indented inside the "if __name__ == '__main__'" block
    import python_ta
    python_ta.check_all(config={
        'max-line-length': 120,
        'disable': ['R1705', 'E9998', 'E9999']
    })
