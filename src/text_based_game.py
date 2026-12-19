"""Project Two starter for the student's text-based adventure game."""

# TODO: Add the full-name comment required by Project Two directions.


def show_instructions():
    """Display the game objective and available commands."""
    # The Lost Jungle Text Adventure Game
# Brooke Parker

def show_instructions():
    print("Welcome to The Lost Jungle!")
    print("Collect all 6 items before encountering the Guardian.")
    print("Move commands: go North, go South, go East, go West")
    print("Collect an item: get [item name]")


def show_status(current_room, inventory, rooms):
    print("You are in", current_room)
    print("Inventory:", inventory)
    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])
    print("--------------------")


def main():
    rooms = {
        "Starting Camp": {
            "East": "Riverbank"
        },
        "Riverbank": {
            "West": "Starting Camp",
            "East": "Waterfall Cave",
            "item": "Compass"
        },
        "Waterfall Cave": {
            "West": "Riverbank",
            "East": "Ancient Library",
            "item": "Machete"
        },
        "Ancient Library": {
            "West": "Waterfall Cave",
            "South": "Supply Clearing",
            "item": "Ancient Map"
        },
        "Supply Clearing": {
            "North": "Ancient Library",
            "West": "Poisonous Marsh",
            "item": "First Aid Kit"
        },
        "Poisonous Marsh": {
            "East": "Supply Clearing",
            "West": "Sunken Shrine",
            "item": "Antidote"
        },
        "Sunken Shrine": {
            "East": "Poisonous Marsh",
            "West": "Guardian's Lair",
            "item": "Golden Key"
        },
        "Guardian's Lair": {}
    }

    current_room = "Starting Camp"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)
        command = input("Enter your move: ").strip()

        if command.lower().startswith("go "):
            direction = command[3:].strip().title()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You cannot go that way!")

        elif command.lower().startswith("get "):
            item = command[4:].strip()
            if "item" in rooms[current_room] and item.lower(
            ) == rooms[current_room]["item"].lower():
                inventory.append(rooms[current_room]["item"])
                del rooms[current_room]["item"]
                print("Item collected!")
            else:
                print("You cannot get that item!")
        else:
            print("Invalid command. Please try again.")

        if current_room == "Guardian's Lair":
            if len(inventory) == 6:
                print("Congratulations! You defeated the Guardian!")
                print("You escaped The Lost Jungle!")
            else:
                print("The Guardian caught you! Game over!")
            break

if __name__ == "__main__":
        main()



def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    # TODO: Show the current room.
    # TODO: Show the current inventory.
    # TODO: Show the current-room item when one is available.
    pass


def main():
    """Run the main gameplay loop."""
    # TODO: Create the full room/item dictionary from your Project One map.

    # TODO: Set the player's starting room.

    # TODO: Create the player's inventory.

    # TODO: Call the instruction function at the appropriate time.

    # TODO: Create the gameplay loop.
    # Within the loop:
    #   - Show player status.
    #   - Prompt for the player's next command.
    #   - Handle valid movement commands.
    #   - Handle valid get-item commands.
    #   - Validate invalid commands.
    #   - Update room/inventory state when appropriate.
    #   - Detect and display the required winning outcome.
    #   - Detect and display the required losing outcome.
    #   - End the loop when the player has won or lost.
    pass


if __name__ == "__main__":
    main()
