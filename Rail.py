import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import mysql.connector
from datetime import datetime
import matplotlib.pyplot as plt

# LOGIN SYSTEM

current_role = None

def login():

    global current_role

    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "admin" and password == "admin123":
        current_role = "admin"
        login_window.destroy()

    elif username == "user" and password == "user123":
        current_role = "user"
        login_window.destroy()

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password"
        )


login_window = tk.Tk()
login_window.title("SMART RAIL LOGIN")
login_window.geometry("450x350")
login_window.configure(bg="#1565C0")

tk.Label(
    login_window,
    text="SMART RAIL LOGIN",
    font=("Algerian",20,"bold"),
    bg="#1565C0",
    fg="white"
).pack(pady=20)

tk.Label(
    login_window,
    text="Username",
    font=("Verdana",12,"bold"),
    bg="#1565C0",
    fg="white"
).pack()

username_entry = tk.Entry(login_window,width=25)
username_entry.pack(pady=5)

tk.Label(
    login_window,
    text="Password",
    font=("Verdana",12,"bold"),
    bg="#1565C0",
    fg="white"
).pack()

password_entry = tk.Entry(
    login_window,
    show="*",
    width=25
)
password_entry.pack(pady=5)

tk.Button(
    login_window,
    text="Login",
    command=login,
    bg="green",
    fg="white",
    font=("Verdana",12,"bold")
).pack(pady=20)


login_window.mainloop()

if current_role is None:
    exit()

    

# DATABASE CONNECTION 
conn = mysql.connector.connect(
    host="localhost",
    user="YOUR_MYSQL_USERNAME",
    password="YOUR_MYSQL_PASSWORD",
    database="fycspy"
    )

cursor = conn.cursor()

# MAIN WINDOW
root = tk.Tk()
root.title("SMART RAIL 🚆")
root.geometry("1400x850")#1250x780
root.configure(bg="blue")

title = tk.Label(root,
                 text="🚆 RAIL RESERVATION SYSTEM 🚆",
                 font=("Algerian", 28, "bold"),
                 bg="blue",
                 fg="white")
title.pack(pady=20)

style = ttk.Style()
style.configure("TNotebook.Tab", font=("Georgia", 13, "bold"), padding=[20,10])

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=40, pady=20)

# GLOBAL VARIABLES 
food_total_price = 0
selected_food_details = ""
seat_number_generated = 0

## TAB 1 – TRAIN & JOURNEY DETAILS

tab1 = tk.Frame(notebook, bg="pink")
notebook.add(tab1, text="   🚆 Train & Journey   ")

tk.Label(tab1,text="Select Train",bg="white",font=("Verdana",14,"bold")).pack(pady=10)

# Load train names directly from database
cursor.execute("SELECT train_name FROM trains")
train_list = [row[0] for row in cursor.fetchall()]

train_combo = ttk.Combobox(tab1, values=train_list, width=30)
train_combo.pack(pady=18)

tk.Label(tab1,text="Boarding Station",bg="white",font=("Verdana",14,"bold")).pack()
board_combo = ttk.Combobox(tab1, values=[
    "LTT-Lokmanya Tilak Terminus","Bandra Terminus","Dadar","Ajmer Junction","Jaipur Junction","Gorakhpur Junction ","Basti Junction","Surat","Delhi","Jodhpur","Lucknow","Raipur"
], width=30)
board_combo.pack(pady=18)

tk.Label(tab1,text="Destination Station",bg="white",font=("Verdana",14,"bold")).pack()
dest_combo = ttk.Combobox(tab1, values=[
   "LTT-Lokmanya Tilak Terminus","Bandra Terminus","Dadar","Ajmer Junction","Jaipur Junction","Gorakhpur Junction ","Basti Junction","Surat","Delhi","Jodhpur","Lucknow","Raipur"
], width=30)
dest_combo.pack(pady=18)

tk.Label(tab1,text="Journey Date",bg="white",font=("Verdana",14,"bold")).pack()
date_entry = DateEntry(tab1,date_pattern='yyyy-mm-dd')
date_entry.pack(pady=18)

tk.Label(tab1,text="Class",bg="white",font=("Verdana",14,"bold")).pack()
class_combo = ttk.Combobox(tab1, values=["Sleeper","1-Tier AC","2-Tier AC","3-Tier AC"], width=30)
class_combo.pack(pady=18)

