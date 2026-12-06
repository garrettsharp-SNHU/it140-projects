"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the player's starting room for the simplified prototype.
current_room = "Great Hall"
 
# Create the gameplay loop required by the milestone.
while current_room != "exit":
 
    # Display the current room.
    print("\nYou are in the", current_room)
 
    # Prompt for a movement command or "exit".
    command = input("Enter a direction (north, south, east, west) or 'exit': ").lower()
 
    # Branch for exit.
    if command == "exit":
        current_room = "exit"
        print("Thanks for playing!")
 
    # Branch for a valid move.
    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]
 
    # Branch for invalid input.
    else:
        print("Invalid move. Try again.")
 
# End message
print("Game Over.")

