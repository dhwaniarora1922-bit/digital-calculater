import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Premium Calculator by dhawani")
        
        # Set window size and minimum size for usability
        self.root.geometry("340x520")
        self.root.minsize(300, 460)
        
        # Configure overall style
        self.root.configure(bg="#17171C")
        
        # Calculator state variables
        self.expression = ""
        self.current_number = "0"
        self.should_reset = False
        
        # Keyboard event binding
        self.root.bind("<Key>", self.handle_keypress)
        
        self.create_widgets()
        self.update_display()

    def create_widgets(self):
        # Configure grid expansion weights for root
        self.root.rowconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=5)
        self.root.columnconfigure(0, weight=1)
        
        # 1. Top Display Frame (History and Current Value)
        self.display_frame = tk.Frame(self.root, bg="#17171C")
        self.display_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=(20, 10))
        self.display_frame.columnconfigure(0, weight=1)
        self.display_frame.rowconfigure(0, weight=1)
        self.display_frame.rowconfigure(1, weight=2)
        
        # History Expression Label
        self.history_label = tk.Label(
            self.display_frame,
            text="",
            anchor="e",
            bg="#17171C",
            fg="#8E8E93",
            font=("Segoe UI", 12),
            padx=10
        )
        self.history_label.grid(row=0, column=0, sticky="nsew")
        
        # Current Value Label
        self.main_label = tk.Label(
            self.display_frame,
            text="0",
            anchor="e",
            bg="#17171C",
            fg="#FFFFFF",
            font=("Segoe UI", 36, "bold"),
            padx=10
        )
        self.main_label.grid(row=1, column=0, sticky="nsew")
        
        # 2. Bottom Buttons Frame
        self.buttons_frame = tk.Frame(self.root, bg="#17171C")
        self.buttons_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 15))
        
        # Grid Configuration for Buttons (5 rows, 4 columns)
        for r in range(5):
            self.buttons_frame.rowconfigure(r, weight=1)
        for c in range(4):
            self.buttons_frame.columnconfigure(c, weight=1)
            
        # Button Layout Grid
        # (text, row, col, type)
        # types: 'fn' (special functions), 'num' (numbers), 'op' (operators)
        buttons_layout = [
            ("C", 0, 0, "fn"), ("±", 0, 1, "fn"), ("%", 0, 2, "fn"), ("÷", 0, 3, "op"),
            ("7", 1, 0, "num"), ("8", 1, 1, "num"), ("9", 1, 2, "num"), ("×", 1, 3, "op"),
            ("4", 2, 0, "num"), ("5", 2, 1, "num"), ("6", 2, 2, "num"), ("-", 2, 3, "op"),
            ("1", 3, 0, "num"), ("2", 3, 1, "num"), ("3", 3, 2, "num"), ("+", 3, 3, "op"),
            ("⌫", 4, 0, "fn"), ("0", 4, 1, "num"), (".", 4, 2, "num"), ("=", 4, 3, "op")
        ]
        
        # Premium Colors definition
        # Operator Buttons (orange)
        op_colors = {"bg": "#FF9500", "fg": "#FFFFFF", "hover": "#FFB03B", "active": "#E08400"}
        # Numbers and Decimal (dark grey)
        num_colors = {"bg": "#2C2C2E", "fg": "#FFFFFF", "hover": "#3A3A3C", "active": "#1C1C1E"}
        # Special functions (medium grey)
        fn_colors = {"bg": "#505054", "fg": "#FFFFFF", "hover": "#636366", "active": "#3A3A3C"}
        
        # Dictionary to store created button widgets for mapping to keyboard commands
        self.btn_widgets = {}
        
        for text, row, col, btn_type in buttons_layout:
            # Select appropriate colors based on button type
            if btn_type == "op":
                colors = op_colors
            elif btn_type == "fn":
                colors = fn_colors
            else:
                colors = num_colors
                
            # Create the custom flat button
            btn = tk.Button(
                self.buttons_frame,
                text=text,
                bg=colors["bg"],
                fg=colors["fg"],
                activebackground=colors["active"],
                activeforeground=colors["fg"],
                font=("Segoe UI", 16, "bold" if btn_type == "op" else "normal"),
                bd=0,
                highlightthickness=0,
                relief="flat",
                command=lambda t=text: self.button_click(t)
            )
            
            # Setup hover micro-animations
            btn.bind("<Enter>", lambda e, b=btn, h=colors["hover"]: b.config(bg=h))
            btn.bind("<Leave>", lambda e, b=btn, n=colors["bg"]: b.config(bg=n))
            
            # Add small padding around buttons to show the dark background layout lines
            btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)
            
            # Store in lookup dict
            self.btn_widgets[text] = btn

    def button_click(self, char):
        if char in "0123456789":
            self.digit_pressed(char)
        elif char == ".":
            self.decimal_pressed()
        elif char in ("+", "-", "×", "÷"):
            self.operator_pressed(char)
        elif char == "=":
            self.equals_pressed()
        elif char == "C":
            self.clear_pressed()
        elif char == "⌫":
            self.backspace_pressed()
        elif char == "±":
            self.sign_pressed()
        elif char == "%":
            self.percent_pressed()
            
    def digit_pressed(self, char):
        if self.should_reset:
            self.current_number = char
            self.should_reset = False
        else:
            if self.current_number == "0":
                self.current_number = char
            elif self.current_number == "-0":
                self.current_number = "-" + char
            elif len(self.current_number) < 20: # Restrict maximum input length to prevent UI overflow
                self.current_number += char
        self.update_display()

    def decimal_pressed(self):
        if self.should_reset:
            self.current_number = "0."
            self.should_reset = False
        else:
            if "." not in self.current_number:
                self.current_number += "."
        self.update_display()

    def operator_pressed(self, op):
        if self.should_reset:
            self.expression = f"{self.current_number} {op}"
            self.should_reset = False
            self.current_number = "0"
        else:
            if self.current_number != "0" and self.current_number != "-0":
                # If expression is empty, initialize it
                if not self.expression:
                    self.expression = f"{self.current_number} {op}"
                else:
                    self.expression += f" {self.current_number} {op}"
                self.current_number = "0"
            elif self.expression:
                # If expression already has a trailing operator, replace it
                # Expression format is usually: "num1 op1 num2 op2"
                tokens = self.expression.strip().split()
                if tokens and tokens[-1] in ("+", "-", "×", "÷"):
                    tokens[-1] = op
                    self.expression = " ".join(tokens)
            else:
                self.expression = f"0 {op}"
        self.update_display()

    def equals_pressed(self):
        # We only evaluate if there is something in self.expression
        if not self.expression:
            return
            
        full_expr = f"{self.expression} {self.current_number}"
        
        # Prepare expression for evaluation
        eval_expr = full_expr.replace("×", "*").replace("÷", "/")
        
        # Character whitelist evaluation safeguard
        allowed_chars = set("0123456789.+-*/() ")
        if not all(c in allowed_chars for c in eval_expr):
            self.current_number = "Error"
            self.expression = ""
            self.should_reset = True
            self.update_display()
            return
            
        try:
            # Safe execution with restricted globals/locals
            result = eval(eval_expr, {"__builtins__": None}, {})
            self.current_number = self.format_result(result)
            self.expression = f"{full_expr} ="
            self.should_reset = True
        except ZeroDivisionError:
            self.current_number = "Error: Div by 0"
            self.expression = f"{full_expr} ="
            self.should_reset = True
        except Exception:
            self.current_number = "Error"
            self.expression = f"{full_expr} ="
            self.should_reset = True
            
        self.update_display()

    def clear_pressed(self):
        self.expression = ""
        self.current_number = "0"
        self.should_reset = False
        self.update_display()

    def backspace_pressed(self):
        if self.should_reset:
            self.expression = "" # clear history but keep result
        else:
            if self.current_number in ("Error", "Error: Div by 0"):
                self.current_number = "0"
            elif len(self.current_number) > 1:
                self.current_number = self.current_number[:-1]
                if self.current_number == "-":
                    self.current_number = "0"
            else:
                self.current_number = "0"
        self.update_display()

    def sign_pressed(self):
        if self.current_number not in ("Error", "Error: Div by 0"):
            if self.current_number.startswith("-"):
                self.current_number = self.current_number[1:]
            else:
                if self.current_number == "0":
                    self.current_number = "-0"
                else:
                    self.current_number = "-" + self.current_number
            self.update_display()

    def percent_pressed(self):
        try:
            if self.current_number not in ("Error", "Error: Div by 0"):
                val = float(self.current_number)
                self.current_number = self.format_result(val / 100)
                self.update_display()
        except ValueError:
            pass

    def format_result(self, val):
        try:
            if isinstance(val, (int, float)):
                # Handle floats and round to prevent floating point inaccuracies
                val = round(val, 12)
                if val == int(val):
                    return str(int(val))
                # For extremely large/small values, show scientific notation
                if abs(val) >= 1e12 or (0 < abs(val) < 1e-6):
                    return f"{val:.6g}"
                return str(val)
            return str(val)
        except Exception:
            return str(val)

    def update_display(self):
        text = self.current_number
        
        # Display dynamic font scaling based on text length to prevent overflow
        length = len(text)
        if length > 18:
            font_size = 14
        elif length > 13:
            font_size = 20
        elif length > 9:
            font_size = 28
        else:
            font_size = 36
            
        self.main_label.config(text=text, font=("Segoe UI", font_size, "bold"))
        self.history_label.config(text=self.expression)

    def handle_keypress(self, event):
        char = event.char
        keysym = event.keysym
        
        # Match keyboard key to calculator logic
        if char in "0123456789":
            self.digit_pressed(char)
            self.flash_button(char)
        elif char == ".":
            self.decimal_pressed()
            self.flash_button(".")
        elif char in "+-*/":
            op_map = {"+": "+", "-": "-", "*": "×", "/": "÷"}
            mapped_op = op_map[char]
            self.operator_pressed(mapped_op)
            self.flash_button(mapped_op)
        elif keysym in ("Return", "KP_Enter") or char == "=":
            self.equals_pressed()
            self.flash_button("=")
        elif keysym == "BackSpace":
            self.backspace_pressed()
            self.flash_button("⌫")
        elif keysym == "Escape":
            self.clear_pressed()
            self.flash_button("C")
        elif char == "%":
            self.percent_pressed()
            self.flash_button("%")

    def flash_button(self, btn_text):
        # Quick micro-flash animation when keyboard key is pressed
        if btn_text in self.btn_widgets:
            btn = self.btn_widgets[btn_text]
            original_bg = btn.cget("bg")
            active_bg = btn.cget("activebackground")
            
            # Temporary color change
            btn.config(bg=active_bg)
            # Revert back after 100ms
            self.root.after(100, lambda: btn.config(bg=original_bg))

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
