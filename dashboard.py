from tkinter import*
from PIL import Image,ImageTk
from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productClass
from sales import salesClass
import sqlite3
from tkinter import messagebox
from tkinter import Toplevel
import os
import time
import traceback
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import pandas as pd
import subprocess
from tkinter import ttk
from matplotlib.patches import Patch

class Interface:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Self-Checkout and Inventory Assistance System for Retail Stores | Project by Fermilan & Ramos")
        self.root.config(bg="white")
        #title
        # Softer, modern color palette
        self.icon_title = PhotoImage(file="images/logo.png")
        title = Label(
            self.root,
            text="Self-Checkout and Inventory Assistance System",
            image=self.icon_title,
            compound=LEFT,
            font=("Segoe UI", 28, "bold"),
            bg="#263159",  # deep blue
            fg="#F5F7FA",  # off-white
            anchor="w",
            padx=20
        )
        title.place(x=0, y=0, relwidth=1, height=70)

        # Clock with gentle background
        self.lbl_clock = Label(
            self.root,
            text="Welcome to Self-Checkout and Inventory Assistance System\t\t Date: DD--MM--YYYY\t\t Time: HH:MM:SS",
            font=("Segoe UI", 14),
            bg="#435585",  # muted blue
            fg="#F5F7FA"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # Menu logo with soft frame color
        self.MenuLogo = Image.open("images/MenuLogo.png")
        self.MenuLogo = self.MenuLogo.resize((200, 200), Image.Resampling.LANCZOS)
        self.MenuLogo = ImageTk.PhotoImage(self.MenuLogo)

        LeftMenu = Frame(self.root, bd=0, relief=FLAT, bg="#F5F7FA")
        LeftMenu.place(x=0, y=102, width=200, height=565)

        lbl_menuLogo = Label(LeftMenu, image=self.MenuLogo, bg="#F5F7FA")
        lbl_menuLogo.pack(side=TOP, fill=X)


        lbl_menu = Label(LeftMenu,text="Menu",font=("Segoe UI", 22, "bold"),bg="#1976D2",fg="white",pady=10,bd=0,relief=FLAT)
        lbl_menu.pack(side=TOP, fill=X)

        # Improved Buttons
        btn_employee = Button(LeftMenu,text="👨‍💼 Employee",command=self.employee,compound=LEFT,padx=8,anchor="w",font=("Segoe UI", 18, "bold"),bg="#F5F7FA",fg="#222",activebackground="#E3F2FD",activeforeground="#1976D2",bd=0,highlightthickness=1,highlightbackground="#B0BEC5",cursor="hand2")
        btn_employee.pack(side=TOP, fill=X, pady=(2, 0))

        btn_supplier = Button(LeftMenu,text="🚚 Supplier",command=self.supplier,compound=LEFT,padx=8,anchor="w",font=("Segoe UI", 18, "bold"),bg="#F5F7FA",fg="#222",activebackground="#E3F2FD",activeforeground="#388E3C",bd=0,highlightthickness=1,highlightbackground="#B0BEC5",cursor="hand2")
        btn_supplier.pack(side=TOP, fill=X, pady=(2, 0))

        btn_category = Button(LeftMenu,text="🏷️Category",command=self.category, compound=LEFT,padx=8, anchor="w", font=("Segoe UI", 18, "bold"),bg="#F5F7FA", fg="#222",activebackground="#FFF8E1",activeforeground="#F9A825",bd=0, highlightthickness=1,highlightbackground="#B0BEC5", cursor="hand2")
        btn_category.pack(side=TOP, fill=X, pady=(2, 0))

        btn_products = Button(LeftMenu, text="📦 Products", command=self.product, compound=LEFT,padx=8,anchor="w",font=("Segoe UI", 18, "bold"),bg="#F5F7FA",fg="#222",activebackground="#F3E5F5",activeforeground="#8E24AA",bd=0,highlightthickness=1,highlightbackground="#B0BEC5",cursor="hand2")
        btn_products.pack(side=TOP, fill=X, pady=(2, 0))

        btn_sales = Button(LeftMenu, text="🧾 Sales",command=self.sales, compound=LEFT, padx=8, anchor="w",font=("Segoe UI", 18, "bold"), bg="#F5F7FA", fg="#222",activebackground="#FFEBEE",activeforeground="#B71C1C",bd=0, highlightthickness=1,highlightbackground="#B0BEC5", cursor="hand2")
        btn_sales.pack(side=TOP, fill=X, pady=(2, 0))
        btn_logout = Button(LeftMenu,text="🚪 Logout",command=self.logout,compound=LEFT,padx=8,anchor="w",font=("Segoe UI", 18, "bold"),bg="#F5F7FA",fg="#222",activebackground="#FFEBEE",activeforeground="#B71C1C",bd=0, highlightthickness=1,highlightbackground="#B0BEC5",cursor="hand2")
        btn_logout.pack(side=TOP, fill=X, pady=(2, 0))

        # ======= Dashboard Action Buttons =======
        btn_show_histogram = Button(self.root,text="📊 Monthly Sales",font=("Segoe UI", 13, "bold"),bg="#1976D2",fg="white",activebackground="#1565C0",activeforeground="white",cursor="hand2",bd=0,relief=FLAT,command=self.show_top_selling)
        btn_show_histogram.place(x=1020, y=300, width=270, height=38)

        btn_predict_sales = Button(self.root,text="🔮 Predict Top Sales",font=("Segoe UI", 13, "bold"),bg="#A09E43",fg="white",activebackground="#388E3C",activeforeground="white",cursor="hand2",bd=0,relief=FLAT,command=lambda: self.predict_top_selling_product(2025, 6))
        btn_predict_sales.place(x=1020, y=350, width=270, height=38)

        btn_insert_sample = Button(self.root,text="➕ Insert Sample Sales Data",font=("Segoe UI", 13, "bold"),bg="#F925C4",fg="white",activebackground="#F57C00",activeforeground="white",cursor="hand2",bd=0,relief=FLAT,command=self.insert_sample_sales_data)
        btn_insert_sample.place(x=1020, y=400, width=270, height=38)

        # ======= Dashboard Summary Labels =======
        self.lbl_employee = Label(self.root,text="👨‍💼 Employees\n[ 0 ]",bd=0,relief=RIDGE,bg="#19A7D2",fg="white",font=("Segoe UI", 22, "bold"),justify=CENTER)
        self.lbl_employee.place(x=300, y=120, height=140, width=300)

        self.lbl_supplier = Label(self.root,text="🚚 Suppliers\n[ 0 ]",bd=0,relief=RIDGE,bg="#43A04B",fg="white",font=("Segoe UI", 22, "bold"),justify=CENTER)
        self.lbl_supplier.place(x=650, y=120, height=140, width=300)

        self.lbl_category = Label(self.root,text="🏷️ Categories\n[ 0 ]",bd=0,relief=RIDGE,bg="#F9C025",fg="white",font=("Segoe UI", 22, "bold"),justify=CENTER)
        self.lbl_category.place(x=1000, y=120, height=140, width=300)

        self.lbl_product = Label(self.root,text="📦 Products\n[ 0 ]",bd=0,relief=RIDGE,bg="#8E24AA",fg="white",font=("Segoe UI", 22, "bold"),justify=CENTER)
        self.lbl_product.place(x=300, y=300, height=140, width=300)

        self.lbl_sales = Label(self.root,text="🧾 Sales\n[ 0 ]",bd=0,relief=RIDGE,bg="#8F0013",fg="white",font=("Segoe UI", 22, "bold"),justify=CENTER)
        self.lbl_sales.place(x=650, y=300, height=140, width=300)



        #footer
        lbl_footer=Label(self.root,text="OOP- Self-Checkout and Inventory Assistance System | Project by Fermilan & Ramos", font=("times new roman",12),bg="#4d636d",fg="white").pack(side=BOTTOM,fill=X)

        self.update_content()
        self.show_expired_products()
#===========================================================        
    def employee(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=employeeClass(self.new_win)
    
    def supplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=supplierClass(self.new_win)
    
    def category(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=categoryClass(self.new_win)
    
    def product(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=productClass(self.new_win)
    
    def sales(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=salesClass(self.new_win)
    
    def logout(self):
        answer = messagebox.askyesno("Logout", "Are you sure you want to logout?", parent=self.root)
        if answer:
            self.root.destroy()
            subprocess.Popen(["python", "login.py"])

    def update_content(self):
        con = None
        try:
            con = sqlite3.connect(database=r'OOP.db')
            cur = con.cursor()
        
            cur.execute("select * from product")
            product = cur.fetchall()
            self.lbl_product.config(text=f'Total Products\n[ {len(product)} ]')

            cur.execute("select * from supplier")
            supplier = cur.fetchall()
            self.lbl_supplier.config(text=f'Total Suppliers\n[ {len(supplier)} ]')

            cur.execute("select * from category")
            category = cur.fetchall()
            self.lbl_category.config(text=f'Total Category\n[ {len(category)} ]')

            cur.execute("select * from employee")
            employee = cur.fetchall()
            self.lbl_employee.config(text=f'Total Employees\n[ {len(employee)} ]')

            bill_dir = 'bill'
            if not os.path.exists(bill_dir):
                os.makedirs(bill_dir)
            bill = len(os.listdir(bill_dir))
            self.lbl_sales.config(text=f'Total Sales [{bill}]')

            time_ = time.strftime("%I:%M:%S")
            date_ = time.strftime("%d-%m-%Y")
            self.lbl_clock.config(text=f"Welcome to Self-Checkout and Inventory Assistance System\t\t Date: {date_}\t\t Time: {time_}")

        except sqlite3.OperationalError as db_err:
            messagebox.showerror("Database Error", f"Database operational error: {db_err}", parent=self.root)
            traceback.print_exc()

        except FileNotFoundError as fnf_err:
            messagebox.showerror("File Error", f"Missing file or directory: {fnf_err}", parent=self.root)
            traceback.print_exc()

        except Exception as ex:
            messagebox.showerror("Unexpected Error", f"An unexpected error occurred: {ex}", parent=self.root)
            traceback.print_exc()

        finally:
            if con:
                con.close()
            # Schedule the next update after 1 second
            self.lbl_clock.after(1000, self.update_content)

    def get_top_selling_products(self, year=None, month=None):
        """
        Get top selling products for the given year and month.
        Returns three lists: product_ids, product_names, quantities_sold
        """
        try:
            con = sqlite3.connect(database=r'OOP.db')
            cur = con.cursor()

            # Format month and year filter string for SQL LIKE query (e.g. '2025-05%')
            date_filter = f"{year}-{month:02d}%" if year and month else None

            # Query total quantity sold per product in the specified month or all time
            if date_filter:
                query = """
                SELECT p.pid, p.name, SUM(s.qty) as total_qty
                FROM sales s
                JOIN product p ON s.pid = p.pid
                WHERE s.sale_date LIKE ?
                GROUP BY s.pid
                ORDER BY total_qty DESC
                LIMIT 10
                """
                cur.execute(query, (date_filter,))
            else:
                query = """
                SELECT p.pid, p.name, SUM(s.qty) as total_qty
                FROM sales s
                JOIN product p ON s.pid = p.pid
                GROUP BY s.pid
                ORDER BY total_qty DESC
                LIMIT 10
                """
                cur.execute(query)
            rows = cur.fetchall()

            if not rows:
                messagebox.showinfo("Info", "No sales data found.", parent=self.root)
                return [], [], []

            product_ids = [str(row[0]) for row in rows]
            product_names = [row[1] for row in rows]
            quantities = [row[2] for row in rows]

            return product_ids, product_names, quantities

        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch top selling products: {str(e)}", parent=self.root)
            return [], [], []

    def show_top_selling(self):
        # Fetch top selling product ids, names, and quantities
        product_ids, product_names, quantities = self.get_top_selling_products()

        if not product_ids or not quantities:
            print("No sales data to display.")
            return

        # Use a visually pleasing style
        plt.style.use('seaborn-v0_8-bright')
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(product_ids, quantities, color=plt.cm.viridis([i/len(product_ids) for i in range(len(product_ids))]), edgecolor='black', linewidth=1.2, label="Products")

        ax.set_xlabel('Product ID', fontsize=13, fontweight='bold')
        ax.set_ylabel('Total Quantity Sold', fontsize=13, fontweight='bold')
        ax.set_title('Top Selling Products', fontsize=15, fontweight='bold')
        ax.set_facecolor('#f7f7fa')
        fig.patch.set_facecolor('#f7f7fa')
        ax.grid(axis='y', linestyle='--', alpha=0.6)

        # Add value labels on top of bars
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.0f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 5),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=11, fontweight='bold', color='#333')

        # Add legend mapping colors to product names
        legend_handles = [Patch(facecolor=plt.cm.viridis(i/len(product_ids)), edgecolor='black', label=product_names[i]) for i in range(len(product_ids))]
        ax.legend(handles=legend_handles, title="Product Names", bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=11)

        plt.tight_layout()
        plt.show()

    def predict_top_selling_product(self, target_year, target_month):
        try:
            con = sqlite3.connect('OOP.db')
            query = """
                SELECT pid, qty, sale_date
                FROM sales
            """
            df = pd.read_sql_query(query, con)
            con.close()

            if df.empty:
                messagebox.showinfo("Info", "No sales data available.", parent=self.root)
                return

            # Convert sale_date to datetime and extract year-month as numerical value
            df['sale_date'] = pd.to_datetime(df['sale_date'])
            df['month_number'] = df['sale_date'].dt.year * 12 + df['sale_date'].dt.month
            df_grouped = df.groupby(['pid', 'month_number']).agg({'qty': 'sum'}).reset_index()

            predictions = []
            target_month_number = target_year * 12 + target_month

            for pid in df_grouped['pid'].unique():
                product_data = df_grouped[df_grouped['pid'] == pid]

                X = product_data[['month_number']]
                y = product_data['qty']

                if len(X) < 2:
                    continue  # Not enough data for this product

                model = LinearRegression()
                model.fit(X, y)

                predicted_qty = model.predict([[target_month_number]])[0]
                predictions.append((pid, predicted_qty))

            if not predictions:
                messagebox.showinfo("Info", "Not enough data to make predictions.", parent=self.root)
                return

            # Sort by predicted quantity
            predictions.sort(key=lambda x: x[1], reverse=True)
            top_pids = [str(pid) for pid, _ in predictions[:10]]
            predicted_qties = [qty for _, qty in predictions[:10]]

            # Fetch product names for legend
            try:
                con = sqlite3.connect('OOP.db')
                cur = con.cursor()
                placeholders = ','.join('?' for _ in top_pids)
                cur.execute(f"SELECT pid, name FROM product WHERE pid IN ({placeholders})", top_pids)
                pid_to_name = {str(pid): name for pid, name in cur.fetchall()}
                con.close()
            except Exception:
                pid_to_name = {pid: f"Product {pid}" for pid in top_pids}

            # Use a more visually pleasing style (use a supported style)
            plt.style.use('seaborn-v0_8-bright')
            fig, ax = plt.subplots(figsize=(10, 6))
            bars = ax.bar(top_pids, predicted_qties, color=plt.cm.viridis([i/10 for i in range(len(top_pids))]), edgecolor='black', linewidth=1.2)

            ax.set_xlabel('Product ID', fontsize=13, fontweight='bold')
            ax.set_ylabel('Predicted Quantity Sold', fontsize=13, fontweight='bold')
            ax.set_title(f'Predicted Top Selling Products - {target_year}-{target_month:02d}', fontsize=15, fontweight='bold')
            ax.set_facecolor('#f7f7fa')
            fig.patch.set_facecolor('#f7f7fa')
            ax.grid(axis='y', linestyle='--', alpha=0.6)

            # Add value labels on top of bars
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height:.1f}',
                            xy=(bar.get_x() + bar.get_width() / 2, height),
                            xytext=(0, 5),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=11, fontweight='bold', color='#333')

            # Add legend mapping colors to product names
            legend_handles = [
                Patch(
                    facecolor=plt.cm.viridis(i/10),
                    edgecolor='black',
                    label=pid_to_name.get(pid, f"Product {pid}")
                )
                for i, pid in enumerate(top_pids)
            ]
            ax.legend(handles=legend_handles, title="Product Names", bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=11)

            plt.tight_layout()
            plt.show(block=True)

        except Exception as e:
            messagebox.showerror("Error", f"Prediction failed: {str(e)}", parent=self.root)

    
    def insert_sample_sales_data(self):
        try:
            conn = sqlite3.connect('OOP.db')
            cursor = conn.cursor()

            # Make sure PIDs exist in the product table (adjust if needed)
            sample_data = [
                ('6', 10, '2025-03-15 22:41:50'),
                ('6', 15, '2025-04-10 22:41:50'),
                ('6', 20, '2025-05-10 22:41:50'),
                ('2', 8,  '2025-03-18 22:41:50'),
                ('2', 14, '2025-04-12 22:41:50'),
                ('6', 22, '2025-05-15 22:41:50'),
            ]

            cursor.executemany("""
                INSERT INTO sales (pid, qty, sale_date)
                VALUES (?, ?, ?)
            """, sample_data)

            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Sample sales data inserted successfully!", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to insert sample sales data:\n{str(e)}", parent=self.root)

    def fill_expiration_from_product(self):
        """
        For each product, insert or update the expiration table with the product's exp_date.
        Assumes product table has columns: pid, exp_date.
        Assumes expiration table has columns: pid, exp_date.
        """
        try:
            con = sqlite3.connect('OOP.db')
            cur = con.cursor()

            # Get all products with their expiration dates
            cur.execute("SELECT pid, exp_date FROM product WHERE exp_date IS NOT NULL")
            products = cur.fetchall()

            for pid, exp_date in products:
                # Insert or update the expiration table with the exp_date from product
                cur.execute("""
                    INSERT INTO expiration (pid, exp_date)
                    VALUES (?, ?)
                    ON CONFLICT(pid) DO UPDATE SET exp_date=excluded.exp_date
                """, (pid, exp_date))

            con.commit()
            con.close()
            messagebox.showinfo("Success", "Expiration table updated from product table.", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update expiration table:\n{str(e)}", parent=self.root)

    def show_expired_products(self):
        # Destroy previous frame if it exists
        if hasattr(self, 'expiration_frame'):
            self.expiration_frame.destroy()

        # Place the frame below the labels (y=470, below the last label at y=300+150=450)
        self.expiration_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        self.expiration_frame.place(x=300, y=470, width=1000, height=200)

        lbl_exp = Label(self.expiration_frame, text="Product Expiration Monitor", font=("times new roman", 16, "bold"), bg="#f5f5f5", anchor="w", fg="#333")
        lbl_exp.pack(side=TOP, fill=X, padx=5, pady=2)

        # Style for Treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
                        background="#f9f9f9",
                        foreground="#333",
                        rowheight=28,
                        fieldbackground="#f9f9f9",
                        font=("Segoe UI", 12))
        style.configure("Treeview.Heading",
                        background="#4d636d",
                        foreground="white",
                        font=("Segoe UI", 13, "bold"))
        style.map('Treeview', background=[('selected', '#b3d9ff')])

        columns = ("pid", "name", "exp_date", "qty", "status")
        self.exp_tree = ttk.Treeview(self.expiration_frame, columns=columns, show="headings", height=6)
        self.exp_tree.pack(fill=BOTH, expand=True, padx=5, pady=2)

        # Set column headings and widths
        self.exp_tree.heading("pid", text="Product ID")
        self.exp_tree.heading("name", text="Product Name")
        self.exp_tree.heading("exp_date", text="Expiration Date")
        self.exp_tree.heading("qty", text="Quantity")
        self.exp_tree.heading("status", text="Status")

        self.exp_tree.column("pid", width=90, anchor="center")
        self.exp_tree.column("name", width=220, anchor="w")
        self.exp_tree.column("exp_date", width=140, anchor="center")
        self.exp_tree.column("qty", width=100, anchor="center")
        self.exp_tree.column("status", width=160, anchor="center")

        # Add tag styles for coloring
        self.exp_tree.tag_configure('expired', background='#FFB3B3', foreground="#a94442", font=("Segoe UI", 12, "bold"))  # light red
        self.exp_tree.tag_configure('near', background='#FFFACD', foreground="#8a6d3b", font=("Segoe UI", 12, "bold"))     # light yellow

        # Add striped row tags for better readability
        self.exp_tree.tag_configure('evenrow', background='#f2f2f2')
        self.exp_tree.tag_configure('oddrow', background='#e6e6e6')

        # Fetch and insert expiration data
        try:
            con = sqlite3.connect('OOP.db')
            cur = con.cursor()
            today = pd.Timestamp.now().date()
            near_days = 7

            cur.execute("""
            SELECT p.pid, p.name, p.exp_date, p.qty
            FROM product p
            WHERE p.exp_date IS NOT NULL
            """)
            rows = cur.fetchall()

            row_count = 0
            for pid, name, exp_date, qty in rows:
                if not exp_date:
                    continue
                try:
                    exp = pd.to_datetime(exp_date).date()
                except Exception:
                    continue
                if exp < today:
                    status = "Expired"
                    tag = 'expired'
                elif (exp - today).days <= near_days:
                    status = "Near Expiration"
                    tag = 'near'
                else:
                    continue
                # Add striped row effect for non-status rows
                row_tag = tag
                if row_tag not in ['expired', 'near']:
                    row_tag = 'evenrow' if row_count % 2 == 0 else 'oddrow'
                self.exp_tree.insert("", "end", values=(pid, name, exp_date, qty, status), tags=(tag, row_tag))
                row_count += 1
            con.close()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch expiration data:\n{str(e)}", parent=self.root)

if __name__=='__main__':
    root=Tk()
    obj=Interface(root)
    root.mainloop()