"""
Main.py
-------
Entry point for the OOP Calculator project.

Run with:
    python Main.py

This file is the starting point of our calculator application. We instantiate our calculator here.
"""

import tkinter as tk

from ui import CalculatorUI

def main() -> None:
    root = tk.Tk()
    CalculatorUI(root, owner="Main")
    root.mainloop()


if __name__ == "__main__":
    main()
