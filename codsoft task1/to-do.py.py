from tkinter import *
from tkinter import messagebox

# ---------------- WINDOW SETUP ---------------- #

app = Tk()
app.title("Your Everyday To-Do List 📋")
app.geometry("550x600")
app.config(bg="#e8f0fe")

# ---------------- TASK STORAGE ---------------- #

my_tasks = []

# ---------------- FUNCTIONS ---------------- #

def refresh_tasks():
    task_box.delete(0, END)

    for item in my_tasks:
        task_box.insert(END, item)


def create_task():

    user_task = input_box.get().strip()

    if user_task == "":
        messagebox.showerror(
            "⚠ Empty Task",
            "❌ Task cannot be empty!"
        )
        return

    formatted_task = f"📝 {user_task}"

    my_tasks.append(formatted_task)

    refresh_tasks()

    input_box.delete(0, END)


def remove_task():

    try:
        selected_index = task_box.curselection()[0]

        removed = my_tasks.pop(selected_index)

        refresh_tasks()

        messagebox.showinfo(
            "🗑 Task Removed",
            f"Deleted:\n{removed}"
        )

    except:
        messagebox.showwarning(
            "Selection Error",
            "Please select a task first!"
        )


def complete_task():

    try:
        selected_index = task_box.curselection()[0]

        selected_task = my_tasks[selected_index]

        if "✅" not in selected_task:
            my_tasks[selected_index] = f"✅ COMPLETED → {selected_task}"

        refresh_tasks()

    except:
        messagebox.showwarning(
            "Selection Error",
            "Choose a task to mark as completed!"
        )


def clear_all_tasks():

    confirm = messagebox.askyesno(
        "Clear Tasks",
        "Do you want to remove all tasks?"
    )

    if confirm:
        my_tasks.clear()
        refresh_tasks()


# ---------------- TITLE ---------------- #

heading = Label(
    app,
    text="✨ Your Daily To-Do List 📋 ✨",
    font=("Verdana", 22, "bold"),
    bg="#e8f0fe",
    fg="#222"
)

heading.pack(pady=15)

# ---------------- INPUT AREA ---------------- #

input_frame = Frame(app, bg="#e8f0fe")
input_frame.pack(pady=10)

input_box = Entry(
    input_frame,
    width=32,
    font=("Calibri", 15)
)

input_box.grid(row=0, column=0, padx=10)

# ---------------- ADD BUTTON ---------------- #

add_btn = Button(
    input_frame,
    text="➕ Add Task",
    width=14,
    font=("Arial", 11),
    bg="#34a853",
    fg="white",
    command=create_task
)

add_btn.grid(row=0, column=1)

# ---------------- TASK DISPLAY ---------------- #

task_box = Listbox(
    app,
    width=50,
    height=16,
    font=("Calibri", 13),
    bg="light pink",
    fg="#111",
    selectbackground="#90caf9",
    activestyle="none"
)

task_box.pack(pady=20)

# ---------------- BUTTON SECTION ---------------- #

button_section = Frame(app, bg="#e8f0fe")
button_section.pack(pady=15)

done_btn = Button(
    button_section,
    text="✅ Mark Done",
    width=14,
    font=("Arial", 11),
    bg="#4285f4",
    fg="white",
    command=complete_task
)

done_btn.grid(row=0, column=0, padx=8)

delete_btn = Button(
    button_section,
    text="🗑 Delete",
    width=14,
    font=("Arial", 11),
    bg="#ea4335",
    fg="white",
    command=remove_task
)

delete_btn.grid(row=0, column=1, padx=8)

clear_btn = Button(
    button_section,
    text="🧹 Clear All",
    width=14,
    font=("Arial", 11),
    bg="#fbbc05",
    fg="black",
    command=clear_all_tasks
)

clear_btn.grid(row=0, column=2, padx=8)

# ---------------- FOOTER ---------------- #

footer = Label(
    app,
    text="🐍 Built with Python Tkinter",
    font=("Arial", 10, "italic"),
    bg="#e8f0fe",
    fg="gray"
)

footer.pack(side=BOTTOM, pady=10)

# ---------------- MAIN LOOP ---------------- #

app.mainloop()