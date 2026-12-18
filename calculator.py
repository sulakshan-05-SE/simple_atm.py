import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("320x450")
        self.root.resizable(False, False)
        self.root.configure(bg="#e0e0e0")  # Light grey window background

        # Variables
        self.current_expression = ""
        self.display_var = tk.StringVar()
        self.display_var.set("0")

        # Fonts
        self.display_font = font.Font(family="Helvetica", size=32, weight="bold")
        self.button_font = font.Font(family="Helvetica", size=16, weight="bold")

        # --- Display ---
        self.display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=self.display_font,
            bg="#ffffff",      # White background for display
            fg="#000000",      # BLACK numbers
            bd=0,
            justify="right",
            insertwidth=0,
            state="readonly"
        )
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=(20, 10), ipady=20)

        # --- Button Layout ---
        buttons = [
            ("C", 1, 0, "#000000", "#ff4d4d"),
            ("±", 1, 1, "#000000", "#ffffff"),
            ("%", 1, 2, "#000000", "#ffffff"),
            ("/", 1, 3, "#1a1a1a", "#ffffff"),
            ("7", 2, 0, "#000000", "#ffffff"),
            ("8", 2, 1, "#000000", "#ffffff"),
            ("9", 2, 2, "#000000", "#ffffff"),
            ("*", 2, 3, "#1a1a1a", "#ffffff"),
            ("4", 3, 0, "#000000", "#ffffff"),
            ("5", 3, 1, "#000000", "#ffffff"),
            ("6", 3, 2, "#000000", "#ffffff"),
            ("-", 3, 3, "#1a1a1a", "#ffffff"),
            ("1", 4, 0, "#000000", "#ffffff"),
            ("2", 4, 1, "#000000", "#ffffff"),
            ("3", 4, 2, "#000000", "#ffffff"),
            ("+", 4, 3, "#1a1a1a", "#ffffff"),
            ("0", 5, 0, "#000000", "#ffffff"),
            (".", 5, 1, "#000000", "#ffffff"),
            ("=", 5, 2, "#1a1a1a", "#ffffff"),
        ]

        # Create buttons
        for (text, row, col, bg_color, fg_color) in buttons:
            if text == "=":
                btn = tk.Button(
                    root, text=text, font=self.button_font,
                    bg=bg_color, fg=fg_color, bd=0, relief="flat",
                    command=self.calculate, activebackground="#333333",
                    activeforeground="#ffffff"
                )
                btn.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=5, pady=5, ipady=20)
            else:
                btn = tk.Button(
                    root, text=text, font=self.button_font,
                    bg=bg_color, fg=fg_color, bd=0, relief="flat",
                    command=lambda t=text: self.on_button_click(t),
                    activebackground="#333333", activeforeground="#ffffff"
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5, ipady=20)

        # Configure grid weights
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)
        for i in range(6):
            root.grid_rowconfigure(i, weight=1)

    # --- Logic ---
    def on_button_click(self, value):
        if value == "C":
            self.current_expression = ""
            self.display_var.set("0")
        elif value == "±":
            if self.current_expression.startswith("-"):
                self.current_expression = self.current_expression[1:]
            elif self.current_expression and self.current_expression != "0":
                self.current_expression = "-" + self.current_expression
            self.display_var.set(self.current_expression if self.current_expression else "0")
        elif value == "%":
            try:
                result = float(self.current_expression) / 100
                self.current_expression = str(result)
                self.display_var.set(self.current_expression)
            except:
                self.display_var.set("Error")
                self.current_expression = ""
        else:
            if self.display_var.get() == "Error":
                self.current_expression = ""
                self.display_var.set("0")
            if self.current_expression == "0" and value not in [".", "+", "-", "*", "/"]:
                self.current_expression = value
            else:
                self.current_expression += value
            self.display_var.set(self.current_expression)

    def calculate(self):
        try:
            expression = self.current_expression.replace("×", "*").replace("÷", "/")
            result = eval(expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.current_expression = str(result)
            self.display_var.set(self.current_expression)
        except ZeroDivisionError:
            self.display_var.set("Error: Div by 0")
            self.current_expression = ""
        except Exception:
            self.display_var.set("Error")
            self.current_expression = ""


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()