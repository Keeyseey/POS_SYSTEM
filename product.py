from tkinter import*
from tkinter import ttk , messagebox 
import sqlite3

class productClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Self-Checkout and Inventory Assistance System for Retail Stores | Project by Fermilan & Ramos")
        self.root.config(bg="white")
        self.root.focus_force()

        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()

        self.var_pid=StringVar()
        self.var_cat=StringVar()

        self.var_sup=StringVar()
        self.cat_list=[]
        self.sup_list=[]
        self.fetch_cat_sup()

        self.var_name=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_status=StringVar()
        self.var_exp_date=StringVar()

        product_Frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        product_Frame.place(x=10,y=10,width=450,height=480)
        #title
        # Title
        title = Label(
            product_Frame,
            text="Manage Products Details",
            font=("Segoe UI", 20, "bold"),
            bg="#1976D2",
            fg="white",
            pady=6
        )
        title.pack(side=TOP, fill=X)

        # Labels
        label_opts = {"font": ("Segoe UI", 13), "bg": "white", "fg": "#333"}
        lbl_category = Label(product_Frame, text="Category", **label_opts)
        lbl_category.place(x=30, y=60)
        lbl_supplier = Label(product_Frame, text="Supplier", **label_opts)
        lbl_supplier.place(x=30, y=110)
        lbl_product_name = Label(product_Frame, text="Name", **label_opts)
        lbl_product_name.place(x=30, y=160)
        lbl_price = Label(product_Frame, text="Price", **label_opts)
        lbl_price.place(x=30, y=210)
        lbl_quantity = Label(product_Frame, text="Quantity", **label_opts)
        lbl_quantity.place(x=30, y=260)
        lbl_status = Label(product_Frame, text="Status", **label_opts)
        lbl_status.place(x=30, y=310)
        lbl_exp_date = Label(product_Frame, text="Expiration Date", **label_opts)
        lbl_exp_date.place(x=30, y=360)

        # Comboboxes and Entries
        entry_opts = {"font": ("Segoe UI", 12), "bg": "#F5F5F5", "bd": 1, "relief": FLAT}
        self.cmb_cat = ttk.Combobox(
            product_Frame,
            textvariable=self.var_cat,
            values=self.cat_list,
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        self.cmb_cat.place(x=150, y=60, width=220, height=28)

        self.cmb_sup = ttk.Combobox(
            product_Frame,
            textvariable=self.var_sup,
            values=self.sup_list,
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        self.cmb_sup.place(x=150, y=110, width=220, height=28)
        self.var_cat.set("Select")
        self.var_sup.set("Select")

        txt_name = Entry(product_Frame, textvariable=self.var_name, **entry_opts)
        txt_name.place(x=150, y=160, width=220, height=28)
        txt_price = Entry(product_Frame, textvariable=self.var_price, **entry_opts)
        txt_price.place(x=150, y=210, width=220, height=28)
        txt_qty = Entry(product_Frame, textvariable=self.var_qty, **entry_opts)
        txt_qty.place(x=150, y=260, width=220, height=28)
        txt_exp_date = Entry(product_Frame, textvariable=self.var_exp_date, **entry_opts)
        txt_exp_date.place(x=210, y=360, width=160, height=28)

        cmb_status = ttk.Combobox(
            product_Frame,
            textvariable=self.var_status,
            values=("Available", "Unavailable"),
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        cmb_status.place(x=150, y=310, width=220, height=28)
        cmb_status.current(0)

        # Buttons
        btn_opts = {"font": ("Segoe UI", 12, "bold"), "cursor": "hand2", "bd": 0}
        btn_add = Button(
            product_Frame,
            text="Save",
            command=self.add,
            bg="#43A047",
            fg="white",
            activebackground="#388E3C",
            **btn_opts
        )
        btn_add.place(x=10, y=410, width=100, height=36)
        btn_update = Button(
            product_Frame,
            text="Update",
            command=self.update,
            bg="#0288D1",
            fg="white",
            activebackground="#0277BD",
            **btn_opts
        )
        btn_update.place(x=120, y=410, width=100, height=36)
        btn_delete = Button(
            product_Frame,
            text="Delete",
            command=self.delete,
            bg="#E53935",
            fg="white",
            activebackground="#B71C1C",
            **btn_opts
        )
        btn_delete.place(x=230, y=410, width=100, height=36)
        btn_clear = Button(
            product_Frame,
            text="Clear",
            command=self.clear,
            bg="#757575",
            fg="white",
            activebackground="#424242",
            **btn_opts
        )
        btn_clear.place(x=340, y=410, width=100, height=36)

        # Search Frame
        SearchFrame = LabelFrame(
            self.root,
            text="Search Product",
            font=("Segoe UI", 12, "bold"),
            bd=2,
            relief=RIDGE,
            bg="white",
            fg="#1976D2"
        )
        SearchFrame.place(x=480, y=10, width=600, height=80)

        # Search Options
        cmb_search = ttk.Combobox(
            SearchFrame,
            textvariable=self.var_searchby,
            values=("Select", "Category", "Supplier", "Name"),
            state='readonly',
            justify=CENTER,
            font=("Segoe UI", 12)
        )
        cmb_search.place(x=10, y=20, width=160, height=28)
        cmb_search.current(0)

        txt_search = Entry(
            SearchFrame,
            textvariable=self.var_searchtxt,
            font=("Segoe UI", 12),
            bg="#F5F5F5",
            bd=1,
            relief=FLAT
        )
        txt_search.place(x=180, y=20, width=180, height=28)
        btn_search = Button(
            SearchFrame,
            text="Search",
            command=self.search,
            font=("Segoe UI", 12, "bold"),
            bg="#43A047",
            fg="white",
            activebackground="#388E3C",
            cursor="hand2",
            bd=0
        )
        btn_search.place(x=370, y=18, width=120, height=32)

        #Product Details

        # Product Table Frame with improved appearance
        p_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#F5F7FA")
        p_frame.place(x=480, y=100, width=600, height=390)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",
                background="#F5F7FA",
                foreground="#333",
                rowheight=28,
                fieldbackground="#F5F7FA",
                font=("Segoe UI", 11))
        style.configure("Treeview.Heading",
                background="#1976D2",
                foreground="white",
                font=("Segoe UI", 12, "bold"))
        style.map("Treeview", background=[("selected", "#BBDEFB")])

        scrolly = Scrollbar(p_frame, orient=VERTICAL)
        scrollx = Scrollbar(p_frame, orient=HORIZONTAL)

        self.product_table = ttk.Treeview(
            p_frame,
            columns=("pid", "Supplier", "Category", "name", "price", "qty", "status", "exp_date"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
            show="headings",
            selectmode="browse"
        )

        scrollx.config(command=self.product_table.xview)
        scrolly.config(command=self.product_table.yview)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        # Headings
        self.product_table.heading("pid", text="Product ID")
        self.product_table.heading("Category", text="Category")
        self.product_table.heading("Supplier", text="Supplier")
        self.product_table.heading("name", text="Name")
        self.product_table.heading("price", text="Price")
        self.product_table.heading("qty", text="Qty")
        self.product_table.heading("status", text="Status")
        self.product_table.heading("exp_date", text="Expiration Date")

        # Columns
        self.product_table.column("pid", width=90, anchor=CENTER)
        self.product_table.column("Category", width=110, anchor=CENTER)
        self.product_table.column("Supplier", width=110, anchor=CENTER)
        self.product_table.column("name", width=120, anchor=W)
        self.product_table.column("price", width=90, anchor=E)
        self.product_table.column("qty", width=70, anchor=E)
        self.product_table.column("status", width=100, anchor=CENTER)
        self.product_table.column("exp_date", width=120, anchor=CENTER)

        # Zebra striping for rows
        self.product_table.tag_configure('oddrow', background="#E3F2FD")
        self.product_table.tag_configure('evenrow', background="#FFFFFF")


        self.product_table.pack(fill=BOTH,expand=1)
        self.product_table.bind("<ButtonRelease-1>",self.get_data)

        self.show()
#======================================================================
    def fetch_cat_sup(self):
        self.cat_list=[]
        self.sup_list=[]
        con=self.connect()
        cur=con.cursor()
        try:
            cur.execute("SELECT name FROM category")
            cat = cur.fetchall()
            self.cat_list = ["Select"] + [i[0] for i in cat]

            cur.execute("SELECT name FROM supplier")
            sup = cur.fetchall()
            self.sup_list = ["Select"] + [i[0] for i in sup]

                
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
        # Refresh combobox values if they exist
        try:
            self.cmb_cat['values'] = self.cat_list
            self.cmb_sup['values'] = self.sup_list
        except AttributeError:
            pass  # Happens if these widgets aren't created yet

    
    def add(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_cat.get()=="Select" or self.var_cat.get()=="Empty" or self.var_sup.get()=="Select" or self.var_name.get()=="":
                messagebox.showerror("Error", "All fields are required",parent=self.root)
            else:
                cur.execute("Select * from product where name=?",(self.var_name.get(),))
                row=cur.fetchone()
                if row!=None: 
                    messagebox.showerror("Error", "Product already present, try different",parent=self.root)
                else:
                    cur.execute("Insert into product(Supplier,Category, name, price, qty, status,exp_date) values (?,?,?,?,?,?,?)",(
                                               self.var_sup.get(),
                                               self.var_cat.get(),
                                               self.var_name.get(),
                                               self.var_price.get(),
                                               self.var_qty.get(),
                                               self.var_status.get(),
                                               self.var_exp_date.get()
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Product Added Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
        self.clear()

    def show(self):
        con = sqlite3.connect(database='OOP.db')
        cur = con.cursor()
        try:
            cur.execute("select * from product")
            rows=cur.fetchall()
            self.product_table.delete(*self.product_table.get_children())
            for row in rows:
                self.product_table.insert('',END,values=row)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)


    def get_data(self,ev):
        f=self.product_table.focus()
        content=(self.product_table.item(f))
        row=content['values']
        if row:
            self.var_pid.set(row[0])
            self.var_sup.set(row[1])
            self.var_cat.set(row[2])
            self.var_name.set(row[3])
            self.var_price.set(row[4])
            self.var_qty.set(row[5])
            self.var_status.set(row[6])
            self.var_exp_date.set(row[7])


    def update(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_pid.get()=="":
                messagebox.showerror("Error", "Please select product from list",parent=self.root)
            else:
                cur.execute("Select * from product where pid=?",(self.var_pid.get(),))
                row=cur.fetchone()
                if row==None: 
                    messagebox.showerror("Error", "Invalid Product",parent=self.root)
                else:
                    cur.execute("Update product set Supplier=?, Category=?,name=?,price=?,qty=?,status=?, exp_date=? where pid=?",(
                                               self.var_sup.get(),
                                               self.var_cat.get(),
                                               self.var_name.get(),
                                               self.var_price.get(),
                                               self.var_qty.get(),
                                               self.var_status.get(),
                                               self.var_exp_date.get(),
                                               self.var_pid.get()
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Product Updated Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)

    def delete(self):
        con=self.connect()
        cur=con.cursor()
        try:
            if self.var_pid.get()=="":
                messagebox.showerror("Error", "Select Product from the List",parent=self.root)
            else:
                cur.execute("Select * from product where pid=?",(self.var_pid.get(),))
                row=cur.fetchone()
                if row==None: 
                    messagebox.showerror("Error", "Invalid Product",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from product where pid=?",(self.var_pid.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Product Deleted Successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
        self.clear()

    def clear(self):
        self.var_sup.set("Select")
        self.var_cat.set("Select")
        self.var_name.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_status.set("Available")
        self.var_exp_date.set("")
        self.var_pid.set("")

        self.var_searchtxt.set("")
        self.var_searchby.set("Select")

        self.fetch_cat_sup()
        self.show()
        
    def search(self):
        con = sqlite3.connect(database='OOP.db')
        cur = con.cursor()
        try:
            if self.var_searchby.get()=="Select":
                messagebox.showerror("Error","Select Search by option", parent=self.root)
            elif self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Search input should be required", parent=self.root)

            else:
                column_mapping = {
                    "Category": "Category",
                    "Supplier": "Supplier",
                    "Name": "name"
                }
                search_col = column_mapping.get(self.var_searchby.get())

                if not search_col:
                    messagebox.showerror("Error", "Invalid search criteria", parent=self.root)
                    return

                query = f"SELECT * FROM product WHERE {search_col} LIKE ?"

                cur.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                rows=cur.fetchall()
                if len(rows)!=0:
                    self.product_table.delete(*self.product_table.get_children())
                    for row in rows:
                        self.product_table.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}",parent=self.root)
        
    def connect(self):
        return sqlite3.connect('OOP.db')
if __name__=='__main__':
    root=Tk()
    obj=productClass(root)
    root.mainloop()