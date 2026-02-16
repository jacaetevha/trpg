"""Item system for the RPG game.

This module provides the base Item class and various weapon types
that can be used by characters to enhance their combat abilities.
"""


class Item:
    """Base class for all items in the game.

    Attributes:
        name (str): The name of the item.
        description (str): A description of the item.
    """

    def __init__(self, name: str, description: str):
        """Initialize an item.

        Args:
            name: The name of the item.
            description: A description of the item.
        """
        self.name = name
        self.description = description

    def use(self, character):
        """Use the item on a character.

        This method should be overridden by subclasses to implement
        specific item effects.

        Args:
            character: The character to use the item on.
        """
        pass

    def is_consumable(self):
        """Check if this item is a consumable.

        Returns:
            bool: True if this is a consumable item, False otherwise.
        """
        return False


class Weapon(Item):
    """Base class for weapons.

    Attributes:
        name (str): The name of the weapon.
        description (str): A description of the weapon.
        attack_bonus (int): The attack power bonus provided by the weapon.
    """

    def __init__(self, name: str, description: str, attack_bonus: int):
        """Initialize a weapon.

        Args:
            name: The name of the weapon.
            description: A description of the weapon.
            attack_bonus: The attack power bonus this weapon provides.
        """
        super().__init__(name, description)
        self.attack_bonus = attack_bonus

    def use(self, character):
        """Equip the weapon to a character, increasing their attack power.

        If the character already has a weapon equipped, unequips it first.

        Args:
            character: The character to equip the weapon to.
        """
        character.equip_weapon(self)


class Sword(Weapon):
    """A sword weapon that provides +10 attack power.

    Swords are balanced weapons suitable for most combat situations.
    """

    def __init__(self):
        """Initialize a sword."""
        super().__init__(
            name="Sword",
            description="A sharp blade for close combat",
            attack_bonus=10
        )


class Staff(Weapon):
    """A staff weapon that provides +12 attack power.

    Staves are magical weapons that channel arcane energy.
    """

    def __init__(self):
        """Initialize a staff."""
        super().__init__(
            name="Staff",
            description="A magical staff that channels arcane energy",
            attack_bonus=12
        )


class Dagger(Weapon):
    """A dagger weapon that provides +7 attack power.

    Daggers are light, quick weapons favored by rogues.
    """

    def __init__(self):
        """Initialize a dagger."""
        super().__init__(
            name="Dagger",
            description="A light, quick blade for swift strikes",
            attack_bonus=7
        )


class Axe(Weapon):
    """An axe weapon that provides +15 attack power.

    Axes are heavy weapons that deal massive damage.
    """

    def __init__(self):
        """Initialize an axe."""
        super().__init__(
            name="Axe",
            description="A heavy weapon that deals massive damage",
            attack_bonus=15
        )


class MagicSword(Weapon):
    """A magic sword weapon that provides +25 attack power.

    Magic swords are legendary weapons imbued with arcane power,
    perfect for defeating powerful foes.
    """

    def __init__(self):
        """Initialize a magic sword."""
        super().__init__(
            name="Magic Sword",
            description="A legendary blade glowing with arcane power",
            attack_bonus=25
        )


class Consumable(Item):
    """Base class for consumable items.

    Consumables are single-use items that provide temporary or permanent
    benefits to characters.

    Attributes:
        name (str): The name of the consumable.
        description (str): A description of the consumable.
    """

    def __init__(self, name: str, description: str):
        """Initialize a consumable item.

        Args:
            name: The name of the consumable.
            description: A description of the consumable.
        """
        super().__init__(name, description)

    def is_consumable(self):
        """Check if this item is a consumable.

        Returns:
            bool: True for consumable items.
        """
        return True

    def use(self, character):
        """Use the consumable on a character.

        This method should be overridden by subclasses to implement
        specific consumable effects.

        Args:
            character: The character to use the consumable on.
        """
        pass


class HealthPotion(Consumable):
    """A health potion that restores 30 HP.

    Health potions heal the character but cannot exceed their max HP.
    """

    def __init__(self):
        """Initialize a health potion."""
        super().__init__(
            name="Health Potion",
            description="Restores 30 HP"
        )

    def use(self, character):
        """Restore 30 HP to the character, capped at max HP.

        Args:
            character: The character to heal.
        """
        character.current_hp = min(character.max_hp, character.current_hp + 30)


class StrengthPotion(Consumable):
    """A strength potion that increases attack power by 5.

    Strength potions permanently increase the character's attack power.
    """

    def __init__(self):
        """Initialize a strength potion."""
        super().__init__(
            name="Strength Potion",
            description="Increases attack power by 5"
        )

    def use(self, character):
        """Increase character's attack power by 5.

        Args:
            character: The character to strengthen.
        """
        character.attack_power += 5


class DefensePotion(Consumable):
    """A defense potion that increases defense by 5.

    Defense potions permanently increase the character's defense.
    """

    def __init__(self):
        """Initialize a defense potion."""
        super().__init__(
            name="Defense Potion",
            description="Increases defense by 5"
        )

    def use(self, character):
        """Increase character's defense by 5.

        Args:
            character: The character to fortify.
        """
        character.defense += 5


class MaxHealthPotion(Consumable):
    """A max health potion that increases max HP by 20.

    Max health potions permanently increase both max HP and current HP.
    """

    def __init__(self):
        """Initialize a max health potion."""
        super().__init__(
            name="Max Health Potion",
            description="Increases max HP by 20"
        )

    def use(self, character):
        """Increase character's max HP and current HP by 20.

        Args:
            character: The character to empower.
        """
        character.max_hp += 20
        character.current_hp += 20