def submit_journey():

    if train_combo.get().strip() == "":
        messagebox.showerror("Error", "Please Select Train")
        return

    if board_combo.get().strip() == "":
        messagebox.showerror("Error", "Please Select Boarding Station")
        return

    if dest_combo.get().strip() == "":
        messagebox.showerror("Error", "Please Select Destination Station")
        return

    if board_combo.get() == dest_combo.get():
        messagebox.showerror("Error", "Boarding and Destination cannot be same")
        return

    if class_combo.get().strip() == "":
        messagebox.showerror("Error", "Please Select Travel Class")
        return

    messagebox.showinfo("Journey Saved","Train & Journey Details Saved Successfully!")


    notebook.select(tab2)

tk.Button(tab1,
          text="Submit Journey Details",
          command=submit_journey,
          bg="red",
          fg="white",
          font=("Verdana",16,"bold")
          ).pack(pady=10)



## TAB 2 – PASSENGER FORM

tab2 = tk.Frame(notebook, bg="lightgreen")
notebook.add(tab2, text="   👨‍👩‍👧 Passenger Details   ")

passenger_entries = []

tk.Label(
    tab2,
    text="Passenger Details",
    bg="white",
    font=("Verdana",16,"bold")
).pack(pady=15)

# Name
tk.Label(
    tab2,
    text="Passenger Name",
    bg="lightgreen",
    font=("Verdana",12,"bold")
).pack(pady=5)

name_entry = tk.Entry(tab2, width=40, font=("Verdana",10))
name_entry.pack()

# Age
tk.Label(
    tab2,
    text="Age",
    bg="lightgreen",
    font=("Verdana",12,"bold")
).pack(pady=5)

age_entry = tk.Entry(tab2, width=20, font=("Verdana",10))
age_entry.pack()

# Gender
tk.Label(
    tab2,
    text="Gender",
    bg="lightgreen",
    font=("Verdana",12,"bold")
).pack(pady=5)

gender_combo = ttk.Combobox(
    tab2,
    values=["Male", "Female", "Other"],
    width=18
)
gender_combo.pack()

# Address
tk.Label(
    tab2,
    text="Address",
    bg="lightgreen",
    font=("Verdana",12,"bold")
).pack(pady=5)

address_entry = tk.Entry(tab2, width=50, font=("Verdana",10))
address_entry.pack()

# Counter Label
count_label = tk.Label(
    tab2,
    text="Passengers Added : 0",
    bg="lightgreen",
    fg="blue",
    font=("Verdana",12,"bold")
)
count_label.pack(pady=15)

# Add Passenger Function
def add_passenger():

    name = name_entry.get().strip()
    age = age_entry.get().strip()
    gender = gender_combo.get().strip()
    address = address_entry.get().strip()

    if name == "" or age == "" or gender == "" or address == "":
        messagebox.showerror(
            "Error",
            "Please Fill All Passenger Details"
        )
        return

    if not age.isdigit():
        messagebox.showerror(
            "Error",
            "Age Must Be Numeric"
        )
        return

    passenger_entries.append(
        (name, age, gender, address)
    )

    count_label.config(
        text=f"Passengers Added : {len(passenger_entries)}"
    )

    messagebox.showinfo(
        "Passenger Added",
        f"{name} Added Successfully"
    )

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    gender_combo.set("")
    address_entry.delete(0, tk.END)

# Submit Passenger Function
def submit_passengers():

    if len(passenger_entries) == 0:
        messagebox.showerror(
            "Error",
            "Please Add At Least One Passenger"
        )
        return

    messagebox.showinfo(
        "Saved",
        f"{len(passenger_entries)} Passenger(s) Saved Successfully!"
    )

    notebook.select(tab3)

# Buttons Frame
button_frame = tk.Frame(tab2, bg="lightgreen")
button_frame.pack(pady=20)

tk.Button(
    button_frame,
    text="Add Passenger",
    command=add_passenger,
    bg="#2E7D32",
    fg="white",
    font=("Verdana",12,"bold"),
    width=18
).pack(side="left", padx=10)

tk.Button(
    button_frame,
    text="Submit Passenger Details",
    command=submit_passengers,
    bg="#1B5E20",
    fg="white",
    font=("Verdana",12,"bold"),
    width=22
).pack(side="left", padx=10)





## TAB 3 – FOOD (MULTIPLE ITEMS SELECTION)

tab3 = tk.Frame(notebook, bg="lightblue")
notebook.add(tab3, text="      🍱 Food      ")

tk.Label(tab3,
         text="Select Food Items",
         bg="white",
         font=("Helvetica",18,"bold")).pack(pady=15)

