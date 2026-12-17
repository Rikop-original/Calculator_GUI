import tkinter as tk
import math # Import the math module for square root calculations

class CalculatorApp:
    def __init__(self, master):
        self.master = master
        master.title("Python Calculator")
        self.current_expression = ""
        self.input_text = tk.StringVar()

        # --- Display Screen ---
        self.display = tk.Entry(master, textvariable=self.input_text, font=('Arial', 25), bd=10, justify=tk.RIGHT)
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        # --- Define Buttons ---
        button_layout = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('(', 3, 0), (')', 3, 1), # Bracket buttons
            # --- ADDED SQUARE ROOT BUTTON ---
            ('√', 3, 2), # Square Root Button (using the symbol)
            ('-', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('C', 5, 3) # Adjusted layout for better fit
        ]

        # --- Create Buttons ---
        for (text, row, col) in button_layout:
            if text == '=':
                button = tk.Button(master, text=text, padx=20, pady=20, font=('Arial', 25), command=self.calculate)
            elif text == 'C':
                button = tk.Button(master, text=text, padx=20, pady=20, font=('Arial', 25), command=self.clear)
            elif text in ('(', ')'):
                # Bracket buttons
                button = tk.Button(master, text=text, padx=20, pady=20, font=('Arial', 14), 
                                    command=lambda t=text: self.append_to_expression(t))
            elif text in ('/', '*', '-', '+'):
                 # Standard operators
                button = tk.Button(master, text=text, padx=20, pady=20, font=('Arial', 14), 
                                    command=lambda t=text: self.append_to_expression(t))
            elif text == '√':
                # Square Root Button - Calls calculate_sqrt
                button = tk.Button(master, text="√", padx=20, pady=20, font=('Arial', 20), command=self.calculate_sqrt)
            else:
                # Numbers and decimal point
                button = tk.Button(master, text=text, padx=20, pady=20, font=('Arial', 14), 
                                    command=lambda t=text: self.append_to_expression(t))

            button.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)


        # Configure grid weights so buttons resize nicely
        for i in range(6):
            master.grid_rowconfigure(i, weight=1)
        for i in range(4):
            master.grid_columnconfigure(i, weight=1)

    def append_to_expression(self, value):
        """Adds the clicked number or operator to the current expression."""
        self.current_expression += str(value)
        self.input_text.set(self.current_expression)


    def calculate_root(self):
        """
        Placeholder for a general root function (e.g., Nth root). 
        For this calculator, we'll reuse the square root logic for simplicity.
        """
        try:
            # Calculate the square root of the current expression value
            result = math.sqrt(float(self.current_expression))
            self.input_text.set(str(result))
            self.current_expression = str(result)

        except ValueError:
            self.input_text.set("Error: Invalid input for root")
            self.current_expression = ""
        except Exception as e:
            self.input_text.set(f"Root Error: {e}")
            self.current_expression = ""


    def calculate_sqrt(self):
        """Calculates the square root of the current expression."""
        try:
            # Ensure we only try to evaluate if there's something to calculate
            if not self.current_expression:
                 self.input_text.set("Error: 🥱 Nothing to calculate")
                 return

            result = math.sqrt(float(self.current_expression))
            self.input_text.set(str(result))
            self.current_expression = str(result)
        except ValueError:
            self.input_text.set("Error: Invalid input for square root")
            self.current_expression = ""
        except Exception as e:
            self.input_text.set(f"Square Root Error: {e}")
            self.current_expression = ""


    def clear(self):
        """Clears the entire expression."""
        self.current_expression = ""
        self.input_text.set("")

    def calculate(self):
        """Evaluates the final expression."""
        try:
            # Use eval() for standard arithmetic operations
            result = str(eval(self.current_expression))
            self.input_text.set(result)
            self.current_expression = result # Set the result as the new starting point
        except ZeroDivisionError:
            self.input_text.set("Error: Div by 0")
            self.current_expression = ""
        except Exception:
            self.input_text.set("Error")
            self.current_expression = ""


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
