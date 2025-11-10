from tkinter import*
from tkinter import ttk , messagebox 
from PIL import Image,ImageTk
import os

class salesClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Self-Checkout and Inventory Assistance System for Retail Stores | Project by Fermilan & Ramos")
        self.root.config(bg="white")
        self.root.focus_force()

        self.bill_list=[]
        self.var_invoice=StringVar()

        #title
        # Title
        lbl_title = Label(
            self.root,
            text="View Customer Bills",
            font=("Segoe UI", 32, "bold"),
            bg="#2d3436",
            fg="#f5f6fa",
            bd=0,
            relief=FLAT
        )
        lbl_title.pack(side=TOP, fill=X, padx=0, pady=18)

        # Invoice Entry Section
        entry_frame = Frame(self.root, bg="white")
        entry_frame.place(x=40, y=90, width=720, height=45)

        lbl_invoice = Label(
            entry_frame,
            text="Invoice No.",
            font=("Segoe UI", 14),
            bg="white",
            fg="#636e72"
        )
        lbl_invoice.place(x=0, y=8)

        txt_invoice = Entry(
            entry_frame,
            textvariable=self.var_invoice,
            font=("Segoe UI", 14),
            bg="#f1f2f6",
            fg="#2d3436",
            bd=1,
            relief=GROOVE
        )
        txt_invoice.place(x=110, y=6, width=180, height=30)

        btn_search = Button(
            entry_frame,
            text="Search",
            command=self.search,
            font=("Segoe UI", 12, "bold"),
            bg="#00b894",
            fg="white",
            activebackground="#00cec9",
            activeforeground="white",
            cursor="hand2",
            bd=0
        )
        btn_search.place(x=310, y=6, width=100, height=30)

        btn_clear = Button(
            entry_frame,
            text="Clear",
            command=self.clear,
            font=("Segoe UI", 12, "bold"),
            bg="#dfe6e9",
            fg="#2d3436",
            activebackground="#b2bec3",
            activeforeground="#2d3436",
            cursor="hand2",
            bd=0
        )
        btn_clear.place(x=420, y=6, width=100, height=30)

        btn_delete = Button(
            entry_frame,
            text="Delete",
            command=self.delete_bill,
            font=("Segoe UI", 12, "bold"),
            bg="#d63031",
            fg="white",
            activebackground="#e17055",
            activeforeground="white",
            cursor="hand2",
            bd=0
        )
        btn_delete.place(x=530, y=6, width=100, height=30)

        # Bill List
        sales_Frame = Frame(self.root, bd=0, relief=FLAT, bg="#f5f6fa")
        sales_Frame.place(x=50, y=150, width=200, height=320)

        lbl_list = Label(
            sales_Frame,
            text="Bills",
            font=("Segoe UI", 14, "bold"),
            bg="#636e72",
            fg="white"
        )
        lbl_list.pack(side=TOP, fill=X)

        scrolly = Scrollbar(sales_Frame, orient=VERTICAL)
        self.Sales_List = Listbox(
            sales_Frame,
            font=("Segoe UI", 13),
            bg="white",
            fg="#2d3436",
            yscrollcommand=scrolly.set,
            bd=0,
            highlightthickness=0,
            selectbackground="#00b894",
            selectforeground="white",
            activestyle="none"
        )
        scrolly.pack(side=RIGHT, fill=Y)
        scrolly.config(command=self.Sales_List.yview)
        self.Sales_List.pack(fill=BOTH, expand=1, padx=2, pady=(0, 2))
        self.Sales_List.bind("<ButtonRelease-1>", self.get_data)

        # Bill Area
        bill_Frame = Frame(self.root, bd=0, relief=FLAT, bg="#f5f6fa")
        bill_Frame.place(x=280, y=150, width=410, height=320)

        lbl_title2 = Label(
            bill_Frame,
            text="Customer Bill Area",
            font=("Segoe UI", 16, "bold"),
            bg="#00b894",
            fg="white"
        )
        lbl_title2.pack(side=TOP, fill=X)

        scrolly2 = Scrollbar(bill_Frame, orient=VERTICAL)
        self.bill_area = Listbox(
            bill_Frame,
            bg="#f1f2f6",
            fg="#2d3436",
            font=("Consolas", 12),
            yscrollcommand=scrolly2.set,
            bd=0,
            highlightthickness=0,
            selectbackground="#00b894",
            selectforeground="white",
            activestyle="none"
        )
        scrolly2.pack(side=RIGHT, fill=Y)
        scrolly2.config(command=self.bill_area.yview)
        self.bill_area.pack(fill=BOTH, expand=1, padx=2, pady=(0, 2))

        # Image
        try:
            self.bill_photo = Image.open("images/bill.png")
        except FileNotFoundError:
            self.bill_photo = Image.new('RGB', (380, 320), color='#dfe6e9')
        self.bill_photo = self.bill_photo.resize((380, 320), Image.Resampling.LANCZOS)
        self.bill_photo = ImageTk.PhotoImage(self.bill_photo)

        lbl_image = Label(
            self.root,
            image=self.bill_photo,
            bd=0,
            bg="#f5f6fa"
        )
        lbl_image.place(x=700, y=150)

        self.show()