# Food items with prices
food_items = {
    "Veg Meal": 100,
    "Non-Veg Meal": 150,
    "Snacks": 70,
    "Water Bottle": 20,
    "Tea/Coffee": 30
}

food_spinboxes = {}

food_frame = tk.Frame(tab3, bg="lightblue")
food_frame.pack(pady=10)

row = 0
for item, price in food_items.items():

    tk.Label(food_frame,
             text=f"{item} - ₹{price}",
             bg="lightblue",
             font=("Helvetica",14,"bold")).grid(row=row, column=0, padx=10, pady=5, sticky="w")

    qty_spin = tk.Spinbox(food_frame, from_=0, to=10, width=5)
    qty_spin.grid(row=row, column=1, padx=10)

    food_spinboxes[item] = qty_spin
    row += 1

# Default values
food_total_price = 0
selected_food_details = ""

def submit_food():
    global food_total_price, selected_food_details

    food_total_price = 0
    selected_food_details = ""

    for item, price in food_items.items():

        qty = int(food_spinboxes[item].get())

        if qty > 0:
            item_total = price * qty
            food_total_price += item_total
            selected_food_details += f"{item} x {qty} = ₹{item_total}\n"

    if food_total_price == 0:
        messagebox.showinfo(
        "No Food Selected",
        "Proceeding Without Food Service."
        )
        notebook.select(tab4)
        return

    messagebox.showinfo(
        "Food Selected",
        selected_food_details + f"\nTotal Food Cost: ₹{food_total_price}"
    )

    notebook.select(tab4)




tk.Button(tab3,
          text="Submit Food",
          command=submit_food,
          bg="magenta",
          fg="white",
          font=("Helvetica",14,"bold"),
          width=20).pack(pady=20)



tk.Button(
    tab3,
    text="Skip Food",
    command=lambda: notebook.select(tab4),
    bg="orange",
    fg="white",
    font=("Helvetica",14,"bold"),
    width=20
).pack(pady=5)



## TAB 4 – FINAL BOOKING (FIXED)

tab4 = tk.Frame(notebook, bg="#CE93D8")
notebook.add(tab4, text="   🎫 Final Booking   ")

fare_label = tk.Label(tab4,
                      text="Total Fare: ₹0",
                      bg="white",
                      font=("Helvetica",18,"bold"))
fare_label.pack(pady=10)

def calculate_fare():

    train = train_combo.get()
    travel_class = class_combo.get()

    if train == "" or travel_class == "":
        messagebox.showerror("Error","Select Train and Class")
        return 0

    passengers = len(passenger_entries)

    cursor.execute("""
        SELECT fare_sleeper,fare_1_ac,fare_2_ac,fare_3_ac
        FROM trains WHERE train_name=%s
    """,(train,))

    sleeper, ac1, ac2, ac3 = cursor.fetchone()

    if travel_class == "Sleeper":
        base = sleeper
    elif travel_class == "1-Tier AC":
        base = ac1
    elif travel_class == "2-Tier AC":
        base = ac2
    else:
        base = ac3

    total = (base * passengers) + food_total_price
    fare_label.config(text=f"Total Fare: ₹{total}")

    return total

tk.Button(tab4,
          text="Generate Fare",
          command=calculate_fare,
          bg="#8E24AA",
          fg="white",
          font=("Helvetica",12,"bold")).pack(pady=5)





