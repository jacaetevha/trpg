"""Map display system for visualizing the dungeon layout.

This module provides functionality to display a text-based map showing
the player's current position and nearby rooms up to 2 levels deep in
each cardinal direction.
"""


class MapDisplay:
    """Displays a text-based map of nearby rooms centered on player position.

    The map shows up to 2 rooms in each direction (north, south, east, west)
    from the player's current position, creating a 5x5 grid view of the
    accessible dungeon areas.
    """

    # Map grid dimensions (showing 2 rooms in each direction from center)
    GRID_SIZE = 5
    CENTER = 2  # Center position in the grid

    # Direction mappings for grid navigation
    DIRECTIONS = {
        'north': (0, -1),
        'south': (0, 1),
        'east': (1, 0),
        'west': (-1, 0)
    }

    # Opposite directions for backtracking
    OPPOSITE = {
        'north': 'south',
        'south': 'north',
        'east': 'west',
        'west': 'east'
    }

    def __init__(self, current_room):
        """Initialize the map display with the player's current room.

        Args:
            current_room: The room the player is currently in
        """
        self.current_room = current_room
        self.grid = [[None for _ in range(self.GRID_SIZE)] for _ in range(self.GRID_SIZE)]
        self.explored = set()

    def build_map(self):
        """Build the map by exploring rooms up to 2 levels deep from current position."""
        # Place current room at center
        self.grid[self.CENTER][self.CENTER] = self.current_room
        self.explored.add(id(self.current_room))

        # Explore from current room
        self._explore_from_room(self.current_room, self.CENTER, self.CENTER, depth=0, max_depth=2)

    def _explore_from_room(self, room, grid_x, grid_y, depth, max_depth):
        """Recursively explore rooms and place them in the grid.

        Args:
            room: The room to explore from
            grid_x: Current X position in grid
            grid_y: Current Y position in grid
            depth: Current exploration depth
            max_depth: Maximum depth to explore
        """
        if depth >= max_depth:
            return

        # Explore each exit from this room
        for direction, next_room in room.exits.items():
            dx, dy = self.DIRECTIONS[direction]
            new_x = grid_x + dx
            new_y = grid_y + dy

            # Check if position is within grid bounds
            if 0 <= new_x < self.GRID_SIZE and 0 <= new_y < self.GRID_SIZE:
                # Only place room if this grid position is empty
                if self.grid[new_y][new_x] is None:
                    self.grid[new_y][new_x] = next_room
                    # Continue exploring from this room
                    self._explore_from_room(next_room, new_x, new_y, depth + 1, max_depth)

    def render(self):
        """Render the map as a formatted string.

        Returns:
            str: Multi-line string representation of the map
        """
        CELL_WIDTH = 10  # Width of each room cell
        CONN_WIDTH = 1   # Width of connection character
        # Total width: 5 cells (10 each) + 4 connectors (1 each) = 54
        TOTAL_WIDTH = (self.GRID_SIZE * CELL_WIDTH) + ((self.GRID_SIZE - 1) * CONN_WIDTH)

        lines = []
        lines.append("\n")
        lines.append("╔═══════════════════════════════════════════════════════╗")
        lines.append("║                    DUNGEON MAP                        ║")
        lines.append("╠═══════════════════════════════════════════════════════╣")

        # Render grid with connections
        for y in range(self.GRID_SIZE):
            # Render vertical connections (north-south)
            if y > 0:
                parts = []
                for x in range(self.GRID_SIZE):
                    if self.grid[y][x] and self.grid[y-1][x]:
                        # Check if there's actually a connection
                        if 'south' in self.grid[y-1][x].exits and self.grid[y-1][x].exits['south'] == self.grid[y][x]:
                            parts.append("    │     ")
                        else:
                            parts.append(" " * CELL_WIDTH)
                    else:
                        parts.append(" " * CELL_WIDTH)

                    if x < self.GRID_SIZE - 1:
                        parts.append(" " * CONN_WIDTH)

                content = "".join(parts)
                conn_line = "║ " + content.ljust(TOTAL_WIDTH) + "║"
                lines.append(conn_line)

            # Render rooms and horizontal connections
            parts = []
            for x in range(self.GRID_SIZE):
                room = self.grid[y][x]
                if room:
                    # Check if this is the current room
                    if room == self.current_room:
                        cell = "[[ YOU ]]"
                    else:
                        cell = self._get_room_display_name(room)

                    # Center the cell content
                    parts.append(cell.center(CELL_WIDTH))

                    # Add horizontal connection
                    if x < self.GRID_SIZE - 1:
                        next_room = self.grid[y][x+1]
                        if next_room and 'east' in room.exits and room.exits['east'] == next_room:
                            parts.append("─")
                        else:
                            parts.append(" ")
                else:
                    parts.append(" " * CELL_WIDTH)
                    if x < self.GRID_SIZE - 1:
                        parts.append(" ")

            content = "".join(parts)
            room_line = "║ " + content.ljust(TOTAL_WIDTH) + "║"
            lines.append(room_line)

        lines.append("╠═══════════════════════════════════════════════════════╣")
        lines.append("║ Legend: [[ YOU ]] = You                               ║")
        lines.append("║  [ ☠ ⚔ ] = Boss          [ ⚔ ! ] = Enemy              ║")
        lines.append("║  [ · · ] = Empty Room    [ ◆ $ ] = Treasure Room      ║")
        lines.append("║  [ ✓ · ] = Cleared Room  [ ○ · ] = Looted Room        ║")
        lines.append("╚═══════════════════════════════════════════════════════╝")

        return "\n".join(lines)

    def _get_room_display_name(self, room):
        """Get a shortened display name for a room.

        Args:
            room: The room to get a name for

        Returns:
            str: Shortened room identifier (8 chars for consistent formatting)
        """
        # Check room type and return appropriate label with Unicode symbols
        if hasattr(room, 'boss'):
            return "[ ☠ ⚔ ]"  # Boss room with skull and sword
        elif hasattr(room, 'monster') and not room.cleared:
            return "[ ⚔ ! ]"  # Monster room with sword
        elif hasattr(room, 'monster') and room.cleared:
            return "[ ✓ · ]"  # Cleared room with checkmark
        elif hasattr(room, 'treasure') and not room.looted:
            return "[ ◆ $ ]"  # Treasure room with diamond
        elif hasattr(room, 'treasure') and room.looted:
            return "[ ○ · ]"  # Empty treasure room
        else:
            return "[ · · ]"  # Empty room


def display_map(current_room):
    """Display the dungeon map centered on the current room.

    Args:
        current_room: The room the player is currently in

    Returns:
        str: Formatted map display
    """
    map_display = MapDisplay(current_room)
    map_display.build_map()
    return map_display.render()
