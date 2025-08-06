from tkinter import *
from tkinter import messagebox, filedialog
import re
import os
import mysql.connector

fonts = ('Courier', 25, 'bold')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Chatu@123",
    database="Prjt"
)


mycursor = mydb.cursor()

def destroy_all():
    for widget in root.winfo_children():
        widget.destroy()

class SignUpPage:
    def __init__(self, root):
        self.root = root
        self.root.title('SignUp')
        self.root.geometry('1000x550+200+75')

        self.root.configure(bg='black')
        self.root.resizable(True, True)
        self.frame = Frame(self.root, width=400, height=400, bg='white')
        self.frame.place(x=500, y=50)

        self.img = PhotoImage(file='login.png')
        self.label_image = Label(self.root, image=self.img, border=0, bg='white')
        self.label_image.place(x=10, y=10)

        '''self.frame = Frame(self.root, width=400, height=400, bg='white')
        self.frame.place(x=500, y=50)'''

        heading = Label(self.frame, text='Sign up', fg='#82447A', bg='white', font=('Microsoft Yahei UI Light', 23, 'bold'))
        heading.place(x=100, y=5)

        def on_enter(e):
            self.user.delete(0, 'end')
        def on_leave(e):
            if self.user.get() == '':
                self.user.insert(0, 'Username')

        self.user = Entry(self.frame, width=25, fg='black', border=0, bg='white', font=('Microsoft Yahei UI Light', 11))
        self.user.place(x=30, y=80)
        self.user.insert(0, 'Username')
        self.user.bind("<FocusIn>", on_enter)
        self.user.bind("<FocusOut>", on_leave)

        def on_enter(e):
            self.code.delete(0, 'end')
            self.code.config(show='•')
        def on_leave(e):
            if self.code.get() == '':
                self.code.insert(0, 'Password')
                self.code.config(show='')

        self.code = Entry(self.frame, width=25, fg='black', border=0, bg='white', font=('Microsoft Yahei UI Light', 11))
        self.code.place(x=30, y=150)
        self.code.insert(0, 'Password')
        self.code.bind("<FocusIn>", on_enter)
        self.code.bind("<FocusOut>", on_leave)

        def on_enter(e):
            self.confirm_code.delete(0, 'end')
            self.confirm_code.config(show='•')
        def on_leave(e):
            if self.confirm_code.get() == '':
                self.confirm_code.insert(0, 'Confirm Password')
                self.confirm_code.config(show='')

        self.confirm_code = Entry(self.frame, width=25, fg='black', border=0, bg='white', font=('Microsoft Yahei UI Light', 11))
        self.confirm_code.place(x=30, y=220)
        self.confirm_code.insert(0, 'Confirm Password')
        self.confirm_code.bind("<FocusIn>", on_enter)
        self.confirm_code.bind("<FocusOut>", on_leave)

        Button(self.frame, width=39, pady=7, text='Sign up', bg='#82447A', fg='white', border=0, command=self.signup).place(x=35, y=280)
        label = Label(self.frame, text='Already have an account', fg='black', bg='white', font=('Microsoft Yahei UI Light', 9))
        label.place(x=60, y=340)

        signin = Button(self.frame, width=6, text='Sign in', border=0, bg='white', cursor='hand2', fg='#82447A', command=self.open_sign_in_page)
        signin.place(x=200, y=340)

    def signup(self):
        username = self.user.get()
        password = self.code.get()
        confirm = self.confirm_code.get()
        match1 = re.search(r'[0-9][0-9]\w', username)

        if match1 and match1.start() == 0 and len(username) == 10 and len(password) >= 8 and password == confirm:
            mycursor = mydb.cursor()
            sql = "INSERT INTO proj_member (roll, name) VALUES (%s, %s)"
            val = (username, password)
            mycursor.execute(sql, val)
            mydb.commit()
            messagebox.showinfo('Signup', 'Successfully Sign Up')
        else:
            messagebox.showerror('Invalid', 'Invalid Username or Password')

    def open_sign_in_page(self):
        self.root.destroy()
        SignInPage()

