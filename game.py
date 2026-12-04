location = "cryo_bay"
has_wrench = False
nav_online = False
reactor_fixed = False
oxygen = 12
playing = True

while playing:
    if oxygen <= 0:
        print("Warning: Oxygen depleted! Life support failed. Game over.")
        break

    print(f"[Oxygen remaining: {oxygen}]")

    if location == "cryo_bay":
        print("Alarms blare in the Cryo Bay. Red emergency lights flash across the deck.")
        print("1: Head to the Central Bridge")
        print("2: Check the Escape Pod hatch")
        choice = input("> ")

        if choice == "1":
            location = "bridge"
            oxygen -= 1
        elif choice == "2":
            location = "escape_pod"
            oxygen -= 1
        else:
            print("Invalid command.")

    elif location == "escape_pod":
        if nav_online and reactor_fixed:
            print("Navigation is locked and reactor power is stable.")
            print("The Escape Pod launches safely into orbit. You win!")
            playing = False
        else:
            print("The Escape Pod launch console flashes red:")
            if not nav_online:
                print("- Navigation system is OFFLINE.")
            if not reactor_fixed:
                print("- Main reactor power is OFFLINE.")
            print("Returning to Cryo Bay...")
            location = "cryo_bay"

    elif location == "bridge":
        print("You are on the Central Bridge. Sparks shower from a broken console.")
        print("1: Access the Navigation Terminal")
        print("2: Enter the Medbay")
        print("3: Enter the Engine Room")
        print("4: Return to Cryo Bay")
        choice = input("> ")
        if choice == "1":
            if nav_online:
                print("Navigation is already online and calibrated.")
            else:
                print("Override sequence required. Complete the pattern: 2, 4, 8, 16, ?")
                ans = input("Code: ")
                if ans == "32":
                    nav_online = True
                    print("Access granted! Navigation is now ONLINE.")
                else:
                    print("Incorrect override code. Terminal locked out.")
        elif choice == "2":
            location = "medbay"
            oxygen -= 1
        elif choice == "3":
            location = "engine_room"
            oxygen -= 1
        elif choice == "4":
            location = "cryo_bay"
            oxygen -= 1
        else:
            print("Invalid command.")

    elif location == "medbay":
        print("Overturned supply cabinets clutter the Medbay.")
        if not has_wrench:
            print("1: Search the supply locker")
            print("2: Return to Central Bridge")
            choice = input("> ")

            if choice == "1":
                print("The locker has a security question: What gas do humans need to breathe?")
                ans = input("Answer: ")
                if ans == "oxygen":
                    has_wrench = True
                    print("Locker unlocked! You found a Heavy Wrench.")
                else:
                    print("Security alert: Incorrect answer.")
            elif choice == "2":
                location = "bridge"
                oxygen -= 1
            else:
                print("Invalid command.")
        else:
            print("You already grabbed the Heavy Wrench from here.")
            print("1: Return to Central Bridge")
            choice = input("> ")
            if choice == "1":
                location = "bridge"
                oxygen -= 1
            else:
                print("Invalid command.")

    elif location == "engine_room":
        print("Thick steam hisses from a ruptured coolant valve in the Engine Room.")
        print("1: Attempt to repair the reactor valve")
        print("2: Return to Central Bridge")
        choice = input("> ")

        if choice == "1":
            if reactor_fixed:
                print("The coolant valve is already sealed and power is humming.")
            elif not has_wrench:
                print("The valve bolts are seized tight—you need a heavy tool to turn them.")
            else:
                print("You grip the bolts with your Heavy Wrench.")
                print("Quick calibration: What is 15 * 4?")
                ans = input("Pressure setting: ")
                if ans == "60":
                    reactor_fixed = True
                    print("Valve sealed! Main reactor power is now ONLINE.")
                else:
                    print("Wrong torque setting—steam blasts back! Try again.")
        elif choice == "2":
            location = "bridge"
            oxygen -= 1
        else:
            print("Invalid command.")

    print()