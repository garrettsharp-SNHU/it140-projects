"""Project Two: Thor's Quest for Mjolnir."""

# Student Name: Garrett Sharp
# Course: IT-140
# Project Two: Text-Based Adventure Game


def show_instructions():
    """Display the game objective and available commands."""

    print("========================================")
    print("       THOR'S QUEST FOR MJOLNIR")
    print("========================================")
    print("Loki has stolen Thor's mighty hammer, Mjolnir!")
    print("Thor must travel through the Nine Realms")
    print("and collect six magical items.")
    print("Collect all six items before confronting Loki!")
    print()
    print("Movement Commands:")
    print("go North")
    print("go South")
    print("go East")
    print("go West")
    print()
    print("To collect an item, type: get Item Name")
    print("To exit the game, type: exit")
    print("========================================")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""

    print("\n----------------------------------------")
    print("Current Location:", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])

    print("----------------------------------------")


def main():
    """Run the main gameplay loop."""

    # Dictionary containing the game rooms,
    # directions, and collectible items.

    rooms = {
        "Asgard": {
            "North": "Bifrost Bridge",
            "South": "Valhalla",
            "East": "Midgard"
        },

        "Bifrost Bridge": {
            "South": "Asgard",
            "East": "Alfheim",
            "item": "Rainbow Crystal"
        },

        "Valhalla": {
            "North": "Asgard",
            "East": "Jotunheim",
            "item": "Warrior Shield"
        },

        "Midgard": {
            "West": "Asgard",
            "North": "Alfheim",
            "South": "Svartalfheim",
            "item": "Magic Rune"
        },

        "Alfheim": {
            "West": "Bifrost Bridge",
            "South": "Midgard",
            "item": "Elven Bow"
        },

        "Svartalfheim": {
            "North": "Midgard",
            "West": "Jotunheim",
            "item": "Dwarven Armor"
        },

        "Jotunheim": {
            "North": "Valhalla",
            "East": "Svartalfheim",
            "South": "Loki's Fortress",
            "item": "Frost Giant Key"
        },

        "Loki's Fortress": {
            "North": "Jotunheim",
            "villain": "Loki"
        }
    }

    # Starting room
    current_room = "Asgard"

    # Player inventory
    inventory = []

    # Items required to win
    required_items = [
        "Rainbow Crystal",
        "Warrior Shield",
        "Magic Rune",
        "Elven Bow",
        "Dwarven Armor",
        "Frost Giant Key"
    ]

    # Display game instructions
    show_instructions()

    # Main gameplay loop
    while True:

        # Display current status
        show_status(current_room, inventory, rooms)

        # Check if player encounters Loki
        if current_room == "Loki's Fortress":

            if all(item in inventory for item in required_items):
                print("\n========================================")
                print("CONGRATULATIONS, THOR!")
                print("You have collected all six magical items!")
                print("You defeated Loki and recovered Mjolnir!")
                print("Peace has returned to Asgard!")
                print("YOU WIN!")
                print("========================================")
                break

            else:
                print("\n========================================")
                print("OH NO! LOKI HAS DEFEATED THOR!")
                print("You entered Loki's Fortress without")
                print("collecting all six magical items.")
                print("Mjolnir remains in Loki's possession.")
                print("GAME OVER!")
                print("========================================")
                break

        # Get player command
        command = input("Enter your move: ").strip()

        # Exit command
        if command.lower() == "exit":
            print("Thanks for playing Thor's Quest for Mjolnir!")
            break

        # Movement commands
        elif command.lower().startswith("go "):

            direction = command[3:].strip().capitalize()

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print("\nThor travels", direction + "!")

            else:
                print("\nYou cannot travel in that direction!")
                print("Please choose another direction.")

        # Get item commands
        elif command.lower().startswith("get "):

            item_name = command[4:].strip()

            if "item" in rooms[current_room]:

                room_item = rooms[current_room]["item"]

                if item_name.lower() == room_item.lower():

                    inventory.append(room_item)

                    print("\nYou collected:", room_item)

                    # Remove collected item from room
                    del rooms[current_room]["item"]

                else:
                    print("\nThat item is not in this room!")

            else:
                print("\nThere is no item to collect here!")

        # Invalid commands
        else:
            print("\nInvalid command!")
            print("Use go North, go South, go East, go West")
            print("or get Item Name.")


if __name__ == "__main__":
    main()