class SignInPage:
    def __init__(self):
        self.root = Tk()
        self.root.title('Login')
        self.root.geometry('1000x550+200+75')
        self.root.configure(bg="black")
        self.root.resizable(False, False)

        self.img = PhotoImage(file='login.png')
        self.label_image = Label(self.root, image=self.img, bg='black')
        self.label_image.place(x=10, y=10)

        self.frame = Frame(self.root, width=350, height=350, bg="white")
        self.frame.place(x=480, y=70)

        heading = Label(self.frame, text='Sign-in', fg='purple', bg='white', font=("Microsoft YaHei UI Light", 21))
        heading.place(x=100, y=5)

        def on_enter(e):
            self.user.delete(0, 'end')
        def on_leave(e):
            if self.user.get() == '':
                self.user.insert(0, 'Password')

        self.user = Entry(self.frame, width=25, fg='black', border=0, bg="white", font=("Microsoft YaHei UI Light", 11))
        self.user.place(x=30, y=80)
        self.user.insert(0, 'Username')
        self.user.bind("<FocusIn>", on_enter)
        self.user.bind("<FocusOut>", on_leave)

        def on_enter(e):
            self.code.delete(0, 'end')
            self.code.config(show='•')
        def on_leave(e):
            if self.code.get() == '':
                self.code.insert(0, 'Password')
                self.code.config(show='')

        self.code = Entry(self.frame, width=25, fg='black', border=0, bg="white", font=("Microsoft YaHei UI Light", 11))
        self.code.place(x=30, y=150) 
        self.code.insert(0, 'Password')
        self.code.bind("<FocusIn>", on_enter)
        self.code.bind("<FocusOut>", on_leave)

        Button(self.frame, width=39, pady=7, text='Sign in', bg='#82447A', border=0, command=self.signin).place(x=35, y=204)

        label = Label(self.frame, text="Don't have an account?", fg='black', bg='white', font=('Microsoft YaHei UI Light', 9))
        label.place(x=75, y=270)

        sign_up = Button(self.frame, width=6, text='Sign up', border=0, bg='white', cursor='hand2', fg='#82447A', command=self.open_sign_up_page)
        sign_up.place(x=215, y=270)

    def signin(self):
        username = self.user.get()
        password = self.code.get()
        match1 = re.search(r'[0-9][0-9]\w', username)

        if match1 and match1.start() == 0 and len(username) == 10 and len(password) >= 8:
            sql = "SELECT * FROM proj_member WHERE roll = %s AND name = %s"
            val = (username, password)
            mycursor.execute(sql, val)
            result = mycursor.fetchone()

            if result:
                # Successful login
                self.root.destroy()
                HomePage().run()
            else:
                # Incorrect username or password
                messagebox.showerror("Invalid", "Invalid username or password")
        elif len(username) != 10 or len(password) < 8:
            messagebox.showerror("Invalid", "Invalid username or password")
        elif len(username) != 10:
            messagebox.showerror("Invalid", "Invalid username")
        elif len(username) != 10 or len(password) < 8:
            messagebox.showerror("Invalid", "Invalid username or password")
        elif len(username) != 10:
            messagebox.showerror("Invalid", "Invalid username")

    def open_sign_up_page(self):
        self.root.destroy()
        SignUpPage(root)

