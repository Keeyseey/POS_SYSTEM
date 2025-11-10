from tkinter import *
from tkinter import messagebox, BooleanVar
from PIL import ImageTk, Image
from billing import BillingClass
from dashboard import Interface
import sqlite3

class Login_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Self-Checkout and Inventory Assistance System for Retail Stores | Project by Fermilan & Ramos")
        self.root.config(bg="#f0f2f5")
        self.root.focus_force()

        self.bg_img = Image.open("images/try2.jpg")
        self.bg_img = self.bg_img.resize((1350, 700), Image.Resampling.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        self.bg_label = Label(self.root, image=self.bg_img)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Animated Frame with rounded corners effect using canvas
        self.anim_canvas = Canvas(self.root, width=360, height=480, bg="#f0f2f5", highlightthickness=0)
        self.anim_canvas.place(x=320, y=110)
        self.anim_canvas.create_rectangle(15, 15, 345, 465, fill="#f8fafc", outline="#d1d5db", width=2)

        self.anim_frame = Frame(self.root, width=330, height=430, bg="#f8fafc", bd=0)
        self.anim_frame.place(x=335, y=130)

        # Load images for animation (add your images to the list)
        self.animation_images = [
            ImageTk.PhotoImage(Image.open(f"images/anim{i}.jpg").resize((300, 400), Image.Resampling.LANCZOS))
            for i in range(1, 5)  # Change range as per your images
        ]
        self.current_anim_index = 0
        self.anim_label = Label(self.anim_frame, image=self.animation_images[0], bg="#f8fafc", bd=0)
        self.anim_label.place(x=15, y=15)

        # Function to animate swiping images
        def swipe_animation():
            self.current_anim_index = (self.current_anim_index + 1) % len(self.animation_images)
            self.anim_label.config(image=self.animation_images[self.current_anim_index])
            self.root.after(1800, swipe_animation)  # Slightly slower for smoothness

        swipe_animation()

        # Login Card with soft shadow effect
        self.canvas = Canvas(self.root, width=370, height=500, bg="#f0f2f5", highlightthickness=0)
        self.canvas.place(x=710, y=110)
        # Shadow
        self.canvas.create_rectangle(20, 20, 350, 470, fill="#e5e7eb", outline="", width=0)
        # Card
        self.canvas.create_rectangle(10, 10, 340, 460, fill="#f8fafc", outline="#d1d5db", width=2)

        login_frame = Frame(self.root, bg="#f8fafc")
        login_frame.place(x=720, y=120, width=320, height=450)

        # Logo
        try:
            self.logo_img = Image.open("images/logo.png")
            self.logo_img = self.logo_img.resize((60, 60), Image.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(self.logo_img)
            Label(login_frame, image=self.logo_img, bg="#f8fafc").place(x=135, y=18)
        except:
            pass

        title = Label(
            login_frame,
            text="Login",
            font=("Segoe UI", 20, "bold"),
            bg="#f8fafc",
            fg="#2563eb"
        )
        title.place(x=0, y=85, relwidth=1)

        # Username
        self.txt_user = Entry(
            login_frame,
            font=("Segoe UI", 13),
            bg="#e9ecef",  # Softer, lighter background
            fg="#6c757d",  # Muted text color
            relief=FLAT,
            highlightthickness=2,
            highlightbackground="#b6bbc4",
            highlightcolor="#4f8cff",
            insertbackground="#4f8cff"
        )
        self.txt_user.place(x=40, y=140, width=250, height=38)
        self.txt_user.insert(0, "Email")
        self.txt_user.bind("<FocusIn>", self.clear_user_placeholder)
        self.txt_user.bind("<FocusOut>", self.add_user_placeholder)

        # Password
        self.txt_pass = Entry(
            login_frame,
            font=("Segoe UI", 13),
            bg="#e9ecef",
            fg="#6c757d",
            relief=FLAT,
            highlightthickness=2,
            highlightbackground="#b6bbc4",
            highlightcolor="#4f8cff",
            insertbackground="#4f8cff"
        )
        self.txt_pass.place(x=40, y=200, width=250, height=38)
        self.txt_pass.insert(0, "Password")
        self.txt_pass.bind("<FocusIn>", self.clear_pass_placeholder)
        self.txt_pass.bind("<FocusOut>", self.add_pass_placeholder)
        self.show_password = BooleanVar()
        self.show_password.set(False)
        self.chk_show = Checkbutton(
            login_frame,
            text="Show Password",
            variable=self.show_password,
            bg="#f8fafc",
            font=("Segoe UI", 10),
            fg="#4f8cff",
            activebackground="#f8fafc",
            activeforeground="#4f8cff",
            selectcolor="#e9ecef",
            command=self.toggle_password,
            bd=0,
            highlightthickness=0
        )
        self.chk_show.place(x=40, y=245)

        # Forgot password
        lbl_forgot = Label(
            login_frame,
            text="Forgot Password?",
            fg="#4f8cff",
            bg="#f8fafc",
            font=("Segoe UI", 10, "underline"),
            cursor="hand2"
        )
        lbl_forgot.place(x=170, y=245)
        lbl_forgot.bind("<Button-1>", lambda event: self.forgot_password())

        # Login Button
        btn_login = Button(
            login_frame,
            text="Login",
            font=("Segoe UI", 13, "bold"),
            bg="#4f8cff",
            fg="white",
            bd=0,
            activebackground="#2563eb",
            activeforeground="white",
            command=self.login,
            cursor="hand2",
            relief=FLAT,
            highlightthickness=0
        )
        btn_login.place(x=90, y=310, width=150, height=42)
        btn_login.config(
            highlightbackground="#4f8cff",
            highlightcolor="#4f8cff"
        )

    def clear_user_placeholder(self, _):
        if self.txt_user.get() == "Email":
            self.txt_user.delete(0, END)
            self.txt_user.config(fg="#333")

    def add_user_placeholder(self, _):
        if not self.txt_user.get():
            self.txt_user.insert(0, "Email")
            self.txt_user.config(fg="#888")

    def clear_pass_placeholder(self, _):
        if self.txt_pass.get() == "Password":
            self.txt_pass.delete(0, END)
            self.txt_pass.config(show="*" if not self.show_password.get() else "")
            self.txt_pass.config(fg="#333")

    def add_pass_placeholder(self, _):
        if not self.txt_pass.get():
            self.txt_pass.insert(0, "Password")
            self.txt_pass.config(show="")
            self.txt_pass.config(fg="#888")

    def toggle_password(self):
        if self.show_password.get():
            if self.txt_pass.get() != "Password":
                self.txt_pass.config(show="")
        else:
            if self.txt_pass.get() != "Password":
                self.txt_pass.config(show="*")

    def login(self):
        email = self.txt_user.get()
        password = self.txt_pass.get()
        if email in ["", "Email"] or password in ["", "Password"]:
            messagebox.showerror("Error", "All fields are required")
            return

        conn = sqlite3.connect('OOP.db') 
        cursor = conn.cursor()
        cursor.execute("SELECT utype FROM employee WHERE email=? AND pass=?", (email, password))
        result = cursor.fetchone()
        conn.close()

        if result:
            utype = result[0].lower()
            if utype == 'admin':
                messagebox.showinfo("Success", "Admin Login Successful!")
                self.root.destroy()
                root_dash = Tk()
                Interface(root_dash)
                root_dash.mainloop()
                return
            elif utype == 'employee':
                messagebox.showinfo("Success", "Employee Login Successful!")
                self.root.destroy()
                root_bill = Tk()
                BillingClass(root_bill)
                root_bill.mainloop()
                return

        messagebox.showerror("Error", "Invalid Username or Password")

    def forgot_password(self):
        popup = Toplevel(self.root)
        popup.title("Forgot Password")
        popup.geometry("500x220")
        popup.resizable(False, False)
        popup.configure(bg="#f3f6fb")

        # Card-like frame
        card = Frame(popup, bg="#ffffff", bd=0, highlightbackground="#d1d5db", highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor="center", width=460, height=180)

        Label(card, text="🔒 Forgot Password", font=("Segoe UI", 15, "bold"), bg="#ffffff", fg="#2563eb").pack(pady=(18, 4))
        Label(card, text="Enter your registered email:", font=("Segoe UI", 11), bg="#ffffff", fg="#6c757d").pack(pady=(0, 8))
        entry_email = Entry(card, font=("Segoe UI", 12), bg="#f0f4fa", fg="#333", relief=FLAT, highlightthickness=1, highlightbackground="#b6bbc4", insertbackground="#2563eb")
        entry_email.pack(pady=4, padx=28, fill=X)

        def submit_email():
            email = entry_email.get()
            if not email:
                messagebox.showerror("Error", "Please enter your email.", parent=popup)
                return
            conn = sqlite3.connect('OOP.db')
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM employee WHERE email=?", (email,))
            result = cursor.fetchone()
            conn.close()
            if result:
                popup.destroy()
                self.reset_password_window(email)
            else:
                messagebox.showerror("Error", "Email not found.", parent=popup)

        Button(
            card,
            text="Submit",
            command=submit_email,
            font=("Segoe UI", 12, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief=FLAT,
            bd=0,
            highlightthickness=0,
            cursor="hand2"
        ).pack(pady=16)

    def reset_password_window(self, email):
        reset_win = Toplevel(self.root)
        reset_win.title("Reset Password")
        reset_win.geometry("500x300")
        reset_win.resizable(False, False)
        reset_win.configure(bg="#f3f6fb")

        card = Frame(reset_win, bg="#ffffff", bd=0, highlightbackground="#d1d5db", highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor="center", width=460, height=260)

        Label(card, text="🔑 Reset Password", font=("Segoe UI", 15, "bold"), bg="#ffffff", fg="#2563eb").pack(pady=(18, 4))
        Label(card, text="Enter new password:", font=("Segoe UI", 11), bg="#ffffff", fg="#6c757d").pack(pady=(0, 4))
        entry_new_pass = Entry(card, font=("Segoe UI", 12), show="*", bg="#f0f4fa", fg="#333", relief=FLAT, highlightthickness=1, highlightbackground="#b6bbc4", insertbackground="#2563eb")
        entry_new_pass.pack(pady=4, padx=28, fill=X)
        Label(card, text="Confirm new password:", font=("Segoe UI", 11), bg="#ffffff", fg="#6c757d").pack(pady=(12, 4))
        entry_confirm_pass = Entry(card, font=("Segoe UI", 12), show="*", bg="#f0f4fa", fg="#333", relief=FLAT, highlightthickness=1, highlightbackground="#b6bbc4", insertbackground="#2563eb")
        entry_confirm_pass.pack(pady=4, padx=28, fill=X)

        def update_password():
            new_pass = entry_new_pass.get()
            confirm_pass = entry_confirm_pass.get()
            if not new_pass or not confirm_pass:
                messagebox.showerror("Error", "All fields are required.", parent=reset_win)
                return
            if new_pass != confirm_pass:
                messagebox.showerror("Error", "Passwords do not match.", parent=reset_win)
                return
            conn = sqlite3.connect('OOP.db')
            cursor = conn.cursor()
            cursor.execute("UPDATE employee SET pass=? WHERE email=?", (new_pass, email))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Password has been reset successfully.", parent=reset_win)
            reset_win.destroy()

        Button(
            card,
            text="Reset Password",
            command=update_password,
            font=("Segoe UI", 12, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief=FLAT,
            bd=0,
            highlightthickness=0,
            cursor="hand2"
        ).pack(pady=22)

root = Tk()
obj = Login_System(root)
root.mainloop()