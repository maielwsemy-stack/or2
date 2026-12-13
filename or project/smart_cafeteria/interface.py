import tkinter as tk
from tkinter import ttk, messagebox

from data import profits, resources, limits, products, resource_names
from simplex import simplex_method


# ================= COLORS =================

BG = "#F5F0DC"
PANEL = "#D8D0A8"
CARD = "#FFFDF2"

OLIVE = "#687044"
DARK_OLIVE = "#414B2B"
YELLOW = "#E5B83F"
GOLD = "#C99A27"

DARK = "#292D1F"
MUTED = "#77765B"
WHITE = "#FFFFFF"


class CafeteriaApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Smart Cafeteria - Optimization System")
        self.root.geometry("1100x750")
        self.root.minsize(800, 600)
        self.root.configure(bg=BG)

        self.history = []
        self.solution = []
        self.maximum_profit = 0

        self.profit_entries = []
        self.limit_entries = []

        self.setup_style()
        self.create_interface()

    # ================= STYLE =================

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=WHITE,
            foreground=DARK,
            rowheight=30,
            fieldbackground=WHITE,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=OLIVE,
            foreground=WHITE,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", DARK)]
        )

        style.configure(
            "TCombobox",
            padding=6,
            font=("Arial", 10)
        )

    # ================= MAIN WINDOW =================

    def create_interface(self):

        self.canvas = tk.Canvas(
            self.root,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            self.root,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.main_frame = tk.Frame(
            self.canvas,
            bg=BG
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        self.main_frame.bind(
            "<Configure>",
            self.update_scroll
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_content
        )

        self.root.bind_all(
            "<MouseWheel>",
            self.mouse_scroll
        )

        self.build_content()

    def update_scroll(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_content(self, event):

        self.canvas.itemconfig(
            self.canvas_window,
            width=event.width
        )

    def mouse_scroll(self, event):

        if event.delta:
            self.canvas.yview_scroll(
                int(-event.delta / 120),
                "units"
            )

    # ================= CONTENT =================

    def build_content(self):

        # Header

        header = tk.Frame(
            self.main_frame,
            bg=DARK_OLIVE,
            height=155
        )

        header.pack(fill="x", padx=25, pady=(25, 15))
        header.pack_propagate(False)

        tk.Label(
            header,
            text="SMART CAFETERIA",
            font=("Arial", 25, "bold"),
            bg=DARK_OLIVE,
            fg=YELLOW
        ).pack(pady=(25, 5))

        tk.Label(
            header,
            text="Optimization System Using Simplex Method",
            font=("Arial", 12),
            bg=DARK_OLIVE,
            fg=WHITE
        ).pack()

        tk.Label(
            self.main_frame,
            text="Welcome to Your Cafeteria Planner",
            font=("Arial", 18, "bold"),
            bg=BG,
            fg=DARK_OLIVE
        ).pack(pady=12)

        tk.Label(
            self.main_frame,
            text="Enter your product profits and available resources.",
            font=("Arial", 11),
            bg=BG,
            fg=MUTED
        ).pack(pady=(0, 15))

        self.create_products_section()
        self.create_resources_section()
        self.create_calculate_button()
        self.create_result_section()
        self.create_table_button()

        tk.Label(
            self.main_frame,
            text="SMART CAFETERIA  |  SIMPLEX OPTIMIZATION",
            font=("Arial", 9, "bold"),
            bg=BG,
            fg=MUTED
        ).pack(pady=25)

    # ================= CARD =================

    def create_card(self, title):

        card = tk.Frame(
            self.main_frame,
            bg=CARD,
            highlightbackground=PANEL,
            highlightthickness=2
        )

        card.pack(
            fill="x",
            padx=35,
            pady=12
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 15, "bold"),
            bg=CARD,
            fg=OLIVE
        ).pack(anchor="w", padx=20, pady=(15, 10))

        return card

    # ================= PRODUCTS =================

    def create_products_section(self):

        card = self.create_card("PRODUCTS & PROFITS")

        for i, product in enumerate(products):

            row = tk.Frame(card, bg=CARD)
            row.pack(fill="x", padx=20, pady=7)

            tk.Label(
                row,
                text=product,
                font=("Arial", 11, "bold"),
                bg=CARD,
                fg=DARK,
                width=23,
                anchor="w"
            ).pack(side="left")

            tk.Label(
                row,
                text="Profit (EGP):",
                font=("Arial", 10),
                bg=CARD,
                fg=MUTED
            ).pack(side="left", padx=8)

            entry = tk.Entry(
                row,
                font=("Arial", 11),
                width=12,
                justify="center",
                bg=BG,
                fg=DARK,
                relief="flat",
                highlightthickness=1,
                highlightbackground=PANEL
            )

            entry.insert(0, str(profits[i]))
            entry.pack(side="left", ipady=5)

            self.profit_entries.append(entry)

    # ================= RESOURCES =================

    def create_resources_section(self):

        card = self.create_card("AVAILABLE RESOURCES")

        for i, resource in enumerate(resource_names):

            row = tk.Frame(card, bg=CARD)
            row.pack(fill="x", padx=20, pady=7)

            tk.Label(
                row,
                text=resource,
                font=("Arial", 11, "bold"),
                bg=CARD,
                fg=DARK,
                width=23,
                anchor="w"
            ).pack(side="left")

            tk.Label(
                row,
                text="Available:",
                font=("Arial", 10),
                bg=CARD,
                fg=MUTED
            ).pack(side="left", padx=8)

            entry = tk.Entry(
                row,
                font=("Arial", 11),
                width=12,
                justify="center",
                bg=BG,
                fg=DARK,
                relief="flat",
                highlightthickness=1,
                highlightbackground=PANEL
            )

            entry.insert(0, str(limits[i]))
            entry.pack(side="left", ipady=5)

            self.limit_entries.append(entry)

    # ================= CALCULATE BUTTON =================

    def create_calculate_button(self):

        button = tk.Button(
            self.main_frame,
            text="CALCULATE OPTIMAL SOLUTION",
            command=self.calculate,
            font=("Arial", 13, "bold"),
            bg=YELLOW,
            fg=DARK_OLIVE,
            activebackground=GOLD,
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=13
        )

        button.pack(pady=20)

    # ================= RESULTS =================

    def create_result_section(self):

        self.result_card = tk.Frame(
            self.main_frame,
            bg=DARK_OLIVE,
            highlightbackground=YELLOW,
            highlightthickness=2
        )

        self.result_card.pack(
            fill="x",
            padx=35,
            pady=12
        )

        tk.Label(
            self.result_card,
            text="OPTIMIZATION RESULTS",
            font=("Arial", 16, "bold"),
            bg=DARK_OLIVE,
            fg=YELLOW
        ).pack(pady=(15, 10))

        self.result_label = tk.Label(
            self.result_card,
            text="Your optimal production plan will appear here.",
            font=("Arial", 12),
            bg=DARK_OLIVE,
            fg=WHITE,
            justify="left"
        )

        self.result_label.pack(pady=15, padx=15)

        self.profit_label = tk.Label(
            self.result_card,
            text="Maximum Profit: -- EGP",
            font=("Arial", 17, "bold"),
            bg=DARK_OLIVE,
            fg=YELLOW
        )

        self.profit_label.pack(pady=(5, 20))

    # ================= SIMPLEX CALCULATION =================

    def calculate(self):

        try:

            current_profits = [
                float(entry.get())
                for entry in self.profit_entries
            ]

            current_limits = [
                float(entry.get())
                for entry in self.limit_entries
            ]

            if any(value < 0 for value in current_profits):
                raise ValueError("Profits cannot be negative.")

            if any(value < 0 for value in current_limits):
                raise ValueError("Resources cannot be negative.")

            if all(value == 0 for value in current_profits):
                raise ValueError("Enter at least one positive profit.")

            self.solution, self.maximum_profit, iterations, self.history = (
                simplex_method(
                    current_profits,
                    resources,
                    current_limits
                )
            )

            result_text = ""

            for i, product in enumerate(products):

                result_text += (
                    f"{product}: "
                    f"{self.solution[i]:.2f} units\n"
                )

            result_text += (
                f"\nNumber of Iterations: {iterations}"
            )

            self.result_label.config(
                text=result_text
            )

            self.profit_label.config(
                text=f"Maximum Profit: {self.maximum_profit:.2f} EGP"
            )

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Calculation Error",
                f"Something went wrong:\n{error}"
            )

    # ================= TABLE BUTTON =================

    def create_table_button(self):

        self.table_button = tk.Button(
            self.main_frame,
            text="VIEW SIMPLEX TABLES",
            command=self.open_table_window,
            font=("Arial", 12, "bold"),
            bg=OLIVE,
            fg=WHITE,
            activebackground=DARK_OLIVE,
            activeforeground=YELLOW,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=12
        )

        self.table_button.pack(pady=15)

    # ================= TABLE WINDOW =================

    def open_table_window(self):

        if not self.history:

            messagebox.showinfo(
                "Simplex Tables",
                "Please calculate the solution first."
            )

            return

        self.table_window = tk.Toplevel(self.root)

        self.table_window.title("Simplex Iterations")
        self.table_window.geometry("950x550")
        self.table_window.minsize(650, 400)
        self.table_window.configure(bg=BG)

        tk.Label(
            self.table_window,
            text="SIMPLEX ITERATION TABLES",
            font=("Arial", 18, "bold"),
            bg=DARK_OLIVE,
            fg=YELLOW,
            pady=18
        ).pack(fill="x", padx=15, pady=15)

        control_frame = tk.Frame(
            self.table_window,
            bg=BG
        )

        control_frame.pack(pady=10)

        tk.Label(
            control_frame,
            text="Select Iteration:",
            font=("Arial", 11, "bold"),
            bg=BG,
            fg=DARK
        ).pack(side="left", padx=8)

        self.iteration_var = tk.StringVar()

        self.iteration_box = ttk.Combobox(
            control_frame,
            textvariable=self.iteration_var,
            state="readonly",
            width=18,
            values=[
                f"Iteration {i}"
                for i in range(len(self.history))
            ]
        )

        self.iteration_box.pack(side="left", padx=8)

        self.iteration_box.current(0)

        self.iteration_box.bind(
            "<<ComboboxSelected>>",
            self.show_selected_table
        )

        self.table_info = tk.Label(
            self.table_window,
            text="",
            font=("Arial", 11, "bold"),
            bg=BG,
            fg=OLIVE
        )

        self.table_info.pack(pady=8)

        table_frame = tk.Frame(
            self.table_window,
            bg=CARD
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        self.tree = ttk.Treeview(
            table_frame,
            show="headings"
        )

        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        horizontal_scroll = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        self.tree.grid(row=0, column=0, sticky="nsew")
        vertical_scroll.grid(row=0, column=1, sticky="ns")
        horizontal_scroll.grid(row=1, column=0, sticky="ew")

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        self.display_table(0)

    # ================= DISPLAY TABLE =================

    def show_selected_table(self, event=None):

        selected = self.iteration_box.current()

        if selected >= 0:
            self.display_table(selected)

    def display_table(self, index):

        if not self.history:
            return

        saved = self.history[index]

        tableau = saved["tableau"]
        basic = saved["basic"]

        number_of_variables = len(profits)
        number_of_constraints = len(limits)

        variable_names = (
            [f"X{i + 1}" for i in range(number_of_variables)]
            + [f"S{i + 1}" for i in range(number_of_constraints)]
        )

        columns = (
            ["Basic Variable"]
            + variable_names
            + ["RHS"]
        )

        self.tree.delete(
            *self.tree.get_children()
        )

        self.tree["columns"] = columns

        for column in columns:

            self.tree.heading(
                column,
                text=column
            )

            self.tree.column(
                column,
                width=110,
                minwidth=85,
                anchor="center"
            )

        self.tree.column(
            "Basic Variable",
            width=140
        )

        self.tree.insert(
            "",
            "end",
            values=[
                "Z"
            ] + [
                f"{value:.2f}"
                for value in tableau[0]
            ]
        )

        for i, row in enumerate(tableau[1:]):

            basic_name = variable_names[basic[i]]

            self.tree.insert(
                "",
                "end",
                values=[
                    basic_name
                ] + [
                    f"{value:.2f}"
                    for value in row
                ]
            )

        info = saved["entering"]

        if info:

            info = (
                f"Entering Variable: {saved['entering']}   |   "
                f"Leaving Variable: {saved['leaving']}   |   "
                f"Pivot: {saved['pivot']:.2f}"
            )

        else:

            info = "Initial Simplex Tableau"

        if index == len(self.history) - 1:
            info += "   |   Optimal Solution"

        self.table_info.config(
            text=info
        )


# ================= RUN APPLICATION =================

def run_app():

    root = tk.Tk()

    app = CafeteriaApp(root)

    root.mainloop()


if __name__ == "__main__":
    run_app()