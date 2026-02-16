"""Main game orchestrator for the dungeon crawler RPG.

This module contains the Game class which manages the game state,
player interactions, combat, and the main game loop.
"""

from colorama import Fore, Style, init
from characters import Warrior, Mage, Rogue
from dungeon import Dungeon
from combat import Combat
from map_display import display_map

# Initialize colorama
init(autoreset=True)


class Game:
    """Main game class that orchestrates all game systems.

    Manages character selection, dungeon navigation, combat encounters,
    inventory, and the main game loop.

    Attributes:
        player (Character): The player's chosen character
        dungeon (Dungeon): The dungeon instance
        running (bool): Whether the game is currently running
    """

    def __init__(self):
        """Initialize a new game instance.

        Creates a dungeon and initializes the game state with no player
        selected and the game not running.
        """
        self.player = None
        self.dungeon = Dungeon()
        self.running = False

    def select_character(self, choice):
        """Select a character class for the player.

        Args:
            choice (int): The character class choice (1=Warrior, 2=Mage, 3=Rogue)

        Returns:
            bool: True if selection was successful, False otherwise
        """
        if choice == 1:
            self.player = Warrior()
        elif choice == 2:
            self.player = Mage()
        elif choice == 3:
            self.player = Rogue()
        else:
            return False

        # Initialize player inventory
        self.player.inventory = []
        return True

    def display_room(self):
        """Display the current room's description and available exits."""
        room = self.dungeon.current_room
        print(f"\n{Fore.CYAN}=== Current Location ==={Style.RESET_ALL}")
        print(f"{room.description}")

        # Display exits
        if room.exits:
            exits_str = ", ".join(room.exits.keys())
            print(f"{Fore.GREEN}Exits: {exits_str}{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}No exits available.{Style.RESET_ALL}")

    def display_stats(self):
        """Display the player's current stats."""
        print(f"\n{Fore.MAGENTA}=== {self.player.name} Stats ==={Style.RESET_ALL}")
        print(f"HP: {Fore.RED}{self.player.current_hp}/{self.player.max_hp}{Style.RESET_ALL}")
        print(f"Attack: {Fore.YELLOW}{self.player.attack_power}{Style.RESET_ALL}")
        print(f"Defense: {Fore.BLUE}{self.player.defense}{Style.RESET_ALL}")

    def display_inventory(self):
        """Display the player's inventory."""
        print(f"\n{Fore.CYAN}=== Inventory ==={Style.RESET_ALL}")
        if not self.player.inventory:
            print(f"{Fore.YELLOW}Your inventory is empty.{Style.RESET_ALL}")
        else:
            for i, item in enumerate(self.player.inventory):
                print(f"{i + 1}. {item.name} - {item.description}")

    def handle_move(self, direction):
        """Handle player movement in the dungeon.

        Args:
            direction (str): The direction to move

        Returns:
            bool: True if move was successful, False otherwise
        """
        if self.dungeon.move(direction):
            self.on_enter_room()
            return True
        else:
            print(f"{Fore.RED}You can't go that way!{Style.RESET_ALL}")
            return False

    def on_enter_room(self):
        """Handle events when entering a room.

        Triggers room enter effects and initiates combat if necessary.
        """
        room = self.dungeon.current_room
        message = room.enter(self.player)
        print(f"\n{Fore.GREEN}{message}{Style.RESET_ALL}")

        # Check if we need to start combat
        if room.is_monster_room() and not room.cleared:
            self.start_combat(room.monster, room)

    def start_combat(self, monster, room):
        """Start a combat encounter.

        Args:
            monster (Character): The monster to fight
            room (Room): The room where combat is taking place
        """
        combat = Combat(self.player, monster)
        print(f"\n{Fore.RED}=== COMBAT INITIATED ==={Style.RESET_ALL}")

        while combat.is_active:
            # Display combat status
            print(f"\n{Fore.YELLOW}Your HP: {self.player.current_hp}/{self.player.max_hp}{Style.RESET_ALL}")
            print(f"{Fore.RED}{monster.name} HP: {monster.current_hp}/{monster.max_hp}{Style.RESET_ALL}")

            # Get player action
            print(f"\n{Fore.CYAN}Combat Options:{Style.RESET_ALL}")
            print("1. Attack")
            print("2. Use Item")
            print("3. Display Stats")

            choice = input(f"{Fore.GREEN}Choose action: {Style.RESET_ALL}").strip()

            if choice == "1":
                # Player attacks
                damage = combat.player_attack()
                print(f"\n{Fore.GREEN}You deal {damage} damage to {monster.name}!{Style.RESET_ALL}")

                if not monster.is_alive():
                    print(f"\n{Fore.GREEN}*** You defeated the {monster.name}! ***{Style.RESET_ALL}")
                    room.cleared = True
                    break

                # Monster attacks back
                damage = combat.monster_attack()
                print(f"{Fore.RED}{monster.name} deals {damage} damage to you!{Style.RESET_ALL}")

                if not self.player.is_alive():
                    print(f"\n{Fore.RED}*** You have been defeated! ***{Style.RESET_ALL}")
                    self.running = False
                    break

            elif choice == "2":
                # Use item
                self.display_inventory()
                if self.player.inventory:
                    item_choice = input(f"{Fore.GREEN}Enter item number (or 0 to cancel): {Style.RESET_ALL}").strip()
                    try:
                        item_index = int(item_choice) - 1
                        if item_index == -1:
                            print(f"{Fore.YELLOW}Cancelled.{Style.RESET_ALL}")
                            continue
                        if combat.use_item(item_index):
                            print(f"{Fore.GREEN}Item used successfully!{Style.RESET_ALL}")
                            # Monster gets a free attack
                            damage = combat.monster_attack()
                            print(f"{Fore.RED}{monster.name} deals {damage} damage to you!{Style.RESET_ALL}")

                            if not self.player.is_alive():
                                print(f"\n{Fore.RED}*** You have been defeated! ***{Style.RESET_ALL}")
                                self.running = False
                                break
                        else:
                            print(f"{Fore.RED}Invalid item selection!{Style.RESET_ALL}")
                    except (ValueError, IndexError):
                        print(f"{Fore.RED}Invalid input!{Style.RESET_ALL}")
                else:
                    print(f"{Fore.YELLOW}No items to use!{Style.RESET_ALL}")

            elif choice == "3":
                # Display stats
                self.display_stats()

            else:
                print(f"{Fore.RED}Invalid choice!{Style.RESET_ALL}")

    def check_win_condition(self):
        """Check if the player has won the game.

        The player wins if they are in the boss room and have defeated the boss.

        Returns:
            bool: True if player has won, False otherwise
        """
        room = self.dungeon.current_room
        if room.is_boss_room() and room.cleared:
            return True
        return False

    def show_welcome(self):
        """Display the welcome message and game introduction."""
        print(f"\n{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}        WELCOME TO THE DUNGEON CRAWLER!{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")
        print(f"\n{Fore.GREEN}Brave adventurer, you stand at the entrance of a dark dungeon.")
        print("Deep within lies a fearsome Dragon guarding ancient treasure.")
        print(f"Choose your class wisely and prepare for battle!{Style.RESET_ALL}\n")

    def show_commands(self):
        """Display available game commands."""
        print(f"\n{Fore.CYAN}=== Available Commands ==={Style.RESET_ALL}")
        print(f"{Fore.GREEN}move <direction>{Style.RESET_ALL} - Move in a direction (north, south, east, west)")
        print(f"{Fore.GREEN}stats{Style.RESET_ALL} - Display your current stats")
        print(f"{Fore.GREEN}inventory{Style.RESET_ALL} - View your inventory")
        print(f"{Fore.GREEN}look{Style.RESET_ALL} - Look around the current room")
        print(f"{Fore.GREEN}map{Style.RESET_ALL} - Display dungeon map showing nearby rooms")
        print(f"{Fore.GREEN}help{Style.RESET_ALL} - Show this command list")
        print(f"{Fore.GREEN}quit{Style.RESET_ALL} - Quit the game")

    def run(self):
        """Run the main game loop.

        This is the primary entry point for starting the game.
        Handles character selection, game flow, and player input.
        """
        self.show_welcome()

        # Character selection
        print(f"{Fore.CYAN}=== Choose Your Class ==={Style.RESET_ALL}")
        print(f"{Fore.RED}1. Warrior{Style.RESET_ALL} - High HP and defense, powerful strikes (HP: 120, ATK: 15+5, DEF: 10)")
        print(f"{Fore.BLUE}2. Mage{Style.RESET_ALL} - High attack, low defense, magical powers (HP: 70, ATK: 25, DEF: 3)")
        print(f"{Fore.GREEN}3. Rogue{Style.RESET_ALL} - Balanced stats, critical strikes (HP: 90, ATK: 18, DEF: 6)")

        while self.player is None:
            choice = input(f"\n{Fore.YELLOW}Enter your choice (1-3): {Style.RESET_ALL}").strip()
            try:
                choice_num = int(choice)
                if self.select_character(choice_num):
                    print(f"\n{Fore.GREEN}You have chosen the {self.player.name}!{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}Invalid choice! Please choose 1, 2, or 3.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED}Invalid input! Please enter a number.{Style.RESET_ALL}")

        # Start the game
        self.running = True
        self.show_commands()

        # Enter the starting room
        print(f"\n{Fore.GREEN}{self.dungeon.current_room.enter(self.player)}{Style.RESET_ALL}")
        self.display_room()

        # Main game loop
        while self.running and self.player.is_alive():
            command = input(f"\n{Fore.YELLOW}> {Style.RESET_ALL}").strip().lower()

            if command.startswith("move "):
                direction = command[5:].strip()
                self.handle_move(direction)

            elif command == "stats":
                self.display_stats()

            elif command == "inventory":
                self.display_inventory()

            elif command == "look":
                self.display_room()

            elif command == "map":
                map_output = display_map(self.dungeon.current_room)
                print(map_output)

            elif command == "help":
                self.show_commands()

            elif command == "quit":
                print(f"\n{Fore.YELLOW}Thanks for playing!{Style.RESET_ALL}")
                self.running = False

            else:
                print(f"{Fore.RED}Unknown command. Type 'help' for available commands.{Style.RESET_ALL}")

            # Check win condition
            if self.check_win_condition():
                print(f"\n{Fore.GREEN}{'=' * 60}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}    CONGRATULATIONS! YOU HAVE DEFEATED THE DRAGON!{Style.RESET_ALL}")
                print(f"{Fore.GREEN}{'=' * 60}{Style.RESET_ALL}")
                print(f"\n{Fore.CYAN}You are victorious, brave {self.player.name}!")
                print(f"The dungeon is cleared and peace is restored!{Style.RESET_ALL}\n")
                self.running = False

        # Game over
        if not self.player.is_alive():
            print(f"\n{Fore.RED}{'=' * 60}{Style.RESET_ALL}")
            print(f"{Fore.RED}              GAME OVER{Style.RESET_ALL}")
            print(f"{Fore.RED}{'=' * 60}{Style.RESET_ALL}\n")


def main():
    """Entry point for the game application."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
