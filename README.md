# Task Management Desktop Application

## 📌 Project Overview
The **Task Management Desktop Application** is a simple, lightweight, and user-friendly GUI (Graphical User Interface) desktop app built to help users keep track of their daily tasks. It allows users to easily add, view, manage, and delete tasks.

This project was built entirely from scratch using Python, and it features a clean and interactive interface to help beginners and professionals alike stay organized.

---

## 🚀 What the Project Does
This application serves as a complete Task Manager where you can:
- **Add New Tasks:** Enter a "Task Title" and a "Description" to create a new task.
- **View All Tasks:** Immediately see a list of all your created tasks in an organized table format.
- **Mark as Done:** Select any pending task and click the "Mark as Done" button to instantly update its status.
- **Delete Tasks:** Select any task from the list and delete it permanently from your records.
- **Persistent Storage:** All tasks are automatically saved to a local database. Even if you close the application and open it again later, your tasks will remain exactly as you left them!

---

## 🛠️ Technologies Used
The application is built using standard, built-in Python libraries, which means there is no need to install heavy external dependencies.

- **Python:** The core programming language used for all background logic.
- **Tkinter (ttk):** The standard GUI library for Python, used to construct the main window, input fields, buttons, and the interactive data table (Treeview).
- **SQLite3:** A lightweight, serverless database engine built into Python. It is used to create and manage the `tasks.db` file where all tasks are securely stored.

---

## 📁 Project Structure
The project consists of two main files once operated:
1. `task_manager.py`: This is the main script containing all of the Python code (UI design + Database logic).
2. `tasks.db`: This is the SQLite database file. It is **automatically created** by the application the very first time you run `task_manager.py`. It holds all your task data.

---

## 💻 How to Run the Application

### Prerequisites
Make sure you have **Python** installed on your computer. You can download it from [python.org](https://www.python.org/).

### Instructions

1. **Open your Terminal, Command Prompt, or PowerShell.**
2. **Navigate to the project folder.** In your terminal, type:
   ```bash
   cd "C:\Users\dell\Downloads\Task management"
   ```
3. **Run the script.** Type the following command and hit Enter:
   ```bash
   python task_manager.py
   ```
4. The "My Task Manager" application window will instantly pop up on your screen.

---

## 📖 How to Use the App
1. **Adding a Task:** Type your task's title in the "Task Title" box and add extra details in the "Description" box. Click the blue **Add Task** button.
2. **Viewing:** Look at the large table on your screen. You will see columns for the ID, Title, Description, and the current Status of your task (which defaults to "Pending").
3. **Completing a Task:** Click on a task row inside the table to select it. Click the green **Mark as Done** button. The task's status will instantly change to "Done".
4. **Deleting a Task:** Click on a task row in the table to select it. Click the red **Delete** button to permanently remove it from the list.

---

*Happy Task Managing!*
