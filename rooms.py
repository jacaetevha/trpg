"""
Room system for the RPG game.

This module defines the Room base class and various room types including
EmptyRoom, MonsterRoom, TreasureRoom, and BossRoom.
"""

__DIRECTIONS__ = { "north" : "south", "south" : "north", "east" : "west", "west" : "east" }

class Room:
    """
    Base class for all rooms in the game.

    Attributes:
        description (str): A description of the room.
        exits (dict): Dictionary mapping direction strings to Room objects.
    """

    def __init__(self, description):
        """
        Initialize a new room.

        Args:
            description (str): A description of the room.
        """
        self.description = description
        self.exits = {}

    def add_exit(self, direction, room):
        """
        Add an exit to another room.

        Args:
            direction (str): The direction of the exit (e.g., "north", "south").
            room (Room): The room that this exit leads to.
        """
        if direction not in __DIRECTIONS__:
            raise ValueError(f"Invalid direction: {direction}. Valid directions are: {list(__DIRECTIONS__.keys())}")
        if direction in self.exits:
            return
        self.exits[direction] = room
        opposite_direction = __DIRECTIONS__[direction]
        room.add_exit(opposite_direction, self)

    def enter(self, player):
        """
        Called when a player enters the room.

        Args:
            player (Character): The player character entering the room.

        Returns:
            str: A description of what happens when entering the room.

        Raises:
            NotImplementedError: This method must be implemented by subclasses.
        """
        raise NotImplementedError("Subclasses must implement enter()")

    def is_monster_room(self):
        """Check if this is a monster room.

        Returns:
            bool: True if this is a MonsterRoom, False otherwise.
        """
        return False

    def is_boss_room(self):
        """Check if this is a boss room.

        Returns:
            bool: True if this is a BossRoom, False otherwise.
        """
        return False


class EmptyRoom(Room):
    """
    A room with nothing of interest.
    """

    def enter(self, player):
        """
        Called when a player enters an empty room.

        Args:
            player (Character): The player character entering the room.

        Returns:
            str: A message indicating the room is safe and empty.
        """
        return f"You enter {self.description}. The room is empty and safe."


class MonsterRoom(Room):
    """
    A room containing a monster that must be defeated.

    Attributes:
        monster (Character): The monster in this room.
        cleared (bool): Whether the monster has been defeated.
    """

    def __init__(self, description, monster):
        """
        Initialize a new monster room.

        Args:
            description (str): A description of the room.
            monster (Character): The monster in this room.
        """
        super().__init__(description)
        self.monster = monster
        self.cleared = False

    def enter(self, player):
        """
        Called when a player enters a monster room.

        Args:
            player (Character): The player character entering the room.

        Returns:
            str: A message about the encounter.
        """
        if self.cleared:
            return f"You enter {self.description}. The room is safe, the {self.monster.name} has been defeated."
        else:
            return f"You enter {self.description}. A {self.monster.name} attacks!"

    def is_monster_room(self):
        """Check if this is a monster room.

        Returns:
            bool: True for MonsterRoom.
        """
        return True


class TreasureRoom(Room):
    """
    A room containing treasure (an item).

    Attributes:
        treasure (Item): The item in this room.
        looted (bool): Whether the treasure has been taken.
    """

    def __init__(self, description, treasure):
        """
        Initialize a new treasure room.

        Args:
            description (str): A description of the room.
            treasure (Item): The item in this room.
        """
        super().__init__(description)
        self.treasure = treasure
        self.looted = False

    def enter(self, player):
        """
        Called when a player enters a treasure room.

        Args:
            player (Character): The player character entering the room.

        Returns:
            str: A message about the treasure.
        """
        if self.looted:
            return f"You enter {self.description}. The treasure has already been taken."
        else:
            player.inventory.append(self.treasure)
            self.looted = True
            return f"You enter {self.description}. You found a {self.treasure.name}!"


class BossRoom(MonsterRoom):
    """
    A room containing a boss monster.

    BossRoom is a special type of MonsterRoom with a more powerful enemy.

    Attributes:
        monster (Character): The boss monster (inherited from MonsterRoom).
        boss (Character): Alias for monster attribute for backwards compatibility.
        cleared (bool): Whether the boss has been defeated.
    """

    def __init__(self, description, boss):
        """
        Initialize a new boss room.

        Args:
            description (str): A description of the room.
            boss (Character): The boss monster in this room.
        """
        super().__init__(description, boss)
        # Keep boss as an alias for backwards compatibility
        self.boss = self.monster

    def enter(self, player):
        """
        Called when a player enters a boss room.

        Args:
            player (Character): The player character entering the room.

        Returns:
            str: A message about the boss encounter.
        """
        if self.cleared:
            return f"You enter {self.description}. The {self.boss.name} has been defeated."
        else:
            return f"You enter {self.description}. The {self.boss.name} awaits!"

    def is_boss_room(self):
        """Check if this is a boss room.

        Returns:
            bool: True for BossRoom.
        """
        return True
