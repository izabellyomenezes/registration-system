import sqlite3
from tkinter import messagebox

class RegistrationSystem:
    def __init__(self):
        self.conn = sqlite3.connect('student.db')
        self.c = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.c.execute(
            '''CREATE TABLE IF NOT EXISTS student (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                gender TEXT NOT NULL,
                birth TEXT NOT NULL,
                address TEXT NOT NULL,
                course TEXT NOT NULL,
                picture TEXT NOT NULL)''')

    def register_student(self, student):
        self.c.execute('INSERT INTO student(name, email, phone, gender, birth, address, course, picture) VALUES(?, ?, ?, ?, ?, ?, ?, ?)', (student))
        self.conn.commit()

        messagebox.showinfo('Sucess', 'Sucess register!')

    def view_all_student(self):
        self.c.execute('SELECT * FROM student')
        data = self.c.fetchall()

        for i in data:
            print(f'ID: {i[0]} | Name: {i[1]} | Email: {i[2]} | phone: {i[3]} | gender: {i[4]} | birth: {i[5]} | address: {i[6]} | course:  {i[7]} | picture: {i[8]}')

    def search_student(self, id):
        self.c.execute('SELECT * FROM student WHERE id=?', (id,))
        data = self.c.fetchone()

        print(f'ID: {data[0]} | Name: {data[1]} | Emadatal: {data[2]} | phone: {data[3]} | gender: {data[4]} | bdatarth: {data[5]} | address: {data[6]} | course:  {data[7]} | picture: {data[8]}')

    def update_student(self, new_values):
        query = 'UPDATE student SET name=?, email=?, phone=?, gender=?, birth=?, address=?, course=?, picture=? WHERE id=?'
        self.c.execute(query, new_values)
        self.conn.commit()
        
        messagebox.showinfo('Sucess', f'Student id {new_values[8]} has been updated')

    def delete_student(self, id):
        self.c.execute('DELETE FROM student WHERE id=?', (id,))
        self.conn.commit()

        messagebox.showinfo('Sucess', f'Student id {id} has been | was deleted')

registration_system = RegistrationSystem()