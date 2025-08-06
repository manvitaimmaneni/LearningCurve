
import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
import os
from tkinter import Tk, Toplevel, Button, Label, Entry, OptionMenu, StringVar, messagebox

class AddContentForm:
    def _init_(self, parent):
        self.parent = parent
        self.add_content_window = Toplevel(parent)
        self.add_content_window.title("Add Content")
        self.add_content_window.geometry("600x400+400+200")
        self.add_content_window.configure(bg="black")
        self.add_content_window.resizable(False, False)
        self.setup_ui()

    def setup_ui(self):
        padx_value = 20
        pady_value = 10

        # Label and Entry field for year
        year_label = Label(self.add_content_window, text="Year:", bg="white")
        year_label.grid(row=0, column=0, padx=padx_value, pady=pady_value, sticky="w")
        year_options = ["1st", "2nd", "3rd", "4th"]
        self.year_var = StringVar(self.add_content_window)
        self.year_var.set(year_options[0])
        year_dropdown = OptionMenu(self.add_content_window, self.year_var, *year_options)
        year_dropdown.grid(row=0, column=1, padx=padx_value, pady=pady_value, sticky="w")

        # Entry field for subject name
        self.subject_label = Label(self.add_content_window, text="Subject Name:", bg="white")
        self.subject_label.grid(row=1, column=0, padx=padx_value, pady=pady_value, sticky="w")
        self.subject_entry = Entry(self.add_content_window, bg="white")
        self.subject_entry.grid(row=1, column=1, padx=padx_value, pady=pady_value, sticky="w")

        # Entry field for topic name
        self.topic_label = Label(self.add_content_window, text="Topic Name:", bg="white")
        self.topic_label.grid(row=2, column=0, padx=padx_value, pady=pady_value, sticky="w")
        self.topic_entry = Entry(self.add_content_window, bg="white")
        self.topic_entry.grid(row=2, column=1, padx=padx_value, pady=pady_value, sticky="w")

        # Button to upload source file
        upload_button = Button(self.add_content_window, text="Upload Source", bg='#82447A', fg='white', border=0, command=self.upload_file)
        upload_button.grid(row=3, column=0, columnspan=2, padx=padx_value, pady=pady_value, sticky="we")

        # Label to display uploaded file name
        self.source_label = Label(self.add_content_window, text="No file selected", bg="white")
        self.source_label.grid(row=4, column=0, columnspan=2, padx=padx_value, pady=pady_value, sticky="we")

        # Button to add content
        add_button = Button(self.add_content_window, text="Add", bg='#82447A', fg='white', border=0, command=self.add_content)
        add_button.grid(row=5, column=0, columnspan=2, padx=padx_value, pady=pady_value, sticky="we")

    def upload_file(self):
        self.add_content_window.withdraw()  # Withdraw the add content window temporarily
        file_path = filedialog.askopenfilename(initialdir=os.getcwd(), title="Select File",
                                                filetypes=(("PDF files", ".pdf"), ("Word files", ".docx"), ("Image files", ".jpg;.jpeg;.png"), ("All files", ".*")))
        self.add_content_window.deiconify()  # Bring back the add content window after file dialog closes
        if file_path:
            self.source_label.config(text=file_path)

    def add_content(self):
        year = self.year_var.get()
        subject = self.subject_entry.get()
        topic = self.topic_entry.get()
        source = self.source_label.cget("text")

        if year and subject and topic and source != "No file selected":
            try:
                # Connect to the database
                db = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="password08",
                    database="LearningCurve"
                )

                # Create a cursor object to execute SQL queries
                cursor = db.cursor()

                # Define the SQL query to insert data into the table
                insert_query = "INSERT INTO content (SubjectName, TopicName, Year, Source) VALUES (%s, %s, %s, %s)"

                # Specify the values to be inserted into the table
                content_data = (subject, topic, year, source)

                # Execute the SQL query
                cursor.execute(insert_query, content_data)

                # Commit the transaction
                db.commit()

                # Close the cursor and database connection
                cursor.close()
                db.close()

                # Show success message
                messagebox.showinfo("Success", "Content added successfully!")
            except mysql.connector.Error as error:
                # Show error message
                messagebox.showerror("Error", f"Failed to add content: {error}")
        else:
            messagebox.showerror("Error", "Please fill all fields and upload a file.")

if __name__ == "__main__":
    root = Tk()
    add_content_form = AddContentForm(root)
    root.mainloop()