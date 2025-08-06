# add_event_form.py

from tkinter import *
from tkinter import messagebox

class AddEventForm:
    def __init__(self, parent):
        self.parent = parent
        self.add_event_window = Toplevel(parent)
        self.add_event_window.title("Add Event")
        self.add_event_window.configure(bg="black")
        self.add_event_window.resizable(False, False)
        self.setup_ui()
        self.center_window()

    def center_window(self):
        window_width = 600
        window_height = 400
        screen_width = self.add_event_window.winfo_screenwidth()
        screen_height = self.add_event_window.winfo_screenheight()
        x_coordinate = (screen_width - window_width) // 2
        y_coordinate = (screen_height - window_height) // 2
        self.add_event_window.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    def setup_ui(self):
        padx_value = 20
        pady_value = 10

        # Entry fields for event details
        event_name_label = Label(self.add_event_window, text="Event Name:", bg="white")
        event_name_label.grid(row=0, column=0, padx=padx_value, pady=pady_value, sticky="we")
        event_name_entry = Entry(self.add_event_window, bg="white")
        event_name_entry.grid(row=0, column=1, padx=padx_value, pady=pady_value, sticky="we")

        club_name_label = Label(self.add_event_window, text="Club Name:", bg="white")
        club_name_label.grid(row=1, column=0, padx=padx_value, pady=pady_value, sticky="we")
        club_name_entry = Entry(self.add_event_window, bg="white")
        club_name_entry.grid(row=1, column=1, padx=padx_value, pady=pady_value, sticky="we")

        date_label = Label(self.add_event_window, text="Date:", bg="white")
        date_label.grid(row=2, column=0, padx=padx_value, pady=pady_value, sticky="we")
        date_entry = Entry(self.add_event_window, bg="white")
        date_entry.grid(row=2, column=1, padx=padx_value, pady=pady_value, sticky="we")

        time_label = Label(self.add_event_window, text="Time:", bg="white")
        time_label.grid(row=3, column=0, padx=padx_value, pady=pady_value, sticky="we")
        time_entry = Entry(self.add_event_window, bg="white")
        time_entry.grid(row=3, column=1, padx=padx_value, pady=pady_value, sticky="we")

        venue_label = Label(self.add_event_window, text="Venue:", bg="white")
        venue_label.grid(row=4, column=0, padx=padx_value, pady=pady_value, sticky="we")
        venue_entry = Entry(self.add_event_window, bg="white")
        venue_entry.grid(row=4, column=1, padx=padx_value, pady=pady_value, sticky="we")

        # Function to handle adding events
        def add_event():
            event_name = event_name_entry.get()
            club_name = club_name_entry.get()
            date = date_entry.get()
            time = time_entry.get()
            venue = venue_entry.get()

            if event_name and club_name and date and time and venue:
                # Print or save the event details, you can implement saving to a file or database
                print(f"Event Name: {event_name}, Club Name: {club_name}, Date: {date}, Time: {time}, Venue: {venue}")
                messagebox.showinfo("Success", "Event added successfully!")
            else:
                messagebox.showerror("Error", "Please fill all fields.")

        # Button to add event
        add_button = Button(self.add_event_window, text="Add", bg='#82447A', fg='white', border=0, command=add_event)
        add_button.grid(row=5, column=0, columnspan=2, padx=padx_value, pady=pady_value, sticky="we")