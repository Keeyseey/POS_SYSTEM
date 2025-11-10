from tkinter import*
from tkinter import ttk , messagebox 
import sqlite3

class employeeClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Self-Checkout and Inventory Assistance System for Retail Stores | Project by Fermilan & Ramos")
        self.root.config(bg="white")
        self.root.focus_force()

        #all variables
        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()

        self.var_emp_id=StringVar()
        self.var_gender=StringVar()
        self.var_contact=StringVar()
        self.var_name=StringVar()
        self.var_dob=StringVar()
        self.var_doj=StringVar()
        self.var_email=StringVar()
        self.var_pass=StringVar()
        self.var_utype=StringVar()
        self.var_salary=StringVar()


        #search_frame
        SearchFrame = LabelFrame(
            self.root,
            text="Search Employee",
            font=("Segoe UI", 13, "bold"),
            bd=2,
            relief=RIDGE,
            bg="white",
            fg="#1976d2",
            labelanchor="n"
        )
        SearchFrame.place(x=250, y=20, width=600, height=70)

        # options
        cmb_search = ttk.Combobox(
            SearchFrame,
            textvariable=self.var_searchby,
            values=("Select", "Email", "Name", "Contact"),
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        cmb_search.place(x=10, y=3, width=170, height=32)
        cmb_search.current(0)

        txt_search = Entry(
            SearchFrame,
            textvariable=self.var_searchtxt,
            font=("Segoe UI", 12),
            bg="#f5f7fa",
            fg="#222",
            relief=GROOVE,
            bd=2,
            highlightthickness=1,
            highlightbackground="#bdbdbd"
        )
        txt_search.place(x=190, y=3, width=180, height=32)

        btn_search = Button(
            SearchFrame,
            text="Search",
            command=self.search,
            font=("Segoe UI", 12, "bold"),
            bg="#19d2c9",
            fg="white",
            activebackground="#1bc015",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            relief=FLAT
        )
        btn_search.place(x=390, y=3, width=180, height=32)

        # title
        title = Label(
            self.root,
            text="Employee Details",
            font=("Segoe UI", 18, "bold"),
            bg="#1976d2",
            fg="white",
            bd=0,
            relief=FLAT
        )
        title.place(x=50, y=100, width=1000, height=40)

        # Common style options
        label_opts = {"font": ("Segoe UI", 12), "bg": "white", "fg": "#333"}
        entry_opts = {"font": ("Segoe UI", 12), "bg": "#f5f7fa", "fg": "#222", "relief": GROOVE, "bd": 2, "highlightthickness": 1, "highlightbackground": "#bdbdbd"}
        button_opts = {"font": ("Segoe UI", 12, "bold"), "bd": 0, "cursor": "hand2", "activebackground": "#1565c0"}

        # row1
        lbl_empid = Label(self.root, text="Emp ID", **label_opts)
        lbl_empid.place(x=50, y=150)
        lbl_gender = Label(self.root, text="Gender", **label_opts)
        lbl_gender.place(x=350, y=150)
        lbl_contact = Label(self.root, text="Contact", **label_opts)
        lbl_contact.place(x=750, y=150)

        txt_empid = Entry(self.root, textvariable=self.var_emp_id, **entry_opts)
        txt_empid.place(x=150, y=150, width=180, height=28)
        cmb_gender = ttk.Combobox(
            self.root,
            textvariable=self.var_gender,
            values=("Select", "Male", "Female", "Other"),
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        cmb_gender.place(x=500, y=150, width=180, height=28)
        cmb_gender.current(0)
        txt_contact = Entry(self.root, textvariable=self.var_contact, **entry_opts)
        txt_contact.place(x=850, y=150, width=180, height=28)

        # row2
        lbl_name = Label(self.root, text="Name", **label_opts)
        lbl_name.place(x=50, y=190)
        lbl_dob = Label(self.root, text="D.O.B", **label_opts)
        lbl_dob.place(x=350, y=190)
        lbl_doj = Label(self.root, text="D.O.J", **label_opts)
        lbl_doj.place(x=750, y=190)

        txt_name = Entry(self.root, textvariable=self.var_name, **entry_opts)
        txt_name.place(x=150, y=190, width=180, height=28)
        txt_dob = Entry(self.root, textvariable=self.var_dob, **entry_opts)
        txt_dob.place(x=500, y=190, width=180, height=28)
        txt_doj = Entry(self.root, textvariable=self.var_doj, **entry_opts)
        txt_doj.place(x=850, y=190, width=180, height=28)

        # row3
        lbl_email = Label(self.root, text="Email", **label_opts)
        lbl_email.place(x=50, y=230)
        lbl_pass = Label(self.root, text="Password", **label_opts)
        lbl_pass.place(x=350, y=230)
        lbl_utype = Label(self.root, text="User Type", **label_opts)
        lbl_utype.place(x=750, y=230)

        txt_email = Entry(self.root, textvariable=self.var_email, **entry_opts)
        txt_email.place(x=150, y=230, width=180, height=28)
        txt_pass = Entry(self.root, textvariable=self.var_pass, **entry_opts, show="*")
        txt_pass.place(x=500, y=230, width=180, height=28)
        cmb_utype = ttk.Combobox(
            self.root,
            textvariable=self.var_utype,
            values=("Admin", "Employee"),
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        cmb_utype.place(x=850, y=230, width=180, height=28)
        cmb_utype.current(0)

        # row4
        lbl_address = Label(self.root, text="Address", **label_opts)
        lbl_address.place(x=50, y=270)
        lbl_salary = Label(self.root, text="Salary", **label_opts)
        lbl_salary.place(x=500, y=270)

        self.txt_address = Text(self.root, font=("Segoe UI", 12), bg="#f5f7fa", fg="#222", relief=GROOVE, bd=2, highlightthickness=1, highlightbackground="#bdbdbd")
        self.txt_address.place(x=150, y=270, width=300, height=60)
        self.txt_salary = Text(self.root, font=("Segoe UI", 12), bg="#f5f7fa", fg="#222", relief=GROOVE, bd=2, highlightthickness=1, highlightbackground="#bdbdbd")
        self.txt_salary.place(x=580, y=270, width=200, height=30)

        # buttons
        btn_add = Button(
            self.root,
            text="Save",
            command=self.add,
            bg="#8fa043",
            fg="white",
            activeforeground="white",
            **button_opts
        )
        btn_add.place(x=500, y=305, width=110, height=32)
        btn_update = Button(
            self.root,
            text="Update",
            command=self.update,
            bg="#d2cf19",
            fg="white",
            activeforeground="white",
            **button_opts
        )
        btn_update.place(x=620, y=305, width=110, height=32)
        btn_delete = Button(
            self.root,
            text="Delete",
            command=self.delete,
            bg="#e54935",
            fg="white",
            activeforeground="white",
            **button_opts
        )
        btn_delete.place(x=740, y=305, width=110, height=32)
        btn_clear = Button(
            self.root,
            text="Clear",
            command=self.clear,
            bg="#747070",
            fg="white",
            activeforeground="white",
            **button_opts
        )
        btn_clear.place(x=860, y=305, width=110, height=32)

        #Employee Details

        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#f5f7fa")
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",
                background="#f5f7fa",
                foreground="#222",
                rowheight=28,
                fieldbackground="#f5f7fa",
                font=("Segoe UI", 11))
        style.configure("Treeview.Heading",
                background="#1976d2",
                foreground="white",
                font=("Segoe UI", 12, "bold"))
        style.map("Treeview", background=[("selected", "#b3e5fc")])

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.EmployeeTable = ttk.Treeview(
            emp_frame,
            columns=("eid", "name", "email", "gender", "contact", "dob", "doj", "pass", "utype", "address", "salary"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
            show="headings"
        )
        scrollx.config(command=self.EmployeeTable.xview)
        scrolly.config(command=self.EmployeeTable.yview)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        headings = [
            ("eid", "EMP ID", 80),
            ("name", "Name", 120),
            ("email", "Email", 150),
            ("gender", "Gender", 80),
            ("contact", "Contact", 100),
            ("dob", "D.O.B", 90),
            ("doj", "D.O.J", 90),
            ("pass", "Password", 100),
            ("utype", "User Type", 90),
            ("address", "Address", 180),
            ("salary", "Salary", 90)
        ]
        for col, text, width in headings:
            self.EmployeeTable.heading(col, text=text)
            self.EmployeeTable.column(col, width=width, anchor=CENTER)

        self.EmployeeTable.pack(fill=BOTH, expand=1, padx=8, pady=4)

        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>",self.get_data)
        self.show()
        
#======================================================================
    def add(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_emp_id.get().strip()=="":
                messagebox.showerror("Error", "Employee ID Must be required",parent=self.root)
            else:
                cur.execute("Select * from employee where eid=?",(self.var_emp_id.get().strip(),))
                row=cur.fetchone()
                if row!=None: 
                    messagebox.showerror("Error", "This Employee ID already assigned, try different",parent=self.root)
                else:
                    cur.execute("Insert into employee(eid,name, email,gender,contact,dob,doj,pass,utype,address,salary) values (?,?,?,?,?,?,?,?,?,?,?)",(
                                               self.var_emp_id.get().strip(),
                                               self.var_name.get().strip(),
                                               self.var_email.get().strip(),
                                               self.var_gender.get().strip(),
                                               self.var_contact.get().strip(),
                                               self.var_dob.get().strip(),
                                               self.var_doj.get().strip(),
                                               self.var_pass.get().strip(),
                                               self.var_utype.get().strip(),
                                               self.txt_address.get("1.0", END).strip(),
                                               self.var_salary.get().strip(),
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Employee Added Successfully",parent=self.root)
                    self.show()
                    con.close()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
    
    def show(self):
        con = sqlite3.connect(database='OOP.db')
        cur = con.cursor()
        try:
            cur.execute("select * from employee")
            rows=cur.fetchall()
            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
            for row in rows:
                self.EmployeeTable.insert('',END,values=row)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
        con.close()

    def get_data(self,ev):
        f=self.EmployeeTable.focus()
        content=(self.EmployeeTable.item(f))
        row=content['values']
        #print(row)
        self.var_emp_id.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_contact.set(row[4])

        self.var_dob.set(row[5])
        self.var_doj.set(row[6])

        self.var_pass.set(row[7])
        self.var_utype.set(row[8])
        self.txt_address.delete("1.0", END)
        self.txt_address.insert(END,row[9])
        self.var_salary.set(row[10])

    def update(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_emp_id.get().strip()=="":
                messagebox.showerror("Error", "Employee ID Must be required",parent=self.root)
            else:
                cur.execute("Select * from employee where eid=?",(self.var_emp_id.get().strip(),))
                row=cur.fetchone()
                if row==None: 
                    messagebox.showerror("Error", "Invalid Employee ID",parent=self.root)
                else:
                    cur.execute("Update employee set name=?, email=?,gender=?,contact=?,dob=?,doj=?,pass=?,utype=?,address=?, salary=? where eid=?",(
                                               self.var_name.get().strip(),
                                               self.var_email.get().strip(),
                                               self.var_gender.get().strip(),
                                               self.var_contact.get().strip(),
                                               self.var_dob.get().strip(),
                                               self.var_doj.get().strip(),
                                               self.var_pass.get().strip(),
                                               self.var_utype.get().strip(),
                                               self.txt_address.get("1.0", END).strip(),
                                               self.var_salary.get().strip(),
                                               self.var_emp_id.get().strip()
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Employee Updated Successfully",parent=self.root)
                    self.show()
                    con.close()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)

    def delete(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_emp_id.get().strip()=="":
                messagebox.showerror("Error", "Employee ID Must be required",parent=self.root)
            else:
                cur.execute("Select * from employee where eid=?",(self.var_emp_id.get().strip(),))
                row=cur.fetchone()
                if row==None: 
                    messagebox.showerror("Error", "Invalid Employee ID",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from employee where eid=?",(self.var_emp_id.get().strip(),))
                        con.commit()
                        messagebox.showinfo("Delete","Employee Deleted Successfully",parent=self.root)
                        con.close()
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)

    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Admin")
        self.txt_address.delete("1.0", END)
        self.var_salary.set("")
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()


    def search(self):
        con = sqlite3.connect(database='OOP.db')
        cur = con.cursor()
        try:
            if self.var_searchby.get().strip() == "Select":
                messagebox.showerror("Error", "Select Search by option", parent=self.root)
                return
            
            search_text = self.var_searchtxt.get().strip()
            if search_text == "":
                messagebox.showerror("Error", "Search input should be required", parent=self.root)
                return

            # Validate search field
            valid_fields = ["email", "name", "contact"]
            field = self.var_searchby.get().strip().lower()
            if field not in valid_fields:
                messagebox.showerror("Error", "Invalid search field", parent=self.root)
                return

            # Safe SQL query
            query = f"SELECT * FROM employee WHERE {field} LIKE ?"
            cur.execute(query, ('%' + self.var_searchtxt.get().strip() + '%',))
            rows = cur.fetchall()
            if len(rows) != 0:
                self.EmployeeTable.delete(*self.EmployeeTable.get_children())
                for row in rows:
                    self.EmployeeTable.insert('', END, values=row)
            else:
                messagebox.showerror("Error", "No record found!!", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        con.close()

    def connect(self):
        return sqlite3.connect('OOP.db')

if __name__=='__main__':
    root=Tk()
    obj=employeeClass(root)
    root.mainloop()