def book_ticket():

    if len(passenger_entries) == 0:
        messagebox.showerror(
            "Error",
            "Please Add At Least One Passenger"
        )
        notebook.select(tab2)
        return



    train = train_combo.get()
    travel_class = class_combo.get()

    if train == "":
        messagebox.showerror(
        "Error",
        "Please Complete Train & Journey Details First"
    )
        notebook.select(tab1)
        return

    if travel_class == "":
        messagebox.showerror(
        "Error",
        "Please Complete Train & Journey Details First"
    )
        notebook.select(tab1)
        return

    passengers = len(passenger_entries)

    journey_date = date_entry.get_date().strftime("%Y-%m-%d")
    cursor.execute("""
        SELECT train_id,fare_sleeper,fare_1_ac,fare_2_ac,fare_3_ac
        FROM trains WHERE train_name=%s
    """,(train,))

    result = cursor.fetchone()

    if result is None:
        messagebox.showerror("Error","Train Not Found")
        return

    train_id, sleeper, ac1, ac2, ac3 = result

    if class_combo.get() == "Sleeper":
        base = sleeper
    elif class_combo.get() == "1-Tier AC":
        base = ac1
    elif class_combo.get() == "2-Tier AC":
        base = ac2
    else:
        base = ac3

    ticket_fare_total = base * passengers
    food_fare_total = food_total_price
    grand_total = ticket_fare_total + food_fare_total

    # ADDED: Per Passenger Fare Calculation
    per_ticket_fare = base
    per_food_share = food_fare_total / passengers if passengers > 0 else 0
    per_person_total = per_ticket_fare + per_food_share

    cursor.execute("SELECT COUNT(*) FROM bookings WHERE train_id=%s",(train_id,))
    booked = cursor.fetchone()[0]

    starting_seat = booked + 1

    first_booking_id = None
    passenger_details = ""

    for i in range(passengers):

        name, age, gender, address = passenger_entries[i]

        cursor.execute("""
        INSERT INTO passengers(name, age, gender, address)
        VALUES(%s,%s,%s,%s)
    """, (name, age, gender, address))
        
        passenger_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO bookings
            (passenger_id, train_id, journey_date, travel_class, seat_number, total_fare)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            passenger_id,
            train_id,
            journey_date,
            class_combo.get(),
            starting_seat + i,
            per_person_total   # CHANGED FROM grand_total
        ))

        booking_id = cursor.lastrowid

        if first_booking_id is None:
            first_booking_id = booking_id

        passenger_details += f"{name} → Seat {starting_seat + i}\n"

    conn.commit()
    messagebox.showinfo("Booking Successful",
    f"Booking IDs (PNR): "
    f"{', '.join(str(first_booking_id + i) for i in range(passengers))}\n\n"
    f"Train Name: {train}\n"
    f"Class: {travel_class}\n\n"
    f"Passenger & Seat Details:\n{passenger_details}\n"
    f"Ticket Fare: ₹{ticket_fare_total}\n"
    f"Food Fare: ₹{food_fare_total}\n"
    f"---------------------------------\n"
    f"Total Amount Paid: ₹{grand_total}"
)
tk.Button(tab4,
          text="Submit Booking",
          command=book_ticket,
          bg="#6A1B9A",
          fg="white",
          font=("Helvetica",14,"bold"),
          width=20).pack(pady=15)


## TAB 5 – CANCEL TICKET

tab5 = tk.Frame(notebook, bg="#EF9A9A")
notebook.add(tab5, text="   ❌ Cancel Ticket   ")

# Title
tk.Label(tab5,
         text="Ticket Cancellation",
         bg="white",
         font=("Helvetica",20,"bold")
         ).pack(pady=30)

# Booking ID Label
tk.Label(tab5,
         text="Enter Your Booking ID:",
         bg="#EF9A9A",
         font=("Helvetica",14,"bold")
         ).pack(pady=10)

# Entry
cancel_entry = tk.Entry(tab5,
                        width=25,
                        font=("Helvetica",14))
cancel_entry.pack(pady=10)


# Cancel Function
def cancel_ticket():

    booking_id = cancel_entry.get()

    if booking_id == "":
        messagebox.showerror("Error", "Please Enter Booking ID")
        return

    # Step 1: Get passenger_id and total fare
    cursor.execute("""
        SELECT passenger_id, total_fare 
        FROM bookings 
        WHERE booking_id=%s
    """, (booking_id,))

    data = cursor.fetchone()

    if data is None:
        messagebox.showerror("Error", "Booking ID Not Found")
        return

    passenger_id, total_fare = data
    refund = total_fare * 0.8

    # Step 2: Delete booking first
    cursor.execute("DELETE FROM bookings WHERE booking_id=%s", (booking_id,))

    # Step 3: Delete passenger linked to that booking
    cursor.execute("DELETE FROM passengers WHERE passenger_id=%s", (passenger_id,))

    conn.commit()

    messagebox.showinfo("Ticket Cancelled",
                        f"Booking ID: {booking_id}\n"
                        f"Refund Amount (80%): ₹{refund}")

    cancel_entry.delete(0, tk.END)
# Cancel Button
tk.Button(tab5,
          text="Cancel Ticket",
          command=cancel_ticket,
          bg="#C62828",
          fg="white",
          font=("Helvetica",14,"bold"),
          width=20
          ).pack(pady=20)




## TAB 6 – BOOKING GRAPH

