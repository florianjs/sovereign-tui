# ⚙️ Game Mechanics: Sovereign_TUI

> **Core Philosophy:** "The Crown is Heavy."
> The game is a balancing act. Growth generates instability. Wealth generates envy. The player must manage resources while fighting against the inevitable entropy of the system.

---

## 1. The Time System (The "Tick")

The game runs on a **Tick-based system**.

- **1 Tick** = 1 In-game Day.
- **Speed:** The player can Pause, Play (1 tick/sec), or Fast Forward (5 ticks/sec).
- **The Cycle:** Every 30 Ticks constitutes a "Month" (Tax collection, major events).

---

## 2. Resource Economy

Resources are divided into **Stockpiles** (physical goods) and **Abstracts** (social metrics).

### Stockpiles (Inventory)

| Resource           | Source         | Consumption            | Purpose                    |
| :----------------- | :------------- | :--------------------- | :------------------------- |
| **Gold** `💰`      | Taxes, Trade   | Army, Building, Bribes | The fuel of the kingdom.   |
| **Food** `🌾`      | Farms, Hunting | Population (Daily)     | Prevents starvation/death. |
| **Materials** `🪵` | Lumber/Mines   | Construction           | Building infrastructure.   |

### Abstracts (The Meters)

| Metric              | Range    | Description                | Impact                                                                       |
| :------------------ | :------- | :------------------------- | :--------------------------------------------------------------------------- |
| **Population** `👥` | 0 - ∞    | The number of citizens.    | Tax base, but consumes Food.                                                 |
| **Legitimacy** `👑` | 0 - 100% | The people's trust in you. | If < 20%, Game Over (Coup).                                                  |
| **Entropy** `👾`    | 0 - 100% | System corruption/Glitch.  | Increases with rapid expansion. Causes visual glitches and random disasters. |

---

## 3. Simulation Rules ( The Math)

### A. Population Dynamics

Population does not grow linearly. It follows a logistic growth model based on **Housing Capacity**.

- **Growth:** `New Pop = (Current Pop * Growth Rate) * Happiness_Multiplier`
- **Starvation:** If `Food < Population`:
  - `Deaths = (Population - Food) * 0.5`
  - `Legitimacy` drops significantly.

### B. The Economy of Scale (Inflation)

The more Gold you hoard, the less it is worth locally.

- **Inflation Mechanic:** If `Gold > (Population * 100)`, prices for buildings increase by 15%.
- _Strategy:_ The player is encouraged to SPEND, not hoard.

### C. The "Entropy" Mechanic (The Glitch) ⚠️

This is the unique twist. As the kingdom gets larger/complex, the "simulation" starts to break.

- **Trigger:** Entropy increases when:
  - Population > 1000
  - Rapid construction (3+ buildings in 1 tick)
  - Using "Dark Edicts" (Cheat codes/Cruel laws)
- **Consequences:**
  - **Visual:** The TUI text starts to scramble (managed by UI layer).
  - **Gameplay:** Resources randomly vanish. Buildings "un-build" themselves.
- **Reduction:** Entropy can only be reduced by sacrificing Population or halting all progress for a duration.

---

## 4. Buildings & Infrastructure

Buildings are permanent upgrades that modify the passive generation rates.

| Building     | Cost              | Effect                       | Upkeep       |
| :----------- | :---------------- | :--------------------------- | :----------- |
| **Farm**     | 50 Gold, 10 Mat   | +5 Food/tick                 | 1 Gold/tick  |
| **Garrison** | 200 Gold, 50 Mat  | -10% Rebellion Risk          | 5 Gold/tick  |
| **Archive**  | 500 Gold, 100 Mat | -0.5 Entropy/tick            | 10 Gold/tick |
| **Market**   | 100 Gold          | Converts excess Food -> Gold | -            |

---

## 5. Event System (RNG)

At the start of every Tick, an event roll occurs (d100).

- **Common (40%):** Nothing happens.
- **Positive (20%):** Bumper harvest (+Food), Traveling Merchant.
- **Negative (30%):** Rat infestation (-Food), Storm (-Materials).
- **Critical (10%):** Only occurs if Entropy > 50%.
  - _The Glitch Storm:_ UI becomes unreadable for 10 seconds.
  - _Null Pointer Exception:_ A province simply ceases to exist.

---

## 6. Win / Loss Conditions

### Victory 🏆

- **The Architect:** Build the "Megastructure" (Cost: 1M Gold, 0 Entropy).
- **The Tyrant:** Survive 1000 Ticks with > 90% Legitimacy.

### Defeat 💀

- **Regicide:** Legitimacy reaches 0% (Assassinated).
- **Collapse:** Population reaches 0 (Starvation).
- **System Crash:** Entropy reaches 100% (The simulation ends).