#================================================
    def show(self):
        del self.bill_list[:]
        self.Sales_List.delete(0,END)
        for i in os.listdir('bill'):
            if i.split('.')[-1]=='txt':
                self.Sales_List.insert(END,i)
                self.bill_list.append(i.split('.')[0])

    def get_data(self,ev):
        index_=self.Sales_List.curselection()
        if not index_:
            return
        file_name=self.Sales_List.get(index_[0])
        file_path = os.path.join("bill", file_name)
        self.bill_area.delete('0',END)
        try:
            with open(file_path, 'r', encoding='utf-8') as fp:
                for line in fp:
                    self.bill_area.insert(END,line)
        except FileNotFoundError:
            messagebox.showerror("Error", f"File {file_name} not found!", parent=self.root)
        except UnicodeDecodeError:
            messagebox.showerror("Error", f"Cannot read file {file_name} due to encoding issue.", parent=self.root)


    def search(self):
        invoice = self.var_invoice.get()
        if invoice == "":
            messagebox.showerror("Error", "Invoice no. should be required", parent=self.root)
        else:
            if invoice in self.bill_list:
                invoice_file = f"{invoice}.txt"
                file_path = os.path.join("bill", invoice_file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as fp:
                        self.bill_area.delete(0, END)
                        for line in fp:
                            self.bill_area.insert(END, line)
                except FileNotFoundError:
                    messagebox.showerror("Error", f"File {invoice_file} not found!", parent=self.root)
                except UnicodeDecodeError:
                    messagebox.showerror("Error", f"Cannot read file {invoice_file} due to encoding issue.", parent=self.root)
            else:
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)


    def clear(self):
        self.show()
        self.bill_area.delete('0',END)

    def delete_bill(self):
        invoice = self.var_invoice.get()
        if invoice == "":
            messagebox.showerror("Error", "Invoice number is required to delete a bill", parent=self.root)
            return

        if invoice not in self.bill_list:
            messagebox.showerror("Error", "Invalid Invoice No. or Bill not found", parent=self.root)
            return

        file_path = os.path.join("bill", f"{invoice}.txt")

        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete the bill:\n{file_path}?", parent=self.root)
        if confirm:
            try:
                os.remove(file_path)
                messagebox.showinfo("Deleted", f"Invoice {invoice}.txt has been deleted", parent=self.root)
                self.var_invoice.set("")
                self.bill_area.delete(0, END)
                self.show()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete bill:\n{e}", parent=self.root)

if __name__ == '__main__':
    try:
        root = Tk()
        obj = salesClass(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred:\n{e}")