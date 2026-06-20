from tkinter import *
from tkinter import ttk,messagebox
import sqlite3
import sqlite3

conn = sqlite3.connect("ngo.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS volunteers(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
phone TEXT,
email TEXT,
skills TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS donations(
id INTEGER PRIMARY KEY AUTOINCREMENT,
donor TEXT,
amount REAL
)
""")

conn.commit()
conn.close()

# ---------- DATABASE ----------

def connect():
    return sqlite3.connect("ngo.db")

# ---------- VOLUNTEERS ----------

def add_volunteer():
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO volunteers(name,phone,email,skills) VALUES(?,?,?,?)",
        (name_var.get(),
         phone_var.get(),
         email_var.get(),
         skills_var.get())
    )

    conn.commit()
    conn.close()

    messagebox.showinfo("Success","Volunteer Added")
    clear_fields()
    show_volunteers()

def show_volunteers():

    for row in tree.get_children():
        tree.delete(row)

    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM volunteers")

    rows = cur.fetchall()

    for row in rows:
        tree.insert("",END,values=row)

    conn.close()

def delete_volunteer():

    selected = tree.focus()

    if not selected:
        return

    data = tree.item(selected)

    vid = data["values"][0]

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM volunteers WHERE id=?",
        (vid,)
    )

    conn.commit()
    conn.close()

    show_volunteers()

def search_volunteer():

    keyword = search_var.get()

    for row in tree.get_children():
        tree.delete(row)

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM volunteers WHERE name LIKE ?",
        ('%'+keyword+'%',)
    )

    rows = cur.fetchall()

    for row in rows:
        tree.insert("",END,values=row)

    conn.close()

def clear_fields():
    name_var.set("")
    phone_var.set("")
    email_var.set("")
    skills_var.set("")

# ---------- DONATIONS ----------

def add_donation():

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO donations(donor,amount) VALUES(?,?)",
        (donor_var.get(),
         amount_var.get())
    )

    conn.commit()
    conn.close()

    messagebox.showinfo("Success","Donation Added")

# ---------- GUI ----------

root = Tk()
root.title("NayePankh Foundation Management System")
root.geometry("950x600")

name_var = StringVar()
phone_var = StringVar()
email_var = StringVar()
skills_var = StringVar()

search_var = StringVar()

donor_var = StringVar()
amount_var = StringVar()

Label(root,
      text="NayePankh Foundation Management System",
      font=("Arial",18,"bold")).pack(pady=3)

frame = Frame(root)
frame.pack()

Label(frame,text="Name").grid(row=0,column=0)
Entry(frame,textvariable=name_var).grid(row=0,column=1)

Label(frame,text="Phone").grid(row=1,column=0)
Entry(frame,textvariable=phone_var).grid(row=1,column=1)

Label(frame,text="Email").grid(row=2,column=0)
Entry(frame,textvariable=email_var).grid(row=2,column=1)

Label(frame,text="Skills").grid(row=3,column=0)
Entry(frame,textvariable=skills_var).grid(row=3,column=1)

Button(frame,
       text="Add Volunteer",
       command=add_volunteer,
       bg="green",
       fg="white").grid(row=4,columnspan=2,pady=10)

# Search

Label(root,text="Search Volunteer").pack()

Entry(root,textvariable=search_var).pack()

Button(root,
       text="Search",
       command=search_volunteer).pack(pady=5)

# Treeview

tree = ttk.Treeview(root,
                    columns=("ID","Name","Phone","Email","Skills"),
                    show="headings")

tree.heading("ID",text="ID")
tree.heading("Name",text="Name")
tree.heading("Phone",text="Phone")
tree.heading("Email",text="Email")
tree.heading("Skills",text="Skills")

tree.pack(fill=BOTH,expand=True,pady=10)

Button(root,
       text="Delete Selected Volunteer",
       command=delete_volunteer,
       bg="red",
       fg="white").pack(pady=5)

# Donation Section

Label(root,
      text="Donation Section",
      font=("Arial",14,"bold")).pack()

donation_frame = Frame(root)
donation_frame.pack()

Label(donation_frame,text="Donor").grid(row=0,column=0)
Entry(donation_frame,textvariable=donor_var).grid(row=0,column=1)

Label(donation_frame,text="Amount").grid(row=1,column=0)
Entry(donation_frame,textvariable=amount_var).grid(row=1,column=1)

Button(donation_frame,
       text="Add Donation",
       command=add_donation,
       bg="blue",
       fg="white").grid(row=2,columnspan=2,pady=10)

show_volunteers()

root.mainloop()