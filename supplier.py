from tkinter import*
from tkinter import ttk , messagebox 
import sqlite3

class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Self-Checkout and Inventory Assistance System for Retail Stores | Project by Fermilan & Ramos")
        self.root.config(bg="white")
        self.root.focus_force()

        #all variables
        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()

        self.var_sup_invoice=StringVar()
        self.var_name=StringVar()
        self.var_contact=StringVar()



        #search_frame
        #options
        # Improved styling for search and form area
        style = ttk.Style()
        style.configure("TLabel", font=("Segoe UI", 12))
        style.configure("TButton", font=("Segoe UI", 12, "bold"))
        style.configure("TEntry", font=("Segoe UI", 12))
        
        # Title
        title = Label(
            self.root,
            text="Supplier Details",
            font=("Segoe UI", 22, "bold"),
            bg="#1976d2",
            fg="white",
            bd=0,
            relief=FLAT
        )
        title.place(x=50, y=10, width=1000, height=48)

        # Search Frame
        search_frame = Frame(self.root, bg="#e3f2fd", bd=2, relief=RIDGE)
        search_frame.place(x=650, y=70, width=420, height=50)

        lbl_search = Label(
            search_frame,
            text="Invoice No.",
            font=("Segoe UI", 13, "bold"),
            bg="#e3f2fd",
            fg="#0d47a1"
        )
        lbl_search.place(x=10, y=10)

        txt_search = Entry(
            search_frame,
            textvariable=self.var_searchtxt,
            font=("Segoe UI", 12),
            bg="white",
            relief=GROOVE,
            bd=2
        )
        txt_search.place(x=120, y=10, width=140, height=28)

        btn_search = Button(
            search_frame,
            text="Search",
            command=self.search,
            font=("Segoe UI", 12, "bold"),
            bg="#43a047",
            fg="white",
            cursor="hand2",
            activebackground="#388e3c",
            activeforeground="white",
            bd=0
        )
        btn_search.place(x=270, y=8, width=120, height=32)

        # Form Frame
        form_frame = Frame(self.root, bg="#f5f5f5", bd=2, relief=RIDGE)
        form_frame.place(x=40, y=70, width=600, height=350)

        # Row 1
        lbl_supplier_invoice = Label(
            form_frame,
            text="Invoice No.",
            font=("Segoe UI", 13, "bold"),
            bg="#f5f5f5",
            fg="#0d47a1"
        )
        lbl_supplier_invoice.place(x=20, y=20)
        txt_supplier_invoice = Entry(
            form_frame,
            textvariable=self.var_sup_invoice,
            font=("Segoe UI", 12),
            bg="white",
            relief=GROOVE,
            bd=2
        )
        txt_supplier_invoice.place(x=140, y=20, width=180, height=28)

        # Row 2
        lbl_name = Label(
            form_frame,
            text="Name",
            font=("Segoe UI", 13, "bold"),
            bg="#f5f5f5",
            fg="#0d47a1"
        )
        lbl_name.place(x=20, y=70)
        txt_name = Entry(
            form_frame,
            textvariable=self.var_name,
            font=("Segoe UI", 12),
            bg="white",
            relief=GROOVE,
            bd=2
        )
        txt_name.place(x=140, y=70, width=180, height=28)

        # Row 3
        lbl_contact = Label(
            form_frame,
            text="Contact",
            font=("Segoe UI", 13, "bold"),
            bg="#f5f5f5",
            fg="#0d47a1"
        )
        lbl_contact.place(x=20, y=120)
        txt_contact = Entry(
            form_frame,
            textvariable=self.var_contact,
            font=("Segoe UI", 12),
            bg="white",
            relief=GROOVE,
            bd=2
        )
        txt_contact.place(x=140, y=120, width=180, height=28)

        # Row 4
        lbl_desc = Label(
            form_frame,
            text="Description",
            font=("Segoe UI", 13, "bold"),
            bg="#f5f5f5",
            fg="#0d47a1"
        )
        lbl_desc.place(x=20, y=170)
        self.txt_desc = Text(
            form_frame,
            font=("Segoe UI", 12),
            bg="white",
            relief=GROOVE,
            bd=2
        )
        self.txt_desc.place(x=140, y=170, width=420, height=80)

        # Buttons
        btn_add = Button(
            form_frame,
            text="Save",
            command=self.add,
            font=("Segoe UI", 12, "bold"),
            bg="#1976d2",
            fg="white",
            cursor="hand2",
            activebackground="#1565c0",
            activeforeground="white",
            bd=0
        )
        btn_add.place(x=40, y=270, width=110, height=38)

        btn_update = Button(
            form_frame,
            text="Update",
            command=self.update,
            font=("Segoe UI", 12, "bold"),
            bg="#43a047",
            fg="white",
            cursor="hand2",
            activebackground="#388e3c",
            activeforeground="white",
            bd=0
        )
        btn_update.place(x=170, y=270, width=110, height=38)

        btn_delete = Button(
            form_frame,
            text="Delete",
            command=self.delete,
            font=("Segoe UI", 12, "bold"),
            bg="#e53935",
            fg="white",
            cursor="hand2",
            activebackground="#b71c1c",
            activeforeground="white",
            bd=0
        )
        btn_delete.place(x=300, y=270, width=110, height=38)

        btn_clear = Button(
            form_frame,
            text="Clear",
            command=self.clear,
            font=("Segoe UI", 12, "bold"),
            bg="#607d8b",
            fg="white",
            cursor="hand2",
            activebackground="#455a64",
            activeforeground="white",
            bd=0
        )
        btn_clear.place(x=430, y=270, width=110, height=38)

        #supplier Details
        # Supplier Details Table Frame with improved appearance
        emp_frame = Frame(self.root, bd=0, bg="#e3f2fd", relief=RIDGE)
        emp_frame.place(x=650, y=120, width=420, height=350)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",
                background="#ffffff",
                foreground="#263238",
                rowheight=28,
                fieldbackground="#ffffff",
                font=("Segoe UI", 11))
        style.configure("Treeview.Heading",
                background="#1976d2",
                foreground="white",
                font=("Segoe UI", 12, "bold"))
        style.map("Treeview",
              background=[("selected", "#bbdefb")],
              foreground=[("selected", "#0d47a1")])

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.supplierTable = ttk.Treeview(
            emp_frame,
            columns=("invoice", "name", "contact", "desc"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
            show="headings"
        )

        scrollx.config(command=self.supplierTable.xview)
        scrolly.config(command=self.supplierTable.yview)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        self.supplierTable.heading("invoice", text="Invoice No.")
        self.supplierTable.heading("name", text="Name")
        self.supplierTable.heading("contact", text="Contact")
        self.supplierTable.heading("desc", text="Description")

        self.supplierTable.column("invoice", width=90, anchor=CENTER)
        self.supplierTable.column("name", width=100, anchor=W)
        self.supplierTable.column("contact", width=100, anchor=W)
        self.supplierTable.column("desc", width=120, anchor=W)
        self.supplierTable.pack(fill=BOTH, expand=1, padx=4, pady=4)
        self.supplierTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()
        
#======================================================================
    def add(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror("Error", "Invoice must be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where invoice=?",(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row!=None: 
                    messagebox.showerror("Error", "Invoice no. already assigned, try different",parent=self.root)
                else:
                    cur.execute("Insert into supplier(invoice,name, contact,desc) values (?,?,?,?)",(
                                               self.var_sup_invoice.get(),
                                               self.var_name.get(),
                                               self.var_contact.get(),
                                               self.txt_desc.get("1.0", END),
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Supplier Added Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
    
    def show(self):
        con = self.connect()
        cur = con.cursor()
        try:
            cur.execute("select * from supplier")
            rows=cur.fetchall()
            self.supplierTable.delete(*self.supplierTable.get_children())
            for row in rows:
                self.supplierTable.insert('',END,values=row)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)


    def get_data(self,ev):
        f=self.supplierTable.focus()
        content=(self.supplierTable.item(f))
        row=content['values']
        #print(row)
        if not row:
            return
        self.var_sup_invoice.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.txt_desc.delete("1.0", END)
        self.txt_desc.insert(END,row[3])


    def update(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror("Error", "Invoice no. must be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where invoice=?",(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row==None: 
                    messagebox.showerror("Error", "Invalid Invoice no.",parent=self.root)
                else:
                    cur.execute("Update supplier set name=?, contact=?,desc=? where invoice=?",(
                                               self.var_name.get(),
                                               self.var_contact.get(),
                                               self.txt_desc.get("1.0", END),
                                               self.var_sup_invoice.get(),
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Supplier Updated Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)

    def delete(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror("Error", "Invoice no. must be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where invoice=?",(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row==None: 
                    messagebox.showerror("Error", "Invalid Invoice No.",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from supplier where invoice=?",(self.var_sup_invoice.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Supplier Deleted Successfully",parent=self.root)
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.txt_desc.delete("1.0", END)
        self.var_searchtxt.set("")
        self.show()


    def search(self):
        con = self.connect()
        cur = con.cursor()
        try:
            if self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Invoice No. should be required", parent=self.root)

            else:
                cur.execute("select * from supplier where invoice=? ",(self.var_searchtxt.get(),))
                row=cur.fetchone()
                if row!=None:
                    self.supplierTable.delete(*self.supplierTable.get_children())
                    self.supplierTable.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)

    def connect(self):
        return sqlite3.connect('OOP.db')

if __name__=='__main__':
    root=Tk()
    obj=supplierClass(root)
    root.mainloop()