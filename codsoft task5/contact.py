from tkinter import *
from tkinter import messagebox

# ---------------- WINDOW ---------------- #

root = Tk()
root.title("Smart Contact Book")
root.geometry("750x600")
root.config(bg="#f4f4f4")

# ---------------- DATA STORAGE ---------------- #

all_contacts = []

# ---------------- FUNCTIONS ---------------- #

def refresh_contact_box():

    contact_box.delete(0, END)

    for item in all_contacts:

        display_text = f"{item['name']}  |  {item['phone']}"

        contact_box.insert(END, display_text)


def clear_inputs():

    name_input.delete(0, END)
    phone_input.delete(0, END)
    email_input.delete(0, END)
    address_input.delete(0, END)


def save_contact():

    person_name = name_input.get().strip()
    person_phone = phone_input.get().strip()
    person_email = email_input.get().strip()
    person_address = address_input.get().strip()

    # ---------- VALIDATION ---------- #

    if person_name == "" or person_phone == "":
        messagebox.showwarning(
            "Missing Data",
            "Name and Phone Number are required!"
        )
        return

    if not person_phone.isdigit():
        messagebox.showerror(
            "Invalid Number",
            "Phone number should contain only digits."
        )
        return

    if len(person_phone) != 10:
        messagebox.showerror(
            "Invalid Number",
            "Phone number must contain exactly 10 digits."
        )
        return

    # ---------- SAVE CONTACT ---------- #

    new_contact = {
        "name": person_name,
        "phone": person_phone,
        "email": person_email,
        "address": person_address
    }

    all_contacts.append(new_contact)

    refresh_contact_box()
    clear_inputs()

    messagebox.showinfo(
        "Success",
        "Contact saved successfully!"
    )


def show_contact(event):

    selected = contact_box.curselection()

    if not selected:
        return

    index_num = selected[0]

    chosen_contact = all_contacts[index_num]

    clear_inputs()

    name_input.insert(0, chosen_contact["name"])
    phone_input.insert(0, chosen_contact["phone"])
    email_input.insert(0, chosen_contact["email"])
    address_input.insert(0, chosen_contact["address"])


def edit_contact():

    selected = contact_box.curselection()

    if not selected:
        messagebox.showwarning(
            "Select Contact",
            "Please select a contact first."
        )
        return

    updated_phone = phone_input.get().strip()

    if not updated_phone.isdigit() or len(updated_phone) != 10:
        messagebox.showerror(
            "Invalid Number",
            "Phone number must contain exactly 10 digits."
        )
        return

    index_num = selected[0]

    all_contacts[index_num] = {
        "name": name_input.get(),
        "phone": updated_phone,
        "email": email_input.get(),
        "address": address_input.get()
    }

    refresh_contact_box()

    messagebox.showinfo(
        "Updated",
        "Contact updated successfully!"
    )


def remove_contact():

    selected = contact_box.curselection()

    if not selected:
        messagebox.showwarning(
            "Select Contact",
            "Choose a contact to delete."
        )
        return

    answer = messagebox.askyesno(
        "Delete",
        "Are you sure you want to delete this contact?"
    )

    if answer:

        index_num = selected[0]

        all_contacts.pop(index_num)

        refresh_contact_box()
        clear_inputs()

        messagebox.showinfo(
            "Deleted",
            "Contact removed successfully."
        )


def search_contact():

    keyword = search_input.get().lower()

    contact_box.delete(0, END)

    for item in all_contacts:

        if (
            keyword in item["name"].lower()
            or
            keyword in item["phone"]
        ):

            contact_box.insert(
                END,
                f"{item['name']}  |  {item['phone']}"
            )

# ---------------- TITLE ---------------- #

Label(
    root,
    text="📱 Smart Contact Book",
    font=("Arial", 22, "bold"),
    bg="#f4f4f4",
    fg="black"
).pack(pady=15)

# ---------------- SEARCH ---------------- #

search_frame = Frame(root, bg="#f4f4f4")
search_frame.pack(pady=10)

search_input = Entry(
    search_frame,
    width=35,
    font=("Arial", 12)
)

search_input.grid(row=0, column=0, padx=10)

Button(
    search_frame,
    text="Search",
    bg="black",
    fg="white",
    width=12,
    command=search_contact
).grid(row=0, column=1)

# ---------------- CONTACT LIST ---------------- #

contact_box = Listbox(
    root,
    width=70,
    height=12,
    font=("Arial", 11),
    selectbackground="black",
    selectforeground="white"
)

contact_box.pack(pady=15)

contact_box.bind(
    "<<ListboxSelect>>",
    show_contact
)

# ---------------- FORM ---------------- #

form_frame = Frame(root, bg="#f4f4f4")
form_frame.pack(pady=10)

# Name
Label(
    form_frame,
    text="Name",
    bg="#f4f4f4",
    font=("Arial", 11)
).grid(row=0, column=0, pady=8)

name_input = Entry(
    form_frame,
    width=40,
    font=("Arial", 11)
)

name_input.grid(row=0, column=1)

# Phone
Label(
    form_frame,
    text="Phone",
    bg="#f4f4f4",
    font=("Arial", 11)
).grid(row=1, column=0, pady=8)

phone_input = Entry(
    form_frame,
    width=40,
    font=("Arial", 11)
)

phone_input.grid(row=1, column=1)

# Email
Label(
    form_frame,
    text="Email",
    bg="#f4f4f4",
    font=("Arial", 11)
).grid(row=2, column=0, pady=8)

email_input = Entry(
    form_frame,
    width=40,
    font=("Arial", 11)
)

email_input.grid(row=2, column=1)

# Address
Label(
    form_frame,
    text="Address",
    bg="#f4f4f4",
    font=("Arial", 11)
).grid(row=3, column=0, pady=8)

address_input = Entry(
    form_frame,
    width=40,
    font=("Arial", 11)
)

address_input.grid(row=3, column=1)

# ---------------- BUTTONS ---------------- #

button_frame = Frame(root, bg="#f4f4f4")
button_frame.pack(pady=25)

Button(
    button_frame,
    text="Add Contact",
    width=15,
    bg="black",
    fg="white",
    command=save_contact
).grid(row=0, column=0, padx=10)

Button(
    button_frame,
    text="Update",
    width=15,
    bg="gray30",
    fg="white",
    command=edit_contact
).grid(row=0, column=1, padx=10)

Button(
    button_frame,
    text="Delete",
    width=15,
    bg="gray50",
    fg="white",
    command=remove_contact
).grid(row=0, column=2, padx=10)

Button(
    button_frame,
    text="Clear",
    width=15,
    bg="gray70",
    command=clear_inputs
).grid(row=0, column=3, padx=10)

# ---------------- RUN APP ---------------- #

root.mainloop()