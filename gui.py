"""
GUI components for the calculator using Tkinter.
"""

import tkinter as tk
from tkinter import font
from calculator import Calculator


class CalculatorGUI:
    """Graphical user interface for the calculator."""
    
    def __init__(self, root):
        """
        Initialize the calculator GUI.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Initialize calculator
        self.calculator = Calculator()
        
        # Current input string
        self.current_input = ""
        self.should_clear_display = False
        
        # Create GUI components
        self._create_display()
        self._create_buttons()
        
        # Configure grid weights
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
    
    def _create_display(self):
        """Create the display screen."""
        # Display frame
        display_frame = tk.Frame(self.root, bg="#2C3E50", padx=10, pady=10)
        display_frame.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        # Display label
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        display_font = font.Font(family="Arial", size=24, weight="bold")
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            bg="#2C3E50",
            fg="#ECF0F1",
            font=display_font,
            anchor="e",
            padx=10,
            pady=20
        )
        self.display.pack(fill="both", expand=True)
    
    def _create_buttons(self):
        """Create calculator buttons."""
        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        
        # Button configuration
        button_config = {
            "font": ("Arial", 16),
            "width": 5,
            "height": 2,
            "relief": "raised",
            "bd": 3
        }
        
        # Number buttons (0-9)
        number_buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2),
            ("0", 3, 0)
        ]
        
        # Operation buttons
        operation_buttons = [
            ("C", 0, 3, "#E74C3C"),      # Clear
            ("⌫", 0, 4, "#E74C3C"),      # Backspace
            ("/", 1, 3, "#3498DB"),      # Division
            ("*", 1, 4, "#3498DB"),      # Multiplication
            ("-", 2, 3, "#3498DB"),      # Subtraction
            ("+", 2, 4, "#3498DB"),      # Addition
            ("√", 3, 1, "#9B59B6"),      # Square root
            ("^", 3, 2, "#9B59B6"),      # Power
            (".", 3, 3, "#95A5A6"),      # Decimal point
            ("=", 3, 4, "#27AE60"),      # Equals
        ]
        
        # Create number buttons
        for text, row, col in number_buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                bg="#34495E",
                fg="#ECF0F1",
                activebackground="#5D6D7E",
                activeforeground="#ECF0F1",
                command=lambda t=text: self._on_number_click(t),
                **button_config
            )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
        
        # Create operation buttons
        for text, row, col, color in operation_buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                bg=color,
                fg="#ECF0F1",
                activebackground=self._darken_color(color),
                activeforeground="#ECF0F1",
                command=lambda t=text: self._on_operation_click(t),
                **button_config
            )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
        
        # Configure grid weights for responsive buttons
        for i in range(5):
            button_frame.grid_columnconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_rowconfigure(i, weight=1)
    
    def _darken_color(self, color):
        """Darken a hex color for active state."""
        color_map = {
            "#E74C3C": "#C0392B",
            "#3498DB": "#2980B9",
            "#27AE60": "#229954",
            "#9B59B6": "#8E44AD",
            "#95A5A6": "#7F8C8D"
        }
        return color_map.get(color, color)
    
    def _on_number_click(self, number):
        """Handle number button clicks."""
        if self.should_clear_display:
            self.current_input = ""
            self.should_clear_display = False
        
        if self.current_input == "0" and number != ".":
            self.current_input = number
        else:
            self.current_input += number
        
        self._update_display()
    
    def _on_operation_click(self, operation):
        """Handle operation button clicks."""
        if operation == "C":
            self._clear()
        elif operation == "⌫":
            self._backspace()
        elif operation == "=":
            self._calculate()
        elif operation == "√":
            self._handle_square_root()
        else:
            # Regular operation (+, -, *, /, ^, .)
            if self.should_clear_display:
                self.current_input = ""
                self.should_clear_display = False
            
            # Add operation to input
            if self.current_input == "":
                self.current_input = "0"
            
            self.current_input += operation
            self._update_display()
    
    def _handle_square_root(self):
        """Handle square root operation."""
        if self.should_clear_display:
            self.current_input = ""
            self.should_clear_display = False
        
        # If there's a number, calculate sqrt of it
        if self.current_input and self.current_input.replace(".", "").replace("-", "").isdigit():
            try:
                value = float(self.current_input)
                result = self.calculator.square_root(value)
                self.current_input = str(result)
                self._update_display()
                self.should_clear_display = True
            except ValueError as e:
                self._show_error(str(e))
        else:
            # Add sqrt symbol to expression
            if self.current_input == "":
                self.current_input = "√"
            else:
                self.current_input += "√"
            self._update_display()
    
    def _clear(self):
        """Clear the display and reset calculator."""
        self.current_input = ""
        self.calculator.clear()
        self.display_var.set("0")
        self.should_clear_display = False
    
    def _backspace(self):
        """Remove the last character from input."""
        if self.should_clear_display:
            self._clear()
            return
        
        if len(self.current_input) > 0:
            self.current_input = self.current_input[:-1]
            if self.current_input == "":
                self.display_var.set("0")
            else:
                self._update_display()
    
    def _calculate(self):
        """Calculate the result of the current expression."""
        if not self.current_input or self.current_input.strip() == "":
            return
        
        try:
            result = self.calculator.calculate(self.current_input)
            self.current_input = str(result)
            self._update_display()
            self.should_clear_display = True
        except ValueError as e:
            self._show_error(str(e))
    
    def _update_display(self):
        """Update the display with current input."""
        if self.current_input == "":
            self.display_var.set("0")
        else:
            # Limit display length
            display_text = self.current_input
            if len(display_text) > 20:
                display_text = display_text[-20:]
            self.display_var.set(display_text)
    
    def _show_error(self, error_message):
        """Display error message."""
        self.display_var.set(f"Error: {error_message}")
        self.current_input = ""
        self.should_clear_display = True
