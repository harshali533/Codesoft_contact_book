import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

# Contact Book Data Structure
contacts = []

# Helper Functions
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()
    if name and phone:
        contacts.append({'name': name, 'phone': phone, 'email': email, 'address': address})
        update_contact_list()
        clear_entries()
        messagebox.showinfo("Success", "Contact added successfully!")
    else:
        messagebox.showwarning("Input Error", "Name and Phone are required.")

def update_contact():
    selected = contact_listbox.focus()
    if not selected:
        messagebox.showwarning("No Selection", "Select a contact to update.")
        return
    index = int(contact_listbox.item(selected, 'text'))
    contacts[index]['name'] = name_entry.get()
    contacts[index]['phone'] = phone_entry.get()
    contacts[index]['email'] = email_entry.get()
    contacts[index]['address'] = address_entry.get()
    update_contact_list()
    clear_entries()
    messagebox.showinfo("Updated", "Contact updated successfully!")

def delete_contact():
    selected = contact_listbox.focus()
    if not selected:
        messagebox.showwarning("No Selection", "Select a contact to delete.")
        return
    index = int(contact_listbox.item(selected, 'text'))
    del contacts[index]
    update_contact_list()
    clear_entries()
    messagebox.showinfo("Deleted", "Contact deleted successfully!")

def search_contact():
    query = search_entry.get().lower()
    filtered = [contact for contact in contacts if query in contact['name'].lower() or query in contact['phone']]
    update_contact_list(filtered)

def update_contact_list(display_list=None):
    contact_listbox.delete(*contact_listbox.get_children())
    if display_list is None:
        display_list = contacts
    for idx, c in enumerate(display_list):
        contact_listbox.insert("", "end", text=str(idx), values=(c['name'], c['phone']))

def on_select(event):
    selected = contact_listbox.focus()
    if selected:
        index = int(contact_listbox.item(selected, 'text'))
        contact = contacts[index]
        name_entry.delete(0, tk.END)
        name_entry.insert(tk.END, contact['name'])
        phone_entry.delete(0, tk.END)
        phone_entry.insert(tk.END, contact['phone'])
        email_entry.delete(0, tk.END)
        email_entry.insert(tk.END, contact['email'])
        address_entry.delete(0, tk.END)
        address_entry.insert(tk.END, contact['address'])

def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Contact Book")
root.geometry("550x480")
root.configure(bg="#dbeafe")

tk.Label(root, text="Contact Book", font=("Arial Rounded MT Bold", 24), bg="#dbeafe", fg="#1e3a8a").pack(pady=10)

frame = tk.Frame(root, bg="#dbeafe")
frame.pack(pady=5)

tk.Label(frame, text="Name:", bg="#dbeafe", fg="#1e40af", font=("Arial", 12)).grid(row=0, column=0, padx=5, sticky="w")
name_entry = tk.Entry(frame, width=30)
name_entry.grid(row=0, column=1, padx=5, pady=2)

tk.Label(frame, text="Phone:", bg="#dbeafe", fg="#1e40af", font=("Arial", 12)).grid(row=1, column=0, padx=5, sticky="w")
phone_entry = tk.Entry(frame, width=30)
phone_entry.grid(row=1, column=1, padx=5, pady=2)

tk.Label(frame, text="Email:", bg="#dbeafe", fg="#1e40af", font=("Arial", 12)).grid(row=2, column=0, padx=5, sticky="w")
email_entry = tk.Entry(frame, width=30)
email_entry.grid(row=2, column=1, padx=5, pady=2)

tk.Label(frame, text="Address:", bg="#dbeafe", fg="#1e40af", font=("Arial", 12)).grid(row=3, column=0, padx=5, sticky="w")
address_entry = tk.Entry(frame, width=30)
address_entry.grid(row=3, column=1, padx=5, pady=2)

button_frame = tk.Frame(root, bg="#dbeafe")
button_frame.pack(pady=7)
tk.Button(button_frame, text="Add", width=10, bg="#2563eb", fg="white", command=add_contact).grid(row=0, column=0, padx=4)
tk.Button(button_frame, text="Update", width=10, bg="#10b981", fg="white", command=update_contact).grid(row=0, column=1, padx=4)
tk.Button(button_frame, text="Delete", width=10, bg="#ef4444", fg="white", command=delete_contact).grid(row=0, column=2, padx=4)
tk.Button(button_frame, text="Clear", width=10, bg="#6b7280", fg="white", command=clear_entries).grid(row=0, column=3, padx=4)

search_frame = tk.Frame(root, bg="#dbeafe")
search_frame.pack(pady=5)
search_entry = tk.Entry(search_frame, width=30)
search_entry.grid(row=0, column=0, padx=5)
tk.Button(search_frame, text="Search", bg="#1d4ed8", fg="white", command=search_contact).grid(row=0, column=1, padx=4)
tk.Button(search_frame, text="Show All", command=lambda: update_contact_list(), bg="#f59e42", fg="#1e3a8a").grid(row=0, column=2, padx=4)

# Contact List Display
tk.Label(root, text="Contacts", font=("Arial", 18), bg="#dbeafe", fg="#2563eb").pack(pady=5)
contact_listbox = ttk.Treeview(root, columns=('Name','Phone'), show='headings', height=9)
contact_listbox.heading('Name', text='Name')
contact_listbox.heading('Phone', text='Phone')
contact_listbox.column('Name', width=200)
contact_listbox.column('Phone', width=150)
contact_listbox.pack(pady=5)

contact_listbox.bind("<<TreeviewSelect>>", on_select)

update_contact_list()

root.mainloop()
