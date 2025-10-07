from tkinter import *
from tkinter import ttk, messagebox
import sqlite3 as sql

# Create database connection
connection = sql.connect('listOfTasks.db')
cursor = connection.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS tasks (title TEXT)')
connection.commit()

# Function to add a task
def add_task():
    task_string = task_field.get()
    if len(task_string) == 0:
        messagebox.showinfo('Error', 'Field is Empty')
    else:
        cursor.execute('INSERT INTO tasks VALUES (?)', (task_string,))
        connection.commit()
        list_update()
        task_field.delete(0, END)

# Function to update listbox
def list_update():
    clear_list()
    cursor.execute('SELECT title FROM tasks')
    data = cursor.fetchall()
    for task in data:
        tasks_listbox.insert(END, task[0])

# Function to delete selected task
def delete_task():
    try:
        selected_task = tasks_listbox.get(tasks_listbox.curselection())
        cursor.execute('DELETE FROM tasks WHERE title = ?', (selected_task,))
        connection.commit()
        list_update()
    except:
        messagebox.showinfo('Error', 'No Task Selected. Cannot Delete.')

# Function to delete all tasks
def delete_all_tasks():
    confirm = messagebox.askyesno('Delete All', 'Are you sure you want to delete all tasks?')
    if confirm:
        cursor.execute('DELETE FROM tasks')
        connection.commit()
        list_update()

# Function to clear the listbox
def clear_list():
    tasks_listbox.delete(0, END)

# GUI setup
window = Tk()
window.title("To-Do List")
window.geometry("400x400")
window.config(bg="#FFA500")  # Orange background color

# Title Label
Label(window, text="My To-Do List", font=("Helvetica", 16, "bold"), bg="#FFA500", fg="white").pack(pady=10)

# Input field
task_field = Entry(window, width=25, font=("Arial", 12), bg="white", fg="black", relief=FLAT)
task_field.pack(pady=10)

# Buttons (orange shades)
add_button = Button(window, text="Add Task", width=15, command=add_task, bg="#FF8C00", fg="white", relief=RAISED)
add_button.pack(pady=5)

delete_button = Button(window, text="Delete Task", width=15, command=delete_task, bg="#FF8C00", fg="white", relief=RAISED)
delete_button.pack(pady=5)

delete_all_button = Button(window, text="Delete All", width=15, command=delete_all_tasks, bg="#FF4500", fg="white", relief=RAISED)
delete_all_button.pack(pady=5)

# Listbox
tasks_listbox = Listbox(window, width=50, height=10, bg="#FFF0E0", fg="black", selectbackground="#FFB347", selectforeground="black")
tasks_listbox.pack(pady=10)

# Load tasks
list_update()

window.mainloop()                                              