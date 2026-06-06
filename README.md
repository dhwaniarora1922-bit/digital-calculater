# Premium Dark-Mode Desktop Calculator by Dhawani

A highly aesthetic, native desktop calculator built using Python and the standard `tkinter` GUI framework. The application features a sleek dark theme, responsive grid resizing, interactive hover and active button states, calculation history, and complete physical keyboard mapping with click animations.

## Preview

![Calculator Preview](assets/calculator_preview.png)

---

## Features

- **Modern UI Styling**: Sleek flat design using an anthracite-charcoal background, orange operators, and charcoal numbers inspired by premium mobile/desktop calculators.
- **Double-Line Display**:
  - The **Top Line** tracks your expression history (e.g., `12 + 5 × 3 =`).
  - The **Bottom Line** displays the current input or the calculated result.
- **Keyboard Shortcuts**: Native physical keyboard bindings. Typing numbers, operators, Enter, Backspace, Escape, and Percent key interacts directly with the calculator interface.
- **Micro-Animations**:
  - Button hover and click states with soft color transitions.
  - Buttons briefly flash when their mapped keyboard shortcut is typed.
- **Dynamic Text Scaling**: Numbers automatically scale down in font size if they get too long to prevent screen/window overflow.
- **Responsive Layout**: Adjusting the window size stretches and repositions all buttons and display panels proportionally.
- **Floating Point Correction**: Math operations are rounded to 12 decimal places to prevent standard IEEE-754 binary floating-point representation artifacts (e.g., `0.1 + 0.2` resolves correctly to `0.3` instead of `0.300000000004`).
- **No External Dependencies**: Built entirely using Python's standard library. No `pip install` required!

---

## Prerequisites

- **Python 3.6+** must be installed on your system.

---

## Getting Started

1. **Clone or download** this project directory to your local machine.
2. **Open your terminal / command prompt** and navigate to the project directory:
   ```bash
   cd "path/to/test_project"
   ```
3. **Run the application** using Python:
   ```bash
   python calculator.py
   ```

---

## Keyboard Shortcuts

| Physical Keyboard Key | Calculator GUI Button | Function Description |
| :--- | :--- | :--- |
| `0` - `9` | `0` - `9` | Type numbers |
| `.` (Period) | `.` | Decimal point |
| `+` | `+` | Addition |
| `-` | `-` | Subtraction |
| `*` | `×` | Multiplication |
| `/` | `÷` | Division |
| `%` | `%` | Percentage division (divides display by 100) |
| `Enter` / `Return` or `=` | `=` | Evaluate expression |
| `BackSpace` | `⌫` | Erase the last digit / clear error state |
| `Escape` | `C` | All Clear (resets the calculator state) |

---

## Code Structure

The project code is located in [`calculator.py`](calculator.py) and is implemented as an Object-Oriented application:

- **`CalculatorApp`**: The main class wrapping the GUI window lifecycle, widget layouts, and math engine state.
  - **`create_widgets()`**: Builds the two-line output screen and the 5x4 button grid layout using flat design configurations and visual bindings.
  - **`handle_keypress()`**: Listens to keyboard triggers and maps them directly to GUI actions.
  - **`flash_button()`**: Triggers a fast 100ms background highlight animation when a keyboard key is pressed.
  - **`equals_pressed()`**: Parses the current expression safely using a whitelisted character set, catch division-by-zero, and formats outcomes.
  - **`format_result()`**: Rounds and formats results to fit human-readable conventions (e.g. converting `.0` floats to clean integers and utilizing scientific notation for extreme numbers).
