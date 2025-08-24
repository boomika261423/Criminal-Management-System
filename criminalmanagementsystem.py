import pandas as pd
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter.filedialog import asksaveasfilename
from PIL import Image, ImageTk
from tkcalendar import DateEntry
import os
from cryptography.fernet import Fernet
import hashlib
import logging


# Configure logging
logging.basicConfig(
    filename="access_logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.geometry("400x250")

        self.username_var = StringVar()
        self.password_var = StringVar()

        Label(root, text="Username:", font=("Arial", 12)).pack(pady=10)
        self.username_entry = Entry(root, textvariable=self.username_var)
        self.username_entry.pack(pady=5)

        Label(root, text="Password:", font=("Arial", 12)).pack(pady=10)
        self.password_entry = Entry(root, textvariable=self.password_var, show="*")
        self.password_entry.pack(pady=5)

        Button(root, text="Login", command=self.authenticate, font=("Arial", 12)).pack(pady=20)

    def authenticate(self):
        username = self.username_var.get()
        password = self.password_var.get()

        # Hash the entered password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        # Hardcoded credentials (replace with secure storage or database lookup)
        admin_username = "admin"
        admin_password = hashlib.sha256("admin123".encode()).hexdigest()

        if username == admin_username and hashed_password == admin_password:
            messagebox.showinfo("Success", "Login successful!")
            logging.info("Login successful for user: %s", username)
            self.root.destroy()  # Close login window
            main_window = Tk()
            Criminal(main_window)
        else:
            logging.warning("Login attempt failed for user: %s", username)
            messagebox.showerror("Error", "Invalid username or password!")





class Criminal:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1530x790+0+0')
        self.root.title('CRIMINAL MANAGEMENT SYSTEM')

        # Variables for the criminal information
        self.var_case_id = StringVar()
        self.var_criminal_no = StringVar()
        self.var_name = StringVar()
        self.var_nickname = StringVar()
        self.var_arrest_date = StringVar()
        self.var_date_of_crime = StringVar()
        self.var_address = StringVar()
        self.var_age = StringVar()
        self.var_occupation = StringVar()
        self.var_birthMark = StringVar()
        self.var_crime_type = StringVar()
        self.var_father_name = StringVar()
        self.var_gender = StringVar()
        self.var_wanted = StringVar()

        # Variables for search
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()
        self.criminal_data = []
          #title
        lbl_title = Label(self.root, text='CRIMINAL MANAGEMENT SYSTEM SOFTWARE', 
                          font=('times new roman', 40, 'bold'), bg='black', fg='gold')
        lbl_title.pack(side=TOP, pady=20)
          #mainframe
        Main_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        Main_frame.place(x=10, y=100, width=1500, height=560)
          #upperframe
        upper_frame = LabelFrame(Main_frame, bd=2, relief=RIDGE, text='Criminal Information', 
                                 font=('times new roman', 11, 'bold'), fg='red', bg='white')
        upper_frame.place(x=10, y=0, width=1480, height=270)
        
        # Load and resize image
        img_path = "C:\\Users\\Admin\\Downloads\\logo.png"  
        img = Image.open(img_path)
        img = img.resize((250, 250), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)  
        img_label = Label(upper_frame, image=self.photoimg, bg="white")
        img_label.place(x=1000, y=-10, width=250, height=250)
         #labels and entities
        labels_entries = [
            ("CaseID:", self.var_case_id, 0, 0),
            ("Criminal NO:", self.var_criminal_no, 0, 2),
            ("Criminal Name:", self.var_name, 1, 0),
            ("NickName:", self.var_nickname, 1, 2),
            ("Arrest Date:", self.var_arrest_date, 2, 0),
            ("Date of Crime:", self.var_date_of_crime, 2, 2),
            ("Address:", self.var_address, 3, 0),
            ("Age:", self.var_age, 3, 2),
            ("Occupation:", self.var_occupation, 4, 0),
            ("Birth Mark:", self.var_birthMark, 4, 2),
            ("Crime Type:", self.var_crime_type, 0, 4),
            ("Father Name:", self.var_father_name, 1, 4),
            ("Gender:", None, 2, 4), 
            ("Most Wanted:", None, 3, 4), 
        ]

        for label_text, var, row, col in labels_entries:
            label = Label(upper_frame, text=label_text, font=('arial', 12, 'bold'), bg='white')
            label.grid(row=row, column=col, padx=2, sticky=W, pady=7)
            if label_text == "Arrest Date:":
                arrest_date_entry = DateEntry(upper_frame, textvariable=self.var_arrest_date, width=18, font=('arial', 11, 'bold'), date_pattern='yyyy-mm-dd')
                arrest_date_entry.grid(row=row, column=col + 1, padx=2, sticky=W, pady=7)
            elif label_text == "Date of Crime:":
                date_of_crime_entry = DateEntry(upper_frame, textvariable=self.var_date_of_crime, width=18, font=('arial', 11, 'bold'), date_pattern='yyyy-mm-dd')
                date_of_crime_entry.grid(row=row, column=col + 1, padx=2, sticky=W, pady=7)
            elif var is not None:
                entry = ttk.Entry(upper_frame, textvariable=var, width=22, font=('arial', 11, 'bold'))
                entry.grid(row=row, column=col + 1, padx=2, sticky=W, pady=7)
            #validate    
                if label_text in ["Criminal Name:", "NickName:", "Occupation:", "Birth Mark:", "Father Name:", "Crime Type:"]:
                    entry.configure(validate="key")
                    entry['validatecommand'] = (entry.register(self.validate_letters), '%P')
                elif label_text in ["Criminal NO:", "CaseID:", "Age:"]:
                    entry.configure(validate="key")
                    entry['validatecommand'] = (entry.register(self.validate_numbers), '%P')
                elif label_text == "Address:":
                    entry.configure(validate="key")
                    entry['validatecommand'] = (entry.register(self.validate_address), '%P')
                    entry.grid(row=row, column=col+1, padx=2, sticky=W, pady=7)
        # Gender radio buttons
        radio_frame_gender = Frame(upper_frame, bd=2, relief=RIDGE, bg='white')
        radio_frame_gender.place(x=730, y=90, width=190, height=30)
        male = Radiobutton(radio_frame_gender, variable=self.var_gender, text='Male', value='male', font=("arial", 9, "bold"), bg='white')
        male.grid(row=0, column=0, padx=5, pady=2, sticky=W)
        female = Radiobutton(radio_frame_gender, variable=self.var_gender, text='Female', value='female', font=("arial", 9, "bold"), bg='white')
        female.grid(row=0, column=1, padx=5, pady=2, sticky=W)

        # Wanted radio buttons
        radio_frame_wanted = Frame(upper_frame, bd=2, relief=RIDGE, bg='white')
        radio_frame_wanted.place(x=730, y=130, width=190, height=30)
        yes = Radiobutton(radio_frame_wanted, variable=self.var_wanted, text='Yes', value='yes', font=("arial", 9, "bold"), bg='white')
        yes.grid(row=0, column=0, padx=5, pady=2, sticky=W)
        no = Radiobutton(radio_frame_wanted, variable=self.var_wanted, text='No', value='no', font=("arial", 9, "bold"), bg='white')
        no.grid(row=0, column=1, padx=5, pady=2, sticky=W)

        # Button frame
        button_frame = Frame(upper_frame, bd=2, relief=RIDGE, bg='white')   
        button_frame.place(x=5, y=200, width=750, height=45)

        btn_save = Button(button_frame, text="Record Saved", font=("arial", 13, "bold"), width=14, bg='blue', fg='white', command=self.add_data)
        btn_save.grid(row=0, column=0, padx=3, pady=5)

        btn_update = Button(button_frame, text="Update", font=("arial", 13, "bold"), width=14, bg='blue', fg='white', command=self.update_data)
        btn_update.grid(row=0, column=1, padx=3, pady=5)

        btn_delete = Button(button_frame, text="Delete", font=("arial", 13, "bold"), width=14, bg='blue', fg='white', command=self.delete_data)
        btn_delete.grid(row=0, column=2, padx=3, pady=5)

        btn_clear = Button(button_frame, text="Clear", font=("arial", 13, "bold"), width=14, bg='blue', fg='white', command=self.clear_data)
        btn_clear.grid(row=0, column=3, padx=3, pady=5)

        btn_export = Button(button_frame, text="Export to Excel", font=("arial", 13, "bold"), width=14, bg='green', fg='white', command=self.export_to_excel)
        btn_export.grid(row=0, column=4, padx=3, pady=5)
         #down_frame
        down_frame = LabelFrame(Main_frame, bd=2, relief=RIDGE, text='Criminal Information Table', 
                                font=('times new roman', 11, 'bold'), fg='red', bg='white')
        down_frame.place(x=10, y=280, width=1480, height=270)

        # Search Section
        search_frame = Frame(down_frame, bd=2, relief=RIDGE, bg='white')
        search_frame.place(x=0, y=0, width=1470, height=60)

        search_by_label = Label(search_frame, text='Search By:', font=('arial', 12, 'bold'), bg='red', fg='white')
        search_by_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        search_combo = ttk.Combobox(search_frame, textvariable=self.var_search_by, font=('arial', 12, 'bold'), width=18, state="readonly")
        search_combo['values'] = ('Select', 'CaseID', 'Criminal No')
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5, sticky=W)

        search_txt = ttk.Entry(search_frame, textvariable=self.var_search_txt, width=18, font=('arial', 11, 'bold'))
        search_txt.grid(row=0, column=2, padx=5, sticky=W)

        btn_search = Button(search_frame, text="Search", font=("arial", 13, "bold"), width=14, bg='blue', fg='white', command=self.search_data)
        btn_search.grid(row=0, column=3, padx=3, pady=5)

        btn_show_all = Button(search_frame, text="Show All", font=("arial", 13, "bold"), width=14, bg='blue', fg='white', command=self.fetch_data)
        btn_show_all.grid(row=0, column=4, padx=3, pady=5)

        table_frame = Frame(down_frame, bd=2, relief=RIDGE)
        table_frame.place(x=0, y=60, width=1470, height=170)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.criminal_table = ttk.Treeview(table_frame, column=('1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14'),
                                           xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.criminal_table.xview)
        scroll_y.config(command=self.criminal_table.yview)

        self.criminal_table.heading('1', text='Case ID')
        self.criminal_table.heading('2', text='Criminal No')
        self.criminal_table.heading('3', text='Criminal Name')
        self.criminal_table.heading('4', text='NickName')
        self.criminal_table.heading('5', text='Arrest Date')
        self.criminal_table.heading('6', text='Date of Crime')
        self.criminal_table.heading('7', text='Address')
        self.criminal_table.heading('8', text='Age')
        self.criminal_table.heading('9', text='Occupation')
        self.criminal_table.heading('10', text='Birth Mark')
        self.criminal_table.heading('11', text='Crime Type')
        self.criminal_table.heading('12', text='Father Name')
        self.criminal_table.heading('13', text='Gender')
        self.criminal_table.heading('14', text='Wanted')

        self.criminal_table['show'] = 'headings'
        for col in range(1, 15):
            self.criminal_table.column(str(col), width=100)
        self.criminal_table.pack(fill=BOTH, expand=1)
        self.criminal_table.bind("<ButtonRelease>", self.get_cursor)

    def validate_letters(self, value):
        return all(char.isalpha() or char.isspace() for char in value)

    def validate_numbers(self, value):
        return value.isdigit() if value else True

    def validate_address(self, value):
        return all(char.isalnum() or char.isspace() or char in [',','/', '.', '-'] for char in value)

    def add_data(self):
         data = {
            'case_id': self.var_case_id.get(),
            'criminal_no': self.var_criminal_no.get(),
            'name': self.var_name.get(),
            'nickname': self.var_nickname.get(),
            'arrest_date': self.var_arrest_date.get(),
            'date_of_crime': self.var_date_of_crime.get(),
            'address': self.var_address.get(),
            'age': self.var_age.get(),
            'occupation': self.var_occupation.get(),
            'birth_mark': self.var_birthMark.get(),
            'crime_type': self.var_crime_type.get(),
            'father_name': self.var_father_name.get(),
            'gender': self.var_gender.get(),
            'wanted': self.var_wanted.get(),
        }

         self.criminal_data.append(data)
         self.show_all_data()
         self.clear_data()


    def update_data(self):
        selected_item = self.criminal_table.selection()
        if selected_item:
            # Get selected item's index in the Treeview
            item_id = selected_item[0]
            selected_index = self.criminal_table.index(item_id)

            # Update the criminal data dictionary with the new values
            updated_data = {
                'case_id': self.var_case_id.get(),
                'criminal_no': self.var_criminal_no.get(),
                'name': self.var_name.get(),
                'nickname': self.var_nickname.get(),
                'arrest_date': self.var_arrest_date.get(),
                'date_of_crime': self.var_date_of_crime.get(),
                'address': self.var_address.get(),
                'age': self.var_age.get(),
                'occupation': self.var_occupation.get(),
                'birth_mark': self.var_birthMark.get(),
                'crime_type': self.var_crime_type.get(),
                'father_name': self.var_father_name.get(),
                'gender': self.var_gender.get(),
                'wanted': self.var_wanted.get(),
            }

            # Update the data list with the new information
            self.criminal_data[selected_index] = updated_data

            # Refresh the table to show updated data
            self.show_all_data()
            self.clear_data()
            messagebox.showinfo("Success", "Record updated successfully!")
        else:
            messagebox.showerror("Error", "Please select a record to update.")

    def delete_data(self):
        selected_item = self.criminal_table.selection()
        if selected_item:
            # Get selected item's index in the Treeview
            item_id = selected_item[0]
            selected_index = self.criminal_table.index(item_id)

            # Delete the entry from criminal_data
            del self.criminal_data[selected_index]

            # Refresh the table to show updated data
            self.show_all_data()
            self.clear_data()
            messagebox.showinfo("Success", "Record deleted successfully!")
        else:
            messagebox.showerror("Error", "Please select a record to delete.")

        

    
       

    
    def clear_data(self):
        self.var_case_id.set("")
        self.var_criminal_no.set("")
        self.var_name.set("")
        self.var_nickname.set("")
        self.var_arrest_date.set("")
        self.var_date_of_crime.set("")
        self.var_address.set("")
        self.var_age.set("")
        self.var_occupation.set("")
        self.var_birthMark.set("")
        self.var_crime_type.set("")
        self.var_father_name.set("")
        self.var_gender.set("")
        self.var_wanted.set("")
        self.var_search_by.set("Select")
        self.var_search_txt.set("")


    def fetch_data(self):
        # Implementation for fetching data
        pass
    def show_all_data(self):
        # Clear the table first
        for record in self.criminal_table.get_children():
            self.criminal_table.delete(record)

        # Populate the table with all data
        for record in self.criminal_data:
            self.criminal_table.insert("", END, values=tuple(record.values()))


    def get_cursor(self, event):
        cursor_row = self.criminal_table.focus()
        content = self.criminal_table.item(cursor_row)
        row = content['values']

        self.var_case_id.set(row[0])
        self.var_criminal_no.set(row[1])
        self.var_name.set(row[2])
        self.var_nickname.set(row[3])
        self.var_arrest_date.set(row[4])
        self.var_date_of_crime.set(row[5])
        self.var_address.set(row[6])
        self.var_age.set(row[7])
        self.var_occupation.set(row[8])
        self.var_birthMark.set(row[9])
        self.var_crime_type.set(row[10])
        self.var_father_name.set(row[11])
        self.var_gender.set(row[12])
        self.var_wanted.set(row[13])

        

    def export_to_excel(self):
        df = pd.DataFrame(self.criminal_data)
        file_path = asksaveasfilename(defaultextension='.xlsx', 
                                       filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")])
        if file_path:
            df.to_excel(file_path, index=False)
            messagebox.showinfo("Success", "Data exported successfully!")

    def search_data(self):
        search_by = self.var_search_by.get()
        search_text = self.var_search_txt.get()
        results = []
        
        if search_by == 'CaseID':
            results = [record for record in self.criminal_data if record['case_id'].lower() == search_text.lower()]
        elif search_by == 'Criminal NO':
            results = [record for record in self.criminal_data if record['criminal_no'].lower() == search_text.lower()]
        elif search_by == 'Criminal Name':
            results = [record for record in self.criminal_data if record['name'].lower() == search_text.lower()]

        # Clear existing records in the table
        for record in self.criminal_table.get_children():
            self.criminal_table.delete(record)

        if not results:
            messagebox.showinfo("Info", "No records found")
            self.show_all_data()  # Show all if no results
            return

        # Insert found records into the table
        for record in results:
            self.criminal_table.insert("", END, values=tuple(record.values()))

        # Automatically select the first found record if any
        if results:
            first_result = self.criminal_table.get_children()[0]
            self.criminal_table.selection_set(first_result) 
            self.criminal_table.focus(first_result)  
            self.get_cursor(None) 


if __name__ == "__main__":
    root = Tk()
    LoginSystem(root)
    obj = Criminal(root)
    root.mainloop()
