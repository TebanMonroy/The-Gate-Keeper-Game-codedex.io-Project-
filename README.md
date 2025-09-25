# 🗝️ The Gatekeeper

A simple **text-based adventure game** built in Python as part of the Codedex Checkpoint Project by a.k.a BittenCreative.

---

## 🎮 Gameplay

You are trapped in the dungeon of **The Gatekeeper**.  
Your only way out is to survive **7 rounds** by opening mysterious doors.  

Each round, you can:

- 🚪 Choose **Door 1, 2, or 3** → a random event happens.
- 🧪 Use a healing potion (+10 HP, does not consume a round).

### Possible Events
- 🗝️ **Key** → Collect 3 keys for instant victory.
- 💚 **Healing Fountain** → Restore 6–10 HP.
- ⚠️ **Trap** → Lose 6–10 HP.
- 👹 **Creature** → Lose 5–12 HP.
- 🪤 **Mimic Chest** → Lose 8 HP.
- 💰 **Treasure** → Gain +1 potion.

### Victory Conditions
- **Keys Victory** → Collect 3 keys before 7 rounds.
- **Survival Victory** → End all 7 rounds alive.
- **Defeat** → HP drops to 0 or below.

---

## 🚀 How to Run

1. Clone or download this repository.  
2. Open a terminal in the project folder.  
3. Run the game with:

```bash
python3 the_gatekeeper.py
