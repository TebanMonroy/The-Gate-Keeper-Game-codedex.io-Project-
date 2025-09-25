# the_gatekeeper.py
# Step 3: Events system added (key/heal/trap/creature/mimic/treasure).

import os
import sys
import random

# ====== Your BANNER goes here. Keep it as a raw triple-quoted string (r""" ... """) ======
TITLE = r""" 
 _____ _   _ _____ 
|_   _| | | | ____|
  | | | |_| |  _|  
  | | |  _  | |___ 
  |_| |_| |_|_____|
                   
  ____    _  _____ _____ _  _______ _____ ____  _____ ____  
 / ___|  / \|_   _| ____| |/ / ____| ____|  _ \| ____|  _ \ 
| |  _  / _ \ | | |  _| | ' /|  _| |  _| | |_) |  _| | |_) |
| |_| |/ ___ \| | | |___| . \| |___| |___|  __/| |___|  _ < 
 \____/_/   \_\_| |_____|_|\_\_____|_____|_|   |_____|_| \_\
                                                            

 _             ____  _ _   _              ____                _   _           
| |__  _   _  | __ )(_) |_| |_ ___ _ __  / ___|_ __ ___  __ _| |_(_)_   _____ 
| '_ \| | | | |  _ \| | __| __/ _ \ '_ \| |   | '__/ _ \/ _` | __| \ \ / / _ \
| |_) | |_| | | |_) | | |_| ||  __/ | | | |___| | |  __/ (_| | |_| |\ V /  __/
|_.__/ \__, | |____/|_|\__|\__\___|_| |_|\____|_|  \___|\__,_|\__|_| \_/ \___|
       |___/                                                                  
"""
# =========================================================================================

# --- Game constants ---
MAX_HP = 30
ROUNDS = 7

# Ranges for random effects
HEAL_RANGE = (6, 10)
TRAP_RANGE = (6, 10)
CREATURE_RANGE = (5, 12)
MIMIC_DAMAGE = 8

# --- Console helpers ---
def clear():
    """Clear screen on Windows/macOS/Linux."""
    os.system("cls" if os.name == "nt" else "clear")

def pause(msg="Press Enter to continue..."):
    input(msg)

def clamp(value, lo, hi):
    """Clamp value to [lo, hi]."""
    return max(lo, min(hi, value))

def read_choice(valid_set):
    """Read input until it is a valid option (lowercased)."""
    while True:
        choice = input("> ").strip().lower()
        if choice in valid_set:
            return choice
        print(f"Invalid option. Choose: {', '.join(sorted(valid_set))}")

# --- Intro ---
def intro():
    clear()
    print(TITLE)
    print("Welcome to The Gatekeeper!\n")
    print("You must survive 7 rounds by choosing between 3 doors each turn.")
    print("Collect 3 keys for an instant escape, or endure until the end.\n")
    pause()

# --- Game state ---
def init_state():
    """Create the initial player state."""
    return {
        "hp": 30,
        "keys": 0,
        "potions": 1,
        "round": 1,
    }

def print_hud(state):
    """Show a compact HUD."""
    print(
        f"Round {state['round']}/{ROUNDS} | "
        f"HP: {state['hp']}/{MAX_HP} | "
        f"Keys: {state['keys']}/3 | "
        f"Potions: {state['potions']}"
    )

# --- Events ---
def roll_event():
    """
    Return one of: 'key', 'heal', 'trap', 'creature', 'mimic', 'treasure'
    with these probabilities (sum = 100%):
      Key      20%
      Heal     20%
      Trap     25%
      Creature 15%
      Mimic    10%
      Treasure 10%  (gives +1 potion)
    """
    r = random.random()  # [0.0, 1.0)
    if r < 0.20:
        return "key"
    elif r < 0.40:
        return "heal"
    elif r < 0.65:
        return "trap"
    elif r < 0.80:
        return "creature"
    elif r < 0.90:
        return "mimic"
    else:
        return "treasure"

def apply_event(state, event_type):
    """Apply the chosen event to the state and print feedback."""
    if event_type == "key":
        state["keys"] += 1
        print("🗝️  You found a key! "
              f"({state['keys']}/3)")
    elif event_type == "heal":
        amount = random.randint(*HEAL_RANGE)
        before = state["hp"]
        state["hp"] = clamp(state["hp"] + amount, 0, MAX_HP)
        gained = state["hp"] - before
        print(f"💚 A healing fountain restores you: +{gained} HP "
              f"({state['hp']}/{MAX_HP})")
    elif event_type == "trap":
        dmg = random.randint(*TRAP_RANGE)
        state["hp"] -= dmg
        print(f"⚠️  A trap springs! You take {dmg} damage "
              f"({max(state['hp'],0)}/{MAX_HP})")
    elif event_type == "creature":
        dmg = random.randint(*CREATURE_RANGE)
        state["hp"] -= dmg
        print(f"👹 A lurking creature attacks! You take {dmg} damage "
              f"({max(state['hp'],0)}/{MAX_HP})")
    elif event_type == "mimic":
        dmg = MIMIC_DAMAGE
        state["hp"] -= dmg
        print(f"🪤 A mimic chest bites you! You take {dmg} damage "
              f"({max(state['hp'],0)}/{MAX_HP})")
    elif event_type == "treasure":
        state["potions"] += 1
        print(f"💰 You discover an old satchel: +1 potion "
              f"(Potions: {state['potions']})")
    else:
        print("...Silence. Nothing happens.")

# --- Main loop ---
def main_loop(state):
    """Game loop: pick a door or use a potion, then resolve an event."""
    while state["round"] <= ROUNDS and state["hp"] > 0 and state["keys"] < 3:
        clear()
        print(TITLE)
        print_hud(state)
        print("\nChoose a door (1, 2, or 3) or use a potion (p):")
        print("  1) Door 1")
        print("  2) Door 2")
        print("  3) Door 3")
        if state["potions"] > 0:
            print("  p) Use a healing potion (+10 HP, does not end the round)")

        valid = {"1", "2", "3"}
        if state["potions"] > 0:
            valid.add("p")

        choice = read_choice(valid)

        # Using a potion does not consume the round
        if choice == "p":
            before = state["hp"]
            state["hp"] = clamp(state["hp"] + 10, 0, MAX_HP)
            state["potions"] -= 1
            gained = state["hp"] - before
            print(f"\n🧪 You drink a potion: +{gained} HP (now {state['hp']}/{MAX_HP}).")
            pause()
            continue

        # Door choice -> roll and apply an event
        door = int(choice)
        print(f"\n🚪 You open Door {door}...")
        event_type = roll_event()
        apply_event(state, event_type)

        # Check end conditions after event
        if state["hp"] <= 0 or state["keys"] >= 3:
            pause()
            break

        pause()
        # Advance round
        state["round"] += 1

# --- Game over + replay ---
def game_over(state):
    clear()
    print(TITLE)
    if state["hp"] <= 0:
        print("\nYou fall to the ground. The Gatekeeper claims another soul. (Defeat)")
    elif state["keys"] >= 3:
        print("\nThree keys glimmer. The final lock clicks open! (Victory by keys)")
    else:
        print("\nYou endured until the end. The Gatekeeper lets you pass. (Victory by survival)")
    print()
    again = input("Play again? (y/n): ").strip().lower()
    return again.startswith("y")

def main():
    intro()
    while True:
        # Optional: make runs reproducible for testing (uncomment to fix randomness)
        # random.seed(42)
        state = init_state()
        main_loop(state)
        if not game_over(state):
            break
    print("\nThanks for playing! — by BittenCreative")
    sys.exit(0)

if __name__ == "__main__":
    main()
