import tkinter as tk
from tkinter import messagebox

contacts = []

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if not name or not phone:
        messagebox.showerror("Error", "Name and phone are required.")
        return

    contacts.append({
        'store': name,
        'phone': phone,
        'email': email,
        'address': address
    })

    messagebox.showinfo("Success", "Contact added!")
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    view_contacts()

def view_contacts():
    contact_list.delete(0, tk.END)
    for contact in contacts:
        contact_list.insert(tk.END, f"{contact['store']} - {contact['phone']}")


root = tk.Tk()
root.title("Contact Book")
root.geometry("400x400")


tk.Label(root, text="Store Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Phone").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root, text="Address").pack()
address_entry = tk.Entry(root)
address_entry.pack()


tk.Button(root, text="Add Contact", command=add_contact).pack(pady=10)

tk.Label(root, text="Contact List").pack()
contact_list = tk.Listbox(root, width=50)
contact_list.pack()


root.mainloop()