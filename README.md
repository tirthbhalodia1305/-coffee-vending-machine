# ☕ Coffee Machine

A Python simulation of a coffee vending machine, available in two versions.

## Project Structure

```
coffee-machine/
│
├── coffeemachine.py      # Single-file version (standalone, no imports needed)
│
├── main.py               # OOP version entry point
├── menu.py               # Menu and MenuItem classes
├── coffee_maker.py       # CoffeeMaker class (manages resources)
└── money_machine.py      # MoneyMachine class (handles payments)
```

## How to Run

**Single-file version:**
```bash
python coffeemachine.py
```

**OOP version:**
```bash
python main.py
```

## Usage

- Type `espresso`, `latte`, or `cappuccino` to order a drink.
- Type `report` to see current resource and profit levels.
- Type `off` to turn off the machine.

## Drink Menu

| Drink       | Water | Milk  | Coffee | Cost  |
|-------------|-------|-------|--------|-------|
| Espresso    | 50ml  | 0ml   | 18g    | $1.50 |
| Latte       | 200ml | 150ml | 24g    | $2.50 |
| Cappuccino  | 250ml | 100ml | 24g    | $3.00 |

## Requirements

- Python 3.6+
- No external dependencies
