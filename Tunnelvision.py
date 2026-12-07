# Edward J. Billings II
# IT 140 - Tunnel Vision Text-Based Adventure Game

def show_instructions():
    print("Tunnel Vision Text Adventure Game")
    print("Collect 6 upgrades to win the game, or be stopped by the Tunnel Enforcer.")
    print("Move commands: go South, go North, go East, go West")
    print("Add to Inventory: get 'item name'\n")


def show_status(current_room, inventory, rooms):
    print(f"You are in the {current_room}")
    print(f"Inventory : {inventory}")
    if "Item" in rooms[current_room]:
        print(f"You see a {rooms[current_room]['Item']}")
    print("---------------------------")


def main():
    rooms = {
        "Tunnel Entry Gate": {
            "East": "Wall-Slam Canyon"
        },
        "Wall-Slam Canyon": {
            "West": "Tunnel Entry Gate",
            "North": "Laser Grid Chicane",
            "East": "Hover-Bike Pit Stop",
            "Item": "Turbo Booster"
        },
        "Laser Grid Chicane": {
            "South": "Wall-Slam Canyon",
            "East": "Ramp Jump Chasm",
            "Item": "Shock Absorbers"
        },
        "Ramp Jump Chasm": {
            "West": "Laser Grid Chicane",
            "South": "Hover-Bike Pit Stop",
            "Item": "Titanium Chassis"
        },
        "Hover-Bike Pit Stop": {
            "West": "Wall-Slam Canyon",
            "North": "Ramp Jump Chasm",
            "South": "Spike Barrier Gauntlet",
            "Item": "Plasma Blaster"
        },
        "Spike Barrier Gauntlet": {
            "North": "Hover-Bike Pit Stop",
            "East": "Warp Portal Sector",
            "Item": "Aero Stabilizer"
        },
        "Warp Portal Sector": {
            "West": "Spike Barrier Gauntlet",
            "North": "Tunnel Exit Gate",
            "Item": "Hyper Fuel Cell"
        },
        "Tunnel Exit Gate": {
            "South": "Warp Portal Sector",
            "Villain": "Tunnel Enforcer"
        }
    }

    current_room = "Tunnel Entry Gate"
    inventory = []
    total_items = 6

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        if current_room == "Tunnel Exit Gate":
            print("You see the Tunnel Enforcer")
            if len(inventory) == total_items:
                print("FULL THROTTLE! All 6 upgrades engaged—you blast past the Tunnel Enforcer! YOU WIN!")
            else:
                print("CRASH... GAME OVER!")
            print("Thanks for playing the game. Hope you enjoyed it.")
            break

        command = input("Enter your move:\n").strip()

        if command.lower() == "exit":
            print("Thanks for playing the game. Hope you enjoyed it.")
            break

        parts = command.split(maxsplit=1)
        if len(parts) < 2:
            print("Invalid Input!\n")
            continue

        action = parts[0].lower()
        target = parts[1].strip()

        if action == "go":
            direction = target.capitalize()
            if direction in rooms[current_room] and direction not in ("Item", "Villain"):
                current_room = rooms[current_room][direction]
                print()
            else:
                print("You can't go that way!\n")

        elif action == "get":
            room_item = rooms[current_room].get("Item")
            if room_item and target.lower() == room_item.lower():
                inventory.append(room_item)
                del rooms[current_room]["Item"]
                print(f"{room_item} retrieved!\n")
            else:
                print(f"Can't get {target}!\n")

        else:
            print("Invalid Input!\n")


if __name__ == "__main__":
    main()