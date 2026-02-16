#!/usr/bin/env python3
"""Demo script to show the map display feature."""

from dungeon import Dungeon
from map_display import display_map

def main():
    """Demonstrate the map display at various locations in the dungeon."""
    dungeon = Dungeon()

    print("=" * 60)
    print("MAP DISPLAY DEMO - Exploring the Dungeon")
    print("=" * 60)

    # Show map from entrance
    print("\n\n1. Map from ENTRANCE (starting position):")
    print(display_map(dungeon.current_room))

    # Move to room 2 and show map
    dungeon.move("north")
    print("\n\n2. Map after moving NORTH (now in dark corridor):")
    print(display_map(dungeon.current_room))

    # Move to room 5 and show map
    dungeon.move("north")
    print("\n\n3. Map after moving NORTH again (now in guard room):")
    print(display_map(dungeon.current_room))

    # Move to room 7 and show map
    dungeon.move("north")
    print("\n\n4. Map from wide chamber (central hub):")
    print(display_map(dungeon.current_room))
    print("\nNotice: From the wide chamber, you can see:")
    print("  - Boss room to the NORTH")
    print("  - Healing spring to the WEST")
    print("  - Shadowy room to the EAST")
    print("  - Guard room to the SOUTH")

if __name__ == "__main__":
    main()
