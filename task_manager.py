import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# --- Database Setup ---

def setup_database():
    """
    Connects to SQLite database tasks.db (creates it if it doesn't exist)
    and creates the 'tasks' table if it is not already present.
    """
    # Connect to the database
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    
    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'Pending'
        )
    ''')
    
    # Commit changes and close connection
    conn.commit()
    conn.close()

# --- Main Application Class ---

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("My Task Manager")
        self.root.geometry("600x400")
        
        # Make sure the table exists before we do anything
        setup_database()
        
        # --- UI Design ---
        
        # Frame for User Input
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)
        
        # Title Label and Entry
        tk.Label(input_frame, text="Task Title:").grid(row=0, column=0, padx=5, pady=5)
        self.title_entry = tk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Description Label and Entry
        tk.Label(input_frame, text="Description:").grid(row=1, column=0, padx=5, pady=5)
        self.desc_entry = tk.Entry(input_frame, width=30)
        self.desc_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Add Task Button
        self.add_btn = tk.Button(input_frame, text="Add Task", command=self.add_task, bg="lightblue")
        self.add_btn.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Treeview (Table) to Display Tasks
        columns = ("id", "title", "description", "status")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", selectmode="browse")
        
        # Define Headings
        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Title")
        self.tree.heading("description", text="Description")
        self.tree.heading("status", text="Status")
        
        # Format Columns (width)
        self.tree.column("id", width=30, anchor=tk.CENTER)
        self.tree.column("title", width=150, anchor=tk.W)
        self.tree.column("description", width=250, anchor=tk.W)
        self.tree.column("status", width=100, anchor=tk.CENTER)
        
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Frame for Action Buttons (Delete, Mark as Done)
        action_frame = tk.Frame(self.root)
        action_frame.pack(pady=10)
        
        self.done_btn = tk.Button(action_frame, text="Mark as Done", command=self.mark_as_done, bg="lightgreen")
        self.done_btn.grid(row=0, column=0, padx=10)
        
        self.delete_btn = tk.Button(action_frame, text="Delete", command=self.delete_task, bg="lightcoral")
        self.delete_btn.grid(row=0, column=1, padx=10)
        
        # Automatically load all tasks when the app starts
        self.view_tasks()

    # --- Logic/Functions ---

    def view_tasks(self):
        """
        Clears the current table and loads all tasks from tasks.db into the Treeview.
        """
        # Clear existing data in Treeview
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        # Connect to DB and fetch all tasks
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        rows = cursor.fetchall()
        
        # Insert fetched rows into Treeview
        for row in rows:
            self.tree.insert("", tk.END, values=row)
            
        conn.close()

    def add_task(self):
        """
        Reads the user input, saves it to tasks.db, clears input fields, 
        and updates the Treeview to instantly show the new task.
        """
        title = self.title_entry.get().strip()
        description = self.desc_entry.get().strip()
        
        if not title:
            # Title is required
            messagebox.showwarning("Warning", "Task Title cannot be empty!")
            return
            
        # Insert into database
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", (title, description))
        conn.commit()
        conn.close()
        
        # Clear the input fields
        self.title_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        
        # Refresh the table
        self.view_tasks()

    def delete_task(self):
        """
        Deletes the currently selected task in the Treeview from tasks.db 
        and instantly refreshes the display.
        """
        selected_item = self.tree.focus()  # Get selected item
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a task to delete.")
            return
            
        # Get the ID of the selected task (it's the first value in the values list)
        task_id = self.tree.item(selected_item)['values'][0]
        
        # Delete from database
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        # Refresh the table
        self.view_tasks()

    def mark_as_done(self):
        """
        Updates the status of the selected task in tasks.db to 'Done' 
        and refreshes the Treeview to reflect the change.
        """
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a task to mark as done.")
            return
            
        # Get the ID of the selected task
        task_id = self.tree.item(selected_item)['values'][0]
        
        # Update database
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status = 'Done' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        # Refresh the table
        self.view_tasks()


# --- Execution ---
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
