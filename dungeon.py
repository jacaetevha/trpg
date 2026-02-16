"""Dungeon system for the RPG game.

This module provides the Dungeon class which creates a connected network
of rooms including empty rooms, monster encounters, treasure rooms, and
a final boss room.
"""

from rooms import EmptyRoom, MonsterRoom, TreasureRoom, BossRoom
from characters import Goblin, Orc, Dragon
from items import Sword, Staff, Dagger, HealthPotion, StrengthPotion, MagicSword


class Dungeon:
    """A dungeon containing interconnected rooms for the player to explore.

    The dungeon consists of 10 rooms with various types including empty rooms,
    monster rooms, treasure rooms, and a boss room. Rooms are connected via
    directional exits to create a branching path structure.

    Attributes:
        entrance (Room): The starting room of the dungeon.
        current_room (Room): The room the player is currently in.
    """

    def __init__(self):
        """Initialize a new dungeon with 12 connected rooms.

        Creates a dungeon layout with:
        - 1 entrance room (empty)
        - 3 monster rooms with various enemies
        - 5 treasure rooms with different items (including Magic Sword)
        - 2 additional empty rooms
        - 1 boss room with a Dragon

        All rooms are connected via directional exits (north, south, east, west)
        to create an explorable dungeon structure.
        """
        # Create 12 rooms with different types
        room1 = EmptyRoom("the dungeon entrance")
        room2 = MonsterRoom("a dark corridor", Goblin())
        room3 = TreasureRoom("a glittering chamber", Sword())
        room4 = EmptyRoom("a dusty hallway")
        room5 = MonsterRoom("a guard room", Orc())
        room6 = TreasureRoom("a hidden alcove", HealthPotion())
        room7 = EmptyRoom("a wide chamber")
        room8 = MonsterRoom("a shadowy room", Goblin())
        room9 = TreasureRoom("a vault", Staff())
        room10 = BossRoom("the dragon's lair", Dragon())
        room11 = TreasureRoom("an ancient armory", MagicSword())
        room12 = TreasureRoom("a healing spring", HealthPotion())

        # Connect rooms to create branching paths
        # Main path: room1 -> room2 -> room5 -> room7 -> room10
        room1.add_exit("north", room2)
        room2.add_exit("north", room5)
        room5.add_exit("north", room7)
        room7.add_exit("north", room10)

        # Branch 1: room2 -> room3 -> room4
        room2.add_exit("east", room3)
        room3.add_exit("north", room4)

        # Branch 2: room5 -> room6
        room5.add_exit("west", room6)

        # Branch 3: room7 -> room8 -> room9
        room7.add_exit("east", room8)
        room8.add_exit("north", room9)

        # Branch 4: room4 -> room11 (Magic Sword off the beaten path)
        room4.add_exit("east", room11)

        # Branch 5: room7 -> room12 (Healing spring accessible from main path)
        room7.add_exit("west", room12)

        # Set entrance and starting position
        self.entrance = room1
        self.current_room = room1

    def move(self, direction):
        """Move the player in the specified direction.

        Attempts to move the player from the current room to an adjacent room
        in the given direction. If the direction is valid (an exit exists),
        the player moves to the new room. Otherwise, the move fails.

        Args:
            direction (str): The direction to move (e.g., "north", "south", "east", "west").

        Returns:
            bool: True if the move was successful, False if the direction is invalid.
        """
        if direction in self.current_room.exits:
            self.current_room = self.current_room.exits[direction]
            return True
        return False
