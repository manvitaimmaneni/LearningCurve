import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
from add_content_form import AddContentForm
from add_event_form import AddEventForm
import os

class HomePage:
    def __init__(self):
        self.home = Tk()
        self.home.title('HOME PAGE')
        self.home.geometry('1000x550+200+75')
        self.home.configure(bg="black")
        self.home.resizable(False, False)

        # self.back_button = Button(self.home, text="Back", bg='#82447A', fg='white', border=0, command=self.go_back)
        # self.back_button.place(x=10,y=10)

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

    def run(self):
        self.home.mainloop()

if __name__ == "__main__":
    homepage = HomePage()
    homepage.run()