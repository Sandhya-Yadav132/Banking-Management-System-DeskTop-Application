from tkinter import *
from tkinter import messagebox

from utils import add_hover_effect


def open_login(bank, root):

    parent = root.right_frame

    parent.configure(bg="#f8fafc")


    # ==================================================
    # LOGIN CARD
    # ==================================================

    container = Frame(
        parent,
        bg="white",
        highlightbackground="#e2e8f0",
        highlightthickness=1
    )

    container.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        relwidth=0.68,
        relheight=0.78
    )


    # ==================================================
    # TITLE
    # ==================================================

    title = Label(
        container,
        text="Welcome",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 26, "bold")
    )

    title.pack(pady=(35, 5))


    # ==================================================
    # SUBTITLE
    # ==================================================

    subtitle = Label(
        container,
        text="Login to continue",
        bg="white",
        fg="#64748b",
        font=("Segoe UI", 11)
    )

    subtitle.pack()


    # ==================================================
    # BLUE LINE
    # ==================================================

    blue_line = Frame(
        container,
        bg="#2563eb",
        width=70,
        height=3
    )

    blue_line.pack(pady=20)


    # ==================================================
    # FORM AREA
    # ==================================================

    form_frame = Frame(
        container,
        bg="white"
    )

    form_frame.pack(fill="x", padx=50)


    # ==================================================
    # USER ID LABEL
    # ==================================================

    user_label = Label(
        form_frame,
        text="User ID",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 11, "bold")
    )

    user_label.pack(anchor="w")


    # ==================================================
    # USER ID ENTRY
    # ==================================================

    user_entry = Entry(
        form_frame,
        width=28,
        font=("Segoe UI", 12),
        relief="solid",
        bd=1
    )

    user_entry.pack(fill="x", pady=(5, 15), ipady=7)


    # ==================================================
    # PASSWORD LABEL
    # ==================================================

    password_label = Label(
        form_frame,
        text="Password",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 11, "bold")
    )

    password_label.pack(anchor="w")


    # ==================================================
    # PASSWORD ENTRY
    # ==================================================

    password_entry = Entry(
        form_frame,
        width=28,
        show="*",
        font=("Segoe UI", 12),
        relief="solid",
        bd=1
    )

    password_entry.pack(fill="x", pady=(5, 20), ipady=7)


    # ==================================================
    # LOGIN FUNCTION
    # ==================================================

    def login():

        user_id = user_entry.get().strip()

        password = password_entry.get()

        # ---------- EMPTY FIELD VALIDATION ----------

        if user_id == "":

            messagebox.showerror(
                "Error",
                "User ID is Required"
            )

            user_entry.focus()

            return

        if password == "":

            messagebox.showerror(
                "Error",
                "Password is Required"
            )

            password_entry.focus()

            return

        # ---------- USER ID VALIDATION ----------

        if not user_id.isdigit():

            messagebox.showerror(
                "Error",
                "Please enter valid User ID"
            )

            user_entry.delete(0, END)

            user_entry.focus()

            return

        user_id = int(user_id)

        # ---------- ACCOUNT CHECK ----------

        if user_id not in bank.accounts:

            messagebox.showerror(
                "Error",
                "Account Not Found"
            )

            user_entry.delete(0, END)

            user_entry.focus()

            return

        acc = bank.accounts[user_id]

        # ---------- PASSWORD CHECK ----------

        if acc.check_password(password):

            # ---------- CLEAR FIELDS ----------

            user_entry.delete(0, END)

            password_entry.delete(0, END)

            # ---------- OPEN DASHBOARD ----------

            if acc.role == "admin":

                root.show_admin_dashboard(acc)

            else:

                root.show_user_dashboard(acc)

        else:

            messagebox.showerror(
                "Error",
                "Wrong Password"
            )

            password_entry.delete(0, END)

            password_entry.focus()


    # ==================================================
    # EXIT FUNCTION
    # ==================================================

    def exit_window():

        root.show_home()


    # ==================================================
    # ENTER KEY NAVIGATION
    # ==================================================

    def move_to_password(event):

        user_id = user_entry.get().strip()

        if user_id == "":

            messagebox.showerror(
                "Error",
                "User ID is Required"
            )

            user_entry.focus()

            return

        if not user_id.isdigit():

            messagebox.showerror(
                "Error",
                "Please enter valid User ID"
            )

            user_entry.delete(0, END)

            user_entry.focus()

            return

        user_id = int(user_id)

        if user_id not in bank.accounts:

            messagebox.showerror(
                "Error",
                "Account Not Found"
            )

            user_entry.delete(0, END)

            user_entry.focus()

            return

        password_entry.focus()


    # ==================================================
    # ENTER KEY BINDS
    # ==================================================

    user_entry.bind(
        "<Return>",
        move_to_password
    )

    password_entry.bind(
        "<Return>",
        lambda event: login()
    )


    # ==================================================
    # BUTTON FRAME
    # ==================================================

    button_frame = Frame(
        container,
        bg="white"
    )

    button_frame.pack(pady=(10, 25))


    # ==================================================
    # LOGIN BUTTON
    # ==================================================

    login_btn = Button(
        button_frame,
        text="Login",
        width=12,
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        pady=8,
        command=login
    )

    login_btn.grid(row=0, column=0, padx=10)

    add_hover_effect(login_btn)


    # ==================================================
    # EXIT BUTTON
    # ==================================================

    exit_btn = Button(
        button_frame,
        text="Back",
        width=12,
        bg="#ef4444",
        fg="white",
        activebackground="#dc2626",
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        pady=8,
        command=exit_window
    )

    exit_btn.grid(row=0, column=1, padx=10)

    add_hover_effect(exit_btn)

    user_entry.focus()
