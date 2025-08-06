from tkinter import Label, Button, Entry, messagebox, Tk, Frame, END
import mysql.connector

conn = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '1234',

)
cursor = conn.cursor()
cursor.execute('create database if not exists CSE')

cursor.execute('use CSE')




font_form = ('Garamond', 20,' bold')

class Home:

    def __init__(self, root) -> None:
        self.root = root
        self.frame = Frame(self.root, bg = 'white', width= 549, height= 349, bd = 2 , relief= 'ridge')
        self.frame.place(x = 0, y = 0)
        
        self.roll_lbl = Label(self.frame, text= 'ROLL NUMBER', bg = 'white', fg = 'steelblue', font= font_form, anchor='w').place(x = 20, y = 50)
        self.roll_entry = Entry(self.frame, font= font_form, width= 15)
        self.roll_entry.place(x = 270, y = 50)

        self.name_lbl = Label(self.frame, text= 'NAME', bg = 'white', fg = 'steelblue', font= font_form, anchor='w').place(x = 20, y = 150)
        self.name_entry = Entry(self.frame, font= font_form, width= 15)
        self.name_entry.place(x = 270, y = 150)

        self.phone_lbl = Label(self.frame, text= 'PHONE NUMBER', bg = 'white', fg = 'steelblue', font= font_form, anchor='w').place(x = 20, y = 250)
        self.phone_entry = Entry(self.frame, font= font_form, width= 15)
        self.phone_entry.place(x = 270, y = 250)

        self.submit_btn = Button(self.root, text= 'SUBMIT', font= font_form, bg=  'white', fg = 'steelblue', activebackground='steelblue',activeforeground='white', command = self.save_data)
        self.submit_btn.place(x= 210,y = 290)
    
    def save_data(self)-> None:
        self.roll = self.roll_entry.get()
        self.name =  self.name_entry.get()
        self.phone = self.phone_entry.get()

        self.query = f"insert into project_member values('{self.roll}','{self.name}',{self.phone})"
        cursor.execute(self.query)
        conn.commit()
        messagebox.showinfo('SAVED','DATA IS SAVED')

        self.frame.destroy()
        self.disp_data()

    def disp_data(self):
        self.root = root
        self.disp_frame = Frame(self.root, bg = 'white', width= 549, height= 349, bd = 2 , relief= 'ridge')
        self.disp_frame.place(x = 0, y = 0)

        cursor.execute('select * from project_member where roll = "A1" ')
        self.data = cursor.fetchall()
        self.data = [data[0] for data in self.data]
        print(self.data)

if __name__ == '__main__':
    root = Tk()
    root.title('DEMO')
    root.geometry('550x350+550+150')
    root.resizable(False,False)

    home = Home(root)

    root.mainloop()