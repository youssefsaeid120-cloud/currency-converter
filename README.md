# currency-converter
A simple project to change currency
# Custom Currency Converter with ASCII Art

A highly interactive and visually unique **Currency Converter CLI Application** built with **Python 3**. This project features a custom bank-note ASCII art interface branded as the *"YOUSSEF RESERVE NOTE"*, utilizing robust programmatic logic to compute exchange rates across multiple international currencies seamlessly.

## 🚀 Features

- **Custom Branded UI**: Welcomes users with an intricate, custom-designed ASCII art $100 bill.
- **Dynamic Conversion Logic**: Calculates conversion metrics fluidly between any two supported currencies using a base dictionary structure.
- **Input Sanitization**: Auto-formats user entries into uppercase and strips whitespace (`.upper().strip()`) to guarantee matching integrity.
- **Fail-Safe Validation**: Features immediate input checks for currency availability and handles numeric parsing errors gracefully via `try-except` blocks (preventing program crashes if a user types text instead of numbers).
- **Transaction Confirmation**: Simulates a live banking experience by asking the user to confirm the transaction deal before completing it.

## 🛠️ Tech Stack & Key Concepts

- **Language**: Python 3.x
- **Key Concepts Showcase**:
  - **Data Structures**: Python Dictionaries (`dict`) acting as a localized database lookup system.
  - **Modular Programming**: Divided into discrete functions (`clear()`, `convert_currency()`, `calculate_total()`) to maintain clean, readable code.
  - **Exception Handling**: Implements `try-except ValueError` blocks to manage non-numeric inputs.
  - **Time Pacing**: Uses the `time` module to simulate online banking network latency and calculations.

## 📂 Logic Flow

1. Displays the available asset matrix and custom branding interface.
2. Prompts user for the base currency (`currency_from`) and checks dictionary keys instantly.
3. Requests the financial transaction amount, confirming user intent before asking for the target currency (`currency_to`).
4. Executes real-time mathematical division formulas mapping out reciprocal exchange coefficients.
5. Displays final outputs rounded to two decimal places, asking the user to either log another transaction or exit the banking terminal.

## 💻 How to Run the Project

1. Verify Python 3 is installed.
2. Clone this repository:
   ```bash
   git clone https://github.com
   ```
3. Execute the script from your terminal:
   ```bash
   python currency_converter.py
   ```

## 📝 Future Roadmap

- [ ] Fetch live, dynamic currency exchange rates utilizing an external REST API (e.g., ExchangeRate-API).
- [ ] Implement user profiles to track conversion history across sessions.
