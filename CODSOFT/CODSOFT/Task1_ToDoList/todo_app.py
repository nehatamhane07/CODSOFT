import json
import os
import random
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

# Constants
DATA_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")


class Task:
    """Represents a single task in the to-do list."""

    def __init__(self, description: str, completed: bool = False):
        self.description = description
        self.completed = completed

    def toggle(self):
        """Toggle the completion status of the task."""
        self.completed = not self.completed

    def to_dict(self) -> dict:
        return {"description": self.description, "completed": self.completed}

    @staticmethod
    def from_dict(data: dict):
        return Task(data["description"], data.get("completed", False))


class TodoApp(tk.Tk):
    """Main application window for the to-do list."""

    def __init__(self):
        super().__init__()
        self.title("To-Do List")
        self.geometry("700x700")
        # color theme for the window
        self.configure(padx=10, pady=10, bg="#eaf2f8")  # soft blue background

        # style configuration for nicer look
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TButton", font=("Segoe UI", 14), padding=8, background="#5dade2")
        style.map("TButton",
                  background=[('active', '#3498db')])
        style.configure("TEntry", font=("Segoe UI", 14))
        style.configure("TLabel", font=("Segoe UI", 14))
        style.configure("Header.TLabel", font=("Segoe UI", 24, "bold"), foreground="#1b4f72")
        style.configure("Quote.TLabel", font=("Segoe UI", 16, "italic"), foreground="#2e4053")
        style.configure("Completed.TLabel", foreground="gray")
        style.configure("Pending.TLabel", foreground="black")
        style.configure("TCheckbutton", font=("Segoe UI", 14))
        style.configure("TRadiobutton", font=("Segoe UI", 13))
        style.configure("Status.TLabel", font=("Segoe UI", 12), background="#d5dbdb")
        # motivational quotes
        self.quotes = [
            "The secret of getting ahead is getting started. – Mark Twain",
            "It always seems impossible until it's done. – Nelson Mandela",
            "Don’t watch the clock; do what it does. Keep going. – Sam Levenson",
            "Success is the sum of small efforts repeated day in and day out. – R. Collier",
            "Believe you can and you're halfway there. – Theodore Roosevelt",
        ]
        self.tasks: list[Task] = []
        self.filtered_tasks: list[Task] = []
        self.filter_status = tk.StringVar(value="All")

        self._load_tasks()
        self._create_widgets()
        # choose a random quote to display
        self.quote_var.set(random.choice(self.quotes))
        self._refresh_task_list()

    def _create_widgets(self):
        # Header
        header = ttk.Label(self, text="My To-Do List", style="Header.TLabel")
        header.pack(pady=(0, 5))

        # motivational quote
        self.quote_var = tk.StringVar()
        quote_label = ttk.Label(self, textvariable=self.quote_var, style="Quote.TLabel", wraplength=600, justify="center")
        quote_label.pack(pady=(0, 15))

        # Input frame
        input_frame = ttk.Frame(self, style="TFrame")
        input_frame.pack(fill="x", pady=5)

        self.entry_var = tk.StringVar()
        entry = ttk.Entry(input_frame, textvariable=self.entry_var)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        entry.bind("<Return>", lambda e: self.add_task())

        add_btn = ttk.Button(input_frame, text="Add Task", command=self.add_task)
        add_btn.pack(side="right")

        # Filter
        filter_frame = ttk.Frame(self)
        filter_frame.pack(fill="x", pady=5)

        ttk.Label(filter_frame, text="Show:", style="TLabel").pack(side="left")
        for opt in ["All", "Pending", "Completed"]:
            r = ttk.Radiobutton(
                filter_frame,
                text=opt,
                value=opt,
                variable=self.filter_status,
                command=self._refresh_task_list,
                style="TRadiobutton",
            )
            r.pack(side="left", padx=5)

        # Task list frame with scrollbar
        list_frame = ttk.Frame(self)
        list_frame.pack(fill="both", expand=True, pady=5)

        self.canvas = tk.Canvas(list_frame)
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.canvas.yview)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.task_container = ttk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.task_container, anchor="nw")

        # Status bar
        self.status_var = tk.StringVar()
        self.status_bar = ttk.Label(self, textvariable=self.status_var, relief="sunken", anchor="w", style="Status.TLabel")
        self.status_bar.pack(fill="x", pady=(5,0))

    def add_task(self):
        desc = self.entry_var.get().strip()
        if not desc:
            return

        self.tasks.append(Task(desc))
        self.entry_var.set("")
        self._save_tasks()
        self._refresh_task_list()
        messagebox.showinfo("Task Added", f"Added: {desc}")
        # update quote
        self.quote_var.set(random.choice(self.quotes))

    def _task_clicked(self, index):
        task = self.filtered_tasks[index]
        self._show_task_context_menu(task)

    def _show_task_context_menu(self, task):
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Edit", command=lambda: self.edit_task(task))
        menu.add_command(label="Complete" if not task.completed else "Uncomplete", command=lambda: self.toggle_task(task))
        menu.add_command(label="Delete", command=lambda: self.delete_task(task))
        try:
            menu.tk_popup(self.winfo_pointerx(), self.winfo_pointery())
        finally:
            menu.grab_release()

    def edit_task(self, task: Task):
        new_desc = simpledialog.askstring("Edit Task", "Update the task:", initialvalue=task.description)
        if new_desc is not None:
            task.description = new_desc.strip()
            self._save_tasks()
            self._refresh_task_list()

    def toggle_task(self, task: Task):
        task.toggle()
        self._save_tasks()
        self._refresh_task_list()
        if task.completed:
            messagebox.showinfo("Task Completed", f"Completed: {task.description}")
        # refresh quote when status changes
        self.quote_var.set(random.choice(self.quotes))

    def delete_task(self, task: Task):
        if messagebox.askyesno("Confirm Delete", f"Delete '{task.description}'?"):
            self.tasks.remove(task)
            self._save_tasks()
            self._refresh_task_list()

    def _load_tasks(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.tasks = [Task.from_dict(d) for d in data]
            except Exception:
                self.tasks = []
        else:
            self.tasks = []

    def _save_tasks(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=2)

    def _refresh_task_list(self):
        for widget in self.task_container.winfo_children():
            widget.destroy()

        status = self.filter_status.get()
        if status == "All":
            self.filtered_tasks = list(self.tasks)
        elif status == "Completed":
            self.filtered_tasks = [t for t in self.tasks if t.completed]
        else:
            self.filtered_tasks = [t for t in self.tasks if not t.completed]

        for idx, task in enumerate(self.filtered_tasks):
            # alternate row color for readability
            bg = "#ffffff" if idx % 2 == 0 else "#e6f7ff"
            frame = tk.Frame(self.task_container, bg=bg)
            frame.pack(fill="x", pady=1)

            var = tk.BooleanVar(value=task.completed)
            cb = ttk.Checkbutton(
                frame,
                variable=var,
                command=lambda t=task: self.toggle_task(t),
                style="TCheckbutton",
            )
            cb.pack(side="left", padx=5, pady=2)

            lbl_style = "Completed.TLabel" if task.completed else "Pending.TLabel"
            label = ttk.Label(
                frame,
                text=task.description,
                style=lbl_style,
            )
            label.pack(side="left", fill="x", expand=True, padx=5, pady=2)
            frame.bind("<Button-3>", lambda e, i=idx: self._task_clicked(i))
            label.bind("<Button-3>", lambda e, i=idx: self._task_clicked(i))
            cb.bind("<Button-3>", lambda e, i=idx: self._task_clicked(i))

        total = len(self.tasks)
        done = len([t for t in self.tasks if t.completed])
        self.status_var.set(f"Total: {total} | Completed: {done}")


def main():
    app = TodoApp()
    app.mainloop()


if __name__ == "__main__":
    main()