if current_role == "admin":

    tab6 = tk.Frame(notebook, bg="#BBDEFB")
    notebook.add(tab6, text="📊 Booking Graph")

    tk.Label(
        tab6,
        text="Train Booking Report",
        bg="white",
        font=("Helvetica",20,"bold")
    ).pack(pady=40)

    def show_graph():

        cursor.execute("""
            SELECT trains.train_name,
                   COUNT(bookings.booking_id)
            FROM trains
            LEFT JOIN bookings
            ON trains.train_id = bookings.train_id
            GROUP BY trains.train_name
        """)

        data = cursor.fetchall()

        if not data:
            messagebox.showinfo(
                "Info",
                "No Booking Data Available"
            )
            return

        trains = []
        counts = []

        for row in data:
            trains.append(row[0])
            counts.append(row[1])

        graph_window = tk.Toplevel(root)
        graph_window.title("Train Booking Statistics")
        graph_window.geometry("800x500")

        fig = plt.Figure(figsize=(8,5))
        ax = fig.add_subplot(111)

        ax.bar(trains, counts)

        ax.set_xlabel("Train Name")
        ax.set_ylabel("Number of Bookings")
        ax.set_title("Train Booking Statistics")

        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

        canvas = FigureCanvasTkAgg(
            fig,
            master=graph_window
        )

        canvas.draw()
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    tk.Button(
        tab6,
        text="Show Booking Graph",
        command=show_graph,
        bg="#1565C0",
        fg="white",
        font=("Helvetica",14,"bold"),
        width=25
    ).pack(pady=30)



    

## ADMIN DASHBOARD


if current_role == "admin":

    tab7 = tk.Frame(notebook, bg="#FFF3E0")
    notebook.add(tab7, text="👨‍💼 Admin Dashboard")

    tk.Label(
        tab7,
        text="ADMIN CONTROL PANEL",
        font=("Helvetica",20,"bold"),
        bg="#FFF3E0",
        fg="red"
    ).pack(pady=15)

    
    # VIEW ALL BOOKINGS
    

    def view_all_bookings():

        win = tk.Toplevel(root)
        win.title("All Bookings")
        win.geometry("1100x500")

        tv = ttk.Treeview(
            win,
            columns=("ID","Passenger","Train","Date","Class","Seat","Fare"),
            show="headings"
        )

        for col in ("ID","Passenger","Train","Date","Class","Seat","Fare"):
            tv.heading(col, text=col)
            tv.column(col, width=130)

        tv.pack(fill="both", expand=True)

        cursor.execute("""
            SELECT
                b.booking_id,
                p.name,
                t.train_name,
                b.journey_date,
                b.travel_class,
                b.seat_number,
                b.total_fare
            FROM bookings b
            JOIN passengers p
            ON b.passenger_id = p.passenger_id
            JOIN trains t
            ON b.train_id = t.train_id
        """)

        for row in cursor.fetchall():
            tv.insert("", tk.END, values=row)

    tk.Button(
        tab7,
        text="View All Bookings",
        command=view_all_bookings,
        bg="blue",
        fg="white",
        font=("Verdana",12,"bold"),
        width=25
    ).pack(pady=10)

    
    # CANCEL ANY BOOKING
    

    tk.Label(
        tab7,
        text="Enter Booking ID To Cancel",
        bg="#FFF3E0",
        font=("Verdana",12,"bold")
    ).pack(pady=10)

    admin_cancel_entry = tk.Entry(
        tab7,
        width=25,
        font=("Verdana",12)
    )
    admin_cancel_entry.pack()

    def admin_cancel_booking():

        booking_id = admin_cancel_entry.get().strip()

        if booking_id == "":
            messagebox.showerror(
                "Error",
                "Enter Booking ID"
            )
            return

        cursor.execute("""
            SELECT passenger_id
            FROM bookings
            WHERE booking_id=%s
        """, (booking_id,))

        row = cursor.fetchone()

        if row is None:
            messagebox.showerror(
                "Error",
                "Booking Not Found"
            )
            return

        passenger_id = row[0]

        cursor.execute(
            "DELETE FROM bookings WHERE booking_id=%s",
            (booking_id,)
        )

        cursor.execute(
            "DELETE FROM passengers WHERE passenger_id=%s",
            (passenger_id,)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            f"Booking ID {booking_id} Cancelled"
        )

        admin_cancel_entry.delete(0, tk.END)

    tk.Button(
        tab7,
        text="Cancel Any Booking",
        command=admin_cancel_booking,
        bg="red",
        fg="white",
        font=("Verdana",12,"bold"),
        width=25
    ).pack(pady=15)

    





