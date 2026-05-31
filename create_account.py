from tkinter import *
from tkinter import messagebox

from backend import Bank
from utils import add_hover_effect


def open_create_account(bank, root):

    parent = root.right_frame

    parent.configure(bg="#f8fafc")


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
        relheight=0.88
    )


    title = Label(
        container,
        text="Create Account",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 24, "bold")
    )

    title.pack(pady=(22, 4))


    subtitle = Label(
        container,
        text="Fill in your details to continue",
        bg="white",
        fg="#64748b",
        font=("Segoe UI", 11)
    )

    subtitle.pack()


    blue_line = Frame(
        container,
        bg="#2563eb",
        width=70,
        height=3
    )

    blue_line.pack(pady=12)


    form_frame = Frame(container, bg="white")

    form_frame.pack(fill="both", expand=True, padx=50, pady=(0, 5))


    def add_field(label_text, widget_builder):

        Label(
            form_frame,
            text=label_text,
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w")

        widget = widget_builder()

        widget.pack(fill="x", pady=(5, 12))

        return widget


    name_entry = add_field(
        "Full Name",
        lambda: Entry(
            form_frame,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )
    )

    mobile_entry = add_field(
        "Mobile Number",
        lambda: Entry(
            form_frame,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )
    )

    Label(
        form_frame,
        text="Address",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w")

    address_entry = Text(
        form_frame,
        height=3,
        font=("Segoe UI", 12),
        relief="solid",
        bd=1,
        wrap="word"
    )

    address_entry.pack(fill="x", pady=(5, 12))

    password_entry = add_field(
        "Password",
        lambda: Entry(
            form_frame,
            show="*",
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )
    )

    Label(
        form_frame,
        text="Confirm Password",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w")

    confirm_entry = Entry(
        form_frame,
        show="*",
        font=("Segoe UI", 12),
        relief="solid",
        bd=1
    )

    confirm_entry.pack(fill="x", pady=(5, 2))

    confirm_msg = Label(
        form_frame,
        text="",
        bg="white",
        fg="#dc2626",
        font=("Segoe UI", 10),
        anchor="w"
    )

    confirm_msg.pack(fill="x", pady=(0, 10))

    balance_entry = add_field(
        "Initial Balance",
        lambda: Entry(
            form_frame,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )
    )


    def get_address():

        return address_entry.get("1.0", END).strip()


    def show_confirm_message(message, is_error=True):

        confirm_msg.config(
            text=message,
            fg="#dc2626" if is_error else "#16a34a"
        )


    def check_name(event):

        name = name_entry.get().strip()

        if name == "":

            return

        result = bank.validate_name(name)

        if result != True:

            messagebox.showerror("Error", result)

            name_entry.focus()


    def check_password(event):

        password = password_entry.get()

        if password == "":

            return

        result = bank.validate_password(password)

        if result != True:

            messagebox.showerror("Error", result)

            password_entry.focus()


    def check_confirm_password(event=None):

        password = password_entry.get()

        confirm = confirm_entry.get()

        if confirm == "":

            show_confirm_message("")

            return

        result = bank.validate_confirm_password(password, confirm)

        if result != True:

            show_confirm_message(result)

            confirm_entry.focus()

        else:

            show_confirm_message("Passwords match", is_error=False)


    def check_mobile(event):

        mobile = mobile_entry.get().strip()

        if mobile == "":

            return

        result = bank.validate_mobile(mobile)

        if result != True:

            messagebox.showerror("Error", result)

            mobile_entry.focus()


    def check_address(event):

        address = get_address()

        if address == "":

            return

        result = bank.validate_address(address)

        if result != True:

            messagebox.showerror("Error", result)

            address_entry.focus()


    def check_balance(event):

        balance_text = balance_entry.get().strip()

        if balance_text == "":

            return

        result = bank.validate_initial_balance(balance_text)

        if isinstance(result, str):

            messagebox.showerror("Error", result)

            balance_entry.focus()


    name_entry.bind("<FocusOut>", check_name)

    mobile_entry.bind("<FocusOut>", check_mobile)

    address_entry.bind("<FocusOut>", check_address)

    password_entry.bind("<FocusOut>", check_password)

    confirm_entry.bind("<FocusOut>", check_confirm_password)

    balance_entry.bind("<FocusOut>", check_balance)


    def create_account():

        name = name_entry.get().title().strip()

        mobile = mobile_entry.get().strip()

        address = get_address()

        password = password_entry.get()

        confirm_password = confirm_entry.get()

        balance_text = balance_entry.get().strip()

        if name == "":

            messagebox.showerror("Error", "Full Name is Required")

            name_entry.focus()

            return

        if mobile == "":

            messagebox.showerror("Error", "Mobile Number is Required")

            mobile_entry.focus()

            return

        if address == "":

            messagebox.showerror("Error", "Address is Required")

            address_entry.focus()

            return

        if password == "":

            messagebox.showerror("Error", "Password is Required")

            password_entry.focus()

            return

        if confirm_password == "":

            messagebox.showerror("Error", "Confirm Password is Required")

            confirm_entry.focus()

            return

        if balance_text == "":

            messagebox.showerror(
                "Error",
                "Initial Balance must be 0.00 or greater."
            )

            balance_entry.focus()

            return

        validations = [
            (bank.validate_name(name), name_entry),
            (bank.validate_mobile(mobile), mobile_entry),
            (bank.validate_address(address), address_entry),
            (bank.validate_password(password), password_entry),
            (bank.validate_confirm_password(password, confirm_password), confirm_entry),
            (bank.validate_initial_balance(balance_text), balance_entry),
        ]

        for result, widget in validations:

            if result != True:

                if widget == confirm_entry:

                    show_confirm_message(result)

                else:

                    messagebox.showerror("Error", result)

                widget.focus()

                return

        show_confirm_message("Passwords match", is_error=False)

        initial_balance = bank.validate_initial_balance(balance_text)

        user_ids = []

        for acc in bank.accounts.values():

            if acc.role == "user":

                user_ids.append(acc.user_id)

        new_id = max(user_ids) + 1 if user_ids else 2001

        acc = Bank(
            new_id,
            name,
            password,
            mobile,
            "",
            balance=float(initial_balance),
            address=address
        )

        bank.accounts[new_id] = acc

        bank.save_accounts()

        if initial_balance > 0:

            bank.add_transaction(
                new_id,
                "Deposit",
                initial_balance,
                acc.balance
            )

        messagebox.showinfo(
            "Success",
            f"Account Created\nAccount Number : {new_id}"
        )

        root.show_home()


    def exit_window():

        root.show_home()


    name_entry.bind("<Return>", lambda e: mobile_entry.focus())

    mobile_entry.bind("<Return>", lambda e: address_entry.focus())

    address_entry.bind("<Return>", lambda e: password_entry.focus())

    password_entry.bind("<Return>", lambda e: confirm_entry.focus())

    confirm_entry.bind("<Return>", lambda e: balance_entry.focus())

    balance_entry.bind("<Return>", lambda e: create_account())


    button_frame = Frame(container, bg="white")

    button_frame.pack(pady=(5, 18))

    create_btn = Button(
        button_frame,
        text="Create Account",
        width=15,
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        pady=8,
        command=create_account
    )

    create_btn.grid(row=0, column=0, padx=10)

    add_hover_effect(create_btn)

    exit_btn = Button(
        button_frame,
        text="Back",
        width=15,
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

    name_entry.focus()
