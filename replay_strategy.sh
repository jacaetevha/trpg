#!/bin/bash
# Replay a game strategy and save the output to a file
#
# Usage: ./replay_strategy.sh <input_strategy_file> <output_file>
#
# Example:
#   ./replay_strategy.sh winning_strategy_inputs.txt sample_win_game_play.txt
#   ./replay_strategy.sh losing_strategy_inputs.txt sample_lose_game_play.txt

set -e  # Exit on error

# Check arguments
if [ $# -ne 2 ]; then
    echo "Error: Wrong number of arguments"
    echo ""
    echo "Usage: $0 <input_strategy_file> <output_file>"
    echo ""
    echo "Example:"
    echo "  $0 winning_strategy_inputs.txt sample_win_game_play.txt"
    echo "  $0 losing_strategy_inputs.txt sample_lose_game_play.txt"
    exit 1
fi

INPUT_FILE="$1"
OUTPUT_FILE="$2"

# Check if input file exists
if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: Input file '$INPUT_FILE' not found"
    exit 1
fi

# Check if venv python exists
if [ ! -f ".venv/bin/python" ]; then
    echo "Error: Virtual environment not found at .venv/bin/python"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Check if game.py exists
if [ ! -f "game.py" ]; then
    echo "Error: game.py not found"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Check if strip_colors.py exists
if [ ! -f "strip_colors.py" ]; then
    echo "Error: strip_colors.py not found"
    exit 1
fi

# Replay the game
echo "Replaying strategy from '$INPUT_FILE'..."
.venv/bin/python -u game.py < "$INPUT_FILE" 2>&1 | python3 strip_colors.py > "$OUTPUT_FILE"

# Check if game completed successfully
if [ $? -eq 0 ]; then
    echo "✓ Game replay completed successfully"
    echo "✓ Output saved to '$OUTPUT_FILE'"
    echo ""

    # Show line count
    LINE_COUNT=$(wc -l < "$OUTPUT_FILE")
    echo "  Lines: $LINE_COUNT"

    # Show outcome
    if grep -q "CONGRATULATIONS" "$OUTPUT_FILE"; then
        echo "  Result: VICTORY! 🎉"
    elif grep -q "GAME OVER" "$OUTPUT_FILE"; then
        echo "  Result: Defeat 💀"
    else
        echo "  Result: Game incomplete (ran out of inputs)"
    fi
else
    echo "✗ Game replay failed"
    exit 1
fi
