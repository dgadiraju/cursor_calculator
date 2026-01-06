"""
Main entry point for the Calculator application.
"""

import tkinter as tk
from gui import CalculatorGUI


def main():
    """Initialize and run the calculator GUI application."""
    root = tk.Tk()
    app = CalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