class HomePage:
    def __init__(self):
        self.home = Tk()
        self.home.title('HOME PAGE')
        self.home.geometry('1000x550+200+75')
        self.home.configure(bg="black")
        self.home.resizable(False, False)

        self.back_button = Button(self.home, text="Back", bg='#82447A', fg='white', border=0, command=self.go_back)
        self.back_button.place(x=10,y=10)

        self.image_frame = Frame(self.home, bg='black')
        self.image_frame.pack()

        
        self.img_cse = PhotoImage(file='CSE.png')
        self.img_it = PhotoImage(file='IT.png')
        self.img_ai = PhotoImage(file='AI.png')
        self.img_ece = PhotoImage(file='ECE.png')
        self.img_eee = PhotoImage(file='EEE.png')
        self.img_ce = PhotoImage(file='CE.png')
        self.img_me = PhotoImage(file='ME.png')

        self.label_cse = Label(self.image_frame, image=self.img_cse, bg='black')
        self.label_it = Label(self.image_frame, image=self.img_it, bg='black')
        self.label_ai = Label(self.image_frame, image=self.img_ai, bg='black')
        self.label_ece = Label(self.image_frame, image=self.img_ece, bg='black')
        self.label_eee = Label(self.image_frame, image=self.img_eee, bg='black')
        self.label_ce = Label(self.image_frame, image=self.img_ce, bg='black')
        self.label_me = Label(self.image_frame, image=self.img_me, bg='black')

        self.label_cse.grid(row=0, column=0, padx=15, pady=15)
        self.label_it.grid(row=0, column=1, padx=15, pady=15)
        self.label_ai.grid(row=0, column=2, padx=15, pady=15)
        self.label_ece.grid(row=1, column=0, padx=15, pady=15)
        self.label_eee.grid(row=1, column=1, padx=15, pady=15)
        self.label_ce.grid(row=1, column=2, padx=15, pady=15)
        self.label_me.grid(row=2, column=1, padx=15, pady=15)

        self.label_cse.bind("<Button-1>", lambda event, branch_name="CSE": self.open_topics_page(branch_name))
        self.label_it.bind("<Button-1>", lambda event, branch_name="IT": self.open_topics_page(branch_name))
        self.label_ai.bind("<Button-1>", lambda event, branch_name="AI": self.open_topics_page(branch_name))
        self.label_ece.bind("<Button-1>", lambda event, branch_name="ECE": self.open_topics_page(branch_name))
        self.label_eee.bind("<Button-1>", lambda event, branch_name="EEE": self.open_topics_page(branch_name))
        self.label_ce.bind("<Button-1>", lambda event, branch_name="CE": self.open_topics_page(branch_name))
        self.label_me.bind("<Button-1>", lambda event, branch_name="ME": self.open_topics_page(branch_name))

        def change_cursor(event):
            event.widget.config(cursor="hand2")

        def reset_cursor(event):
            event.widget.config(cursor="")

        self.label_cse.bind("<Enter>", change_cursor)
        self.label_it.bind("<Enter>", change_cursor)
        self.label_ai.bind("<Enter>", change_cursor)
        self.label_ece.bind("<Enter>", change_cursor)
        self.label_eee.bind("<Enter>", change_cursor)
        self.label_ce.bind("<Enter>", change_cursor)
        self.label_me.bind("<Enter>", change_cursor)

        self.label_cse.bind("<Leave>", reset_cursor)
        self.label_it.bind("<Leave>", reset_cursor)
        self.label_ai.bind("<Leave>", reset_cursor)
        self.label_ece.bind("<Leave>", reset_cursor)
        self.label_eee.bind("<Leave>", reset_cursor)
        self.label_ce.bind("<Leave>", reset_cursor)
        self.label_me.bind("<Leave>", reset_cursor)

    def open_topics_page(self, branch_name):
        def open_subtopics_page(subtopic_name):
            subtopics_window = Toplevel(self.home)
            subtopics_window.title(subtopic_name)
            subtopics_window.geometry('1000x550+200+75')
            subtopics_window.configure(bg="black")
            subtopics_window.resizable(False, False)

            label = Label(subtopics_window, text=f"{subtopic_name} Page.", font=fonts)
            label.pack()

            self.back_button = Button(subtopics_window, text="Back", bg='#82447A', fg='white', border=0, command=subtopics_window.destroy)
            self.back_button.pack()
            self.back_button.place(x=10, y=10)

        topics_window = Toplevel(self.home)
        topics_window.title(branch_name)
        topics_window.geometry('1000x550+200+75')
        topics_window.configure(bg="black")
        topics_window.resizable(False, False)

        label = Label(topics_window, text=f"{branch_name} Topics Page.", font=fonts)
        label.pack()

        subtopics = ["Education", "Events", "Connect sessions", "Guidance"]
        for i, subtopic in enumerate(subtopics):
            if subtopic == "Education":  # Only bind the "Education" button
                button = Button(topics_window, text=subtopic, font=fonts, bg="#82447A", fg="white",
                        command=lambda subtopic=subtopic: self.open_education_page(subtopic))
                button.pack(pady=20)
            elif subtopic == "Events":  # Only bind the "Events" button
                button = Button(topics_window, text=subtopic, font=fonts, bg="#82447A", fg="white",
                                command=lambda subtopic=subtopic: self.open_events_page(subtopic))
                button.pack(pady=20)
            else:
                button = Button(topics_window, text=subtopic, font=fonts, bg="#82447A", fg="white",
                                command=lambda subtopic=subtopic: open_subtopics_page(subtopic))
                button.pack(pady=20)

        self.back_button = Button(topics_window, text="Back", bg='#82447A', fg='white', border=0, command=topics_window.destroy)
        self.back_button.pack()
        self.back_button.place(x=10, y=10)

    def open_education_page(self, subtopic_name):
        education_window = Toplevel(self.home)
        education_window.title(subtopic_name)
        education_window.geometry('1000x550+200+75')
        education_window.configure(bg="black")
        education_window.resizable(False, False)

        # Add a search bar
        search_frame = Frame(education_window, bg="black")
        search_frame.pack(pady=10)

        search_label = Label(search_frame, text="Search Content:", bg="black", fg="white", font=("Arial", 12))
        search_label.grid(row=0, column=0, padx=10, pady=5)

        search_entry = Entry(search_frame, bg="white", fg="black", font=("Arial", 12))
        search_entry.grid(row=0, column=1, padx=10, pady=5)

        search_button = Button(search_frame, text="Search", bg='#82447A', fg='white', border=0)
        search_button.grid(row=0, column=2, padx=10, pady=5)

        # Add contents
        contents_frame = Frame(education_window, bg="black")
        contents_frame.pack(pady=10)

        content_label = Label(contents_frame, text="Contents:", bg="black", fg="white", font=("Arial", 12, "bold"))
        content_label.grid(row=0, column=0, padx=10, pady=5)

        content_headers = ["Sno", "Subject Name", "Topic Name", "Year", "Source"]
        for i, header in enumerate(content_headers):
            header_label = Label(contents_frame, text=header, bg="black", fg="white", font=("Arial", 10, "bold"))
            header_label.grid(row=1, column=i, padx=10, pady=5)

        # Assuming the content details are fetched from a database or file
        # Sample content details, you should replace this with actual data
        sample_contents = [
            {"Sno": 1, "Subject Name": "Mathematics", "Topic Name": "Algebra", "Year": "1st", "Source": "algebra.pdf"},
            {"Sno": 2, "Subject Name": "Physics", "Topic Name": "Mechanics", "Year": "2nd", "Source": "mechanics.docx"},
            {"Sno": 3, "Subject Name": "Chemistry", "Topic Name": "Organic Chemistry", "Year": "3rd", "Source": "organic_chemistry.jpg"},
            {"Sno": 4, "Subject Name": "Computer Science", "Topic Name": "Data Structures", "Year": "4th", "Source": "data_structures.pdf"},
        ]

        for i, content in enumerate(sample_contents, start=2):
            for j, (key, value) in enumerate(content.items()):
                content_label = Label(contents_frame, text=value, bg="black", fg="white", font=("Arial", 10))
                content_label.grid(row=i, column=j, padx=10, pady=5)

        # Add content button
        add_content_button = Button(education_window, text="Add Content", bg='#82447A', fg='white', border=0, command=self.add_content_form)
        add_content_button.pack(pady=10)

        self.back_button = Button(education_window, text="Back", bg='#82447A', fg='white', border=0, command=education_window.destroy)
        self.back_button.pack()
        self.back_button.place(x=10, y=10)

    def open_events_page(self, subtopic_name):
        events_window = Toplevel(self.home)
        events_window.title(subtopic_name)
        events_window.geometry('1000x550+200+75')
        events_window.configure(bg="black")
        events_window.resizable(False, False)

        # Add a search bar
        search_frame = Frame(events_window, bg="black")
        search_frame.pack(pady=10)

        search_label = Label(search_frame, text="Search Events:", bg="black", fg="white", font=("Arial", 12))
        search_label.grid(row=0, column=0, padx=10, pady=5)

        search_entry = Entry(search_frame, bg="white", fg="black", font=("Arial", 12))
        search_entry.grid(row=0, column=1, padx=10, pady=5)

        search_button = Button(search_frame, text="Search", bg='#82447A', fg='white', border=0)
        search_button.grid(row=0, column=2, padx=10, pady=5)

        # Add events
        events_frame = Frame(events_window, bg="black")
        events_frame.pack(pady=10)

        events_label = Label(events_frame, text="Upcoming Events:", bg="black", fg="white", font=("Arial", 12, "bold"))
        events_label.grid(row=0, column=0, padx=10, pady=5)

        event_headers = ["Event Name", "Club Name", "Date", "Time", "Venue"]
        for i, header in enumerate(event_headers):
            header_label = Label(events_frame, text=header, bg="black", fg="white", font=("Arial", 10, "bold"))
            header_label.grid(row=1, column=i, padx=10, pady=5)

        # Assuming the event details are fetched from a database or file
        # Sample event details, you should replace this with actual data
        sample_events = [
            {"Event Name": "Tech Fest", "Club Name": "Computer Society", "Date": "2024-03-15", "Time": "10:00 AM", "Venue": "Auditorium"},
            {"Event Name": "Coding Competition", "Club Name": "Programming Club", "Date": "2024-03-20", "Time": "02:00 PM", "Venue": "Lab 101"},
            {"Event Name": "Workshop on AI", "Club Name": "AI Club", "Date": "2024-03-25", "Time": "03:00 PM", "Venue": "Seminar Hall"},
        ]

        for i, event in enumerate(sample_events, start=2):
            for j, (key, value) in enumerate(event.items()):
                event_label = Label(events_frame, text=value, bg="black", fg="white", font=("Arial", 10))
                event_label.grid(row=i, column=j, padx=10, pady=5)

        # Add event button
        add_event_button = Button(events_window, text="Add Event", bg='#82447A', fg='white', border=0, command=self.add_event_form)
        add_event_button.pack(pady=10)

        self.back_button = Button(events_window, text="Back", bg='#82447A', fg='white', border=0, command=events_window.destroy)
        self.back_button.pack()
        self.back_button.place(x=10, y=10)

    def add_content_form(self):
        # Implement your logic to add content here
        add_content_form = AddContentForm(self.home)

    def add_event_form(self):
        # Implement your logic to add event here
        add_event_form = AddEventForm(self.home)

    def go_back(self):
        self.home.destroy()
        SignInPage()

    def run(self):
        self.home.mainloop()

class AddContentForm:
    def __init__(self, parent):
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
            print(f"Year: {year}, Subject: {subject}, Topic: {topic}, Source: {source}")
            messagebox.showinfo("Success", "Content added successfully!")
        else:
            messagebox.showerror("Error", "Please fill all fields and upload a file.")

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
      
        

root = Tk()
SignUpPage(root)
root.mainloop()