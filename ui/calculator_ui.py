"""
calculator_ui.py
----------------
A Tkinter-based graphical user interface for the Calculator
"""

import tkinter as tk
from tkinter import ttk, messagebox

from calculator import Calculator

BASIC_OPERATIONS = ["+", "-", "×", "÷", "^"]
ADVANCED_OPERATIONS = ["√", "e^", "ln", "sin", "cos", "tan"]

class CalculatorUI:
    
    def __init__(self, root: tk.Tk, owner: str = "Main"):
        self.root = root
        self.calculator = Calculator(owner=owner)

        self.root.title(f"OOP Calculator – {owner}")
        self.root.geometry("520x560")
        self.root.resizable(False, False)

        self._build_widgets()
        self._on_op_change()


    def _build_widgets(self) -> None:
        pad = {"padx": 8, "pady": 6}
        title = ttk.Label(
            self.root,
            text=f"Calculator ({self.calculator.owner})",
            font=("Segoe UI", 16, "bold"),
        )
        title.pack(pady=(12, 4))

        operation_frame = ttk.LabelFrame(self.root, text="Operation")
        operation_frame.pack(fill="x", **pad)

        self.operation_type = tk.StringVar(value="+")
        all_operations = BASIC_OPERATIONS + ADVANCED_OPERATIONS
        self.operation_combo = ttk.Combobox(
            operation_frame, textvariable=self.operation_type,
            values=all_operations, state="readonly", width=10,
        )
        self.operation_combo.pack(side="left", padx=8, pady=8)
        self.operation_combo.bind("<<ComboboxSelected>>", lambda _e: self._on_op_change())

        self.operation_description = ttk.Label(operation_frame, text="")
        self.operation_description.pack(side="left", padx=8)

        input_frame = ttk.LabelFrame(self.root, text="Inputs")
        input_frame.pack(fill="x", **pad)

        ttk.Label(input_frame, text="Operand 1:").grid(row=0, column=0, padx=8, pady=8, sticky="w")
        self.entry1 = ttk.Entry(input_frame, width=20)
        self.entry1.grid(row=0, column=1, padx=8, pady=8)

        self.label2 = ttk.Label(input_frame, text="Operand 2:")
        self.label2.grid(row=1, column=0, padx=8, pady=8, sticky="w")
        self.entry2 = ttk.Entry(input_frame, width=20)
        self.entry2.grid(row=1, column=1, padx=8, pady=8)

        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", **pad)

        ttk.Button(btn_frame, text="Calculate", command=self._on_calculate).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Clear", command=self._on_clear).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Clear History", command=self._on_clear_history).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="New Calculator", command=self._spawn_new).pack(side="right", padx=4)

        res_frame = ttk.LabelFrame(self.root, text="Result")
        res_frame.pack(fill="x", **pad)

        self.result_var = tk.StringVar(value="—")
        ttk.Label(
            res_frame, textvariable=self.result_var,
            font=("Consolas", 14, "bold"), foreground="#1a73e8",
        ).pack(padx=8, pady=8, anchor="w")

        history = ttk.LabelFrame(self.root, text="History")
        history.pack(fill="both", expand=True, **pad)

        self.history_box = tk.Listbox(history, height=8, font=("Consolas", 10))
        self.history_box.pack(fill="both", expand=True, padx=8, pady=8)

        self.sum_var = tk.StringVar(value="Sum of results: 0.0")
        ttk.Label(self.root, textvariable=self.sum_var, font=("Segoe UI", 9, "italic")).pack(pady=(0, 8))


    def _on_op_change(self) -> None:
        symbol = self.operation_type.get()
        op = self.calculator.operations.get(symbol)
        if op:
            self.operation_description.config(text=f"→ {op.name}")

        if symbol in BASIC_OPERATIONS:
            self.label2.grid()
            self.entry2.grid()
        else:
            self.label2.grid_remove()
            self.entry2.grid_remove()

    def _on_calculate(self) -> None:
        symbol = self.operation_type.get()
        raw_inputs = [self.entry1.get().strip()]
        if symbol in BASIC_OPERATIONS:
            raw_inputs.append(self.entry2.get().strip())

        if any(not value for value in raw_inputs):
            messagebox.showwarning("Missing input", "Please fill in all required operand fields.")
            return

        try:
            result = self.calculator.calculate(symbol, raw_inputs)
        except (ValueError, ZeroDivisionError, KeyError) as exc:
            messagebox.showerror("Error", str(exc))
            return

        self.result_var.set(f"{result:g}")
        self._refresh_history()


    def _on_clear(self) -> None:
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.result_var.set("—")


    def _on_clear_history(self) -> None:
        self.calculator.clear_history()
        self._refresh_history()


    def _spawn_new(self) -> None:
        new_window = tk.Toplevel(self.root)
        CalculatorUI(new_window, owner=f"Extra")


    def _refresh_history(self) -> None:
        self.history_box.delete(0, tk.END)
        for expression, value in self.calculator.successful_history():
            self.history_box.insert(tk.END, f"{expression} = {value:g}")
        self.sum_var.set(f"Sum of results: {self.calculator.chain_results():g}")
