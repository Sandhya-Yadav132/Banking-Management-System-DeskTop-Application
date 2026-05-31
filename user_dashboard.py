from tkinter import *
from tkinter import messagebox, simpledialog, ttk
from utils import add_hover_effect

HISTORY_DISPLAY_LIMIT = 15


def open_user_dashboard(bank, acc, root):

    # ==================================================
    # DASHBOARD (FULL WINDOW)
    # ==================================================

    dashboard = root.right_frame

    dashboard.configure(bg="#f1f5f9")

    root.title("User Dashboard — Banking Management System")


    def show_transaction_result(msg):

        if "Successful" not in msg:

            messagebox.showerror(
                "Error",
                msg,
                parent=root
            )


    # ==================================================
    # MAIN FRAME
    # ==================================================

    main_frame = Frame(
        dashboard,
        bg="#f1f5f9"
    )

    main_frame.pack(fill="both", expand=True)


    # ==================================================
    # SIDEBAR
    # ==================================================

    sidebar = Frame(
        main_frame,
        bg="#0f172a"
    )

    sidebar.place(
        relx=0,
        rely=0,
        relwidth=0.22,
        relheight=1
    )


    # ==================================================
    # CONTENT AREA
    # ==================================================

    content = Frame(
        main_frame,
        bg="#f1f5f9"
    )

    content.place(
        relx=0.22,
        rely=0,
        relwidth=0.78,
        relheight=1
    )


    # ==================================================
    # SIDEBAR HEADER
    # ==================================================

    logo = Label(
        sidebar,
        text="🏦",
        bg="#0f172a",
        fg="white",
        font=("Segoe UI", 42)
    )

    logo.pack(anchor="w", padx=35, pady=(35, 10))


    title = Label(
        sidebar,
        text="Banking\nDashboard",
        bg="#0f172a",
        fg="white",
        font=("Segoe UI", 25, "bold"),
        justify="left"
    )

    title.pack(anchor="w", padx=35)


    blue_line = Frame(
        sidebar,
        bg="#3b82f6",
        width=70,
        height=4
    )

    blue_line.pack(anchor="w", padx=35, pady=20)


    user_info = Label(
        sidebar,
        text=f"Welcome,\n{acc.name}",
        bg="#0f172a",
        fg="#cbd5e1",
        font=("Segoe UI", 12),
        justify="left"
    )

    user_info.pack(anchor="w", padx=35)


    # ==================================================
    # FUNCTIONS
    # ==================================================

    def refresh_balance():

        balance_amount.config(
            text=f"₹ {acc.balance}"
        )


    def format_amount_display(txn_type, amount):

        amount_text = f"₹ {amount:.2f}"

        if txn_type in ("Withdraw", "Transfer"):

            return f"- {amount_text}"

        return f"+ {amount_text}"


    def get_filtered_transactions():

        records = bank.get_transactions_for_account(acc.user_id)

        date_filter = filter_date_entry.get().strip()

        if date_filter:

            records = [
                t for t in records
                if t["date"] == date_filter
            ]

        type_filter = filter_type_var.get().strip()

        if type_filter and type_filter != "All Types":

            records = [
                t for t in records
                if t["type"] == type_filter
            ]

        return records


    def refresh_history_list():

        list_inner = getattr(refresh_history_list, "list_inner", None)

        list_canvas = getattr(refresh_history_list, "list_canvas", None)

        if list_inner is None:

            return

        for widget in list_inner.winfo_children():

            widget.destroy()

        records = get_filtered_transactions()

        total_count = len(records)

        if not show_all_var.get():

            records = records[:HISTORY_DISPLAY_LIMIT]

        count_label.config(
            text=f"{len(records)} of {total_count} record(s)"
        )

        column_titles = [
            "Date",
            "Time",
            "Type",
            "Amount",
            "Balance"
        ]

        for col, title in enumerate(column_titles):

            Label(
                list_inner,
                text=title,
                bg="#f1f5f9",
                fg="#0f172a",
                font=("Segoe UI", 10, "bold"),
                anchor="center"
            ).grid(
                row=0,
                column=col,
                padx=6,
                pady=10,
                sticky="ew"
            )

        for col in range(len(column_titles)):

            list_inner.grid_columnconfigure(col, weight=1, uniform="history_col")

        if not records:

            Label(
                list_inner,
                text="No transactions found.",
                bg="white",
                fg="#64748b",
                font=("Segoe UI", 11)
            ).grid(
                row=1,
                column=0,
                columnspan=5,
                pady=30
            )

            list_inner.update_idletasks()

            if list_canvas is not None:

                list_canvas.configure(scrollregion=list_canvas.bbox("all"))

            return

        for index, txn in enumerate(records):

            row_num = index + 1

            row_bg = "#ffffff" if index % 2 == 0 else "#f8fafc"

            txn_type = txn["type"]

            amount_color = (
                "#16a34a"
                if txn_type in ("Deposit", "Balance Update")
                else "#dc2626"
            )

            values = [
                txn["date"],
                txn["time"],
                txn_type,
                format_amount_display(txn_type, txn["amount"]),
                f"₹ {txn['balance']:.2f}"
            ]

            for col, value in enumerate(values):

                Label(
                    list_inner,
                    text=value,
                    bg=row_bg,
                    fg=amount_color if col == 3 else "#0f172a",
                    font=("Segoe UI", 10, "bold" if col == 3 else "normal"),
                    anchor="center"
                ).grid(
                    row=row_num,
                    column=col,
                    padx=6,
                    pady=8,
                    sticky="ew"
                )

        list_inner.update_idletasks()

        if list_canvas is not None:

            list_canvas.configure(scrollregion=list_canvas.bbox("all"))
            list_canvas.yview_moveto(0)


    # ---------------- DEPOSIT ----------------

    def deposit():

        amount = simpledialog.askinteger(
            "Deposit",
            "Enter Amount",
            parent=root
        )

        if amount is None:

            return

        msg = acc.deposit(amount)

        if msg == "Deposit Successful":

            bank.add_transaction(
                acc.user_id,
                "Deposit",
                amount,
                acc.balance
            )

        bank.save_accounts()

        refresh_balance()

        show_transaction_result(msg)

        refresh_history_list()


    # ---------------- WITHDRAW ----------------

    def withdraw():

        amount = simpledialog.askinteger(
            "Withdraw",
            "Enter Amount",
            parent=root
        )

        if amount is None:

            return

        msg = acc.withdraw(amount)

        if msg == "Withdraw Successful":

            bank.add_transaction(
                acc.user_id,
                "Withdraw",
                amount,
                acc.balance
            )

        bank.save_accounts()

        refresh_balance()

        show_transaction_result(msg)

        refresh_history_list()


    # ---------------- TRANSFER ----------------

    def transfer():

        receiver_id = simpledialog.askinteger(
            "Transfer",
            "Enter Receiver ID",
            parent=root
        )

        if receiver_id is None:

            return

        if receiver_id not in bank.accounts:

            messagebox.showerror(
                "Error",
                "Account Not Found",
                parent=root
            )

            return

        receiver = bank.accounts[receiver_id]

        confirm = messagebox.askyesno(
            "Confirm Receiver",
            f"Transfer To:\n\n"
            f"Name : {receiver.name}\n"
            f"ID : {receiver.user_id}",
            parent=root
        )

        if not confirm:

            return

        amount = simpledialog.askinteger(
            "Transfer",
            "Enter Amount",
            parent=root
        )

        if amount is None:

            return

        msg = acc.transaction(
            bank.accounts,
            receiver_id,
            amount
        )

        if "Successful" in msg:

            bank.add_transaction(
                acc.user_id,
                "Transfer",
                amount,
                acc.balance
            )

            bank.add_transaction(
                receiver_id,
                "Balance Update",
                amount,
                receiver.balance
            )

        bank.save_accounts()

        refresh_balance()

        show_transaction_result(msg)

        refresh_history_list()


    # ---------------- VIEW ACCOUNT ----------------

    def view_account():

        show_dashboard_home()

        for widget in body.winfo_children():

            if getattr(widget, "_overlay", False):

                widget.destroy()

        overlay = Frame(
            body,
            bg="#f1f5f9"
        )

        overlay._overlay = True

        overlay.place(
            relx=0,
            rely=0,
            relwidth=1,
            relheight=1
        )


        container = Frame(
            overlay,
            bg="white",
            highlightbackground="#dbeafe",
            highlightthickness=2
        )

        container.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            relwidth=0.55,
            relheight=0.75
        )


        # =========================
        # ICON
        # =========================

        icon = Label(
            container,
            text="👤",
            bg="white",
            font=("Segoe UI", 40)
        )

        icon.pack(pady=(20, 10))


        # =========================
        # TITLE
        # =========================

        profile_title = Label(
            container,
            text="Account Details",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 20, "bold")
        )

        profile_title.pack(pady=(0, 20))


        # =========================
        # DETAILS
        # =========================

        details = [
            ("Account Holder", acc.name),
            ("Account Number", acc.user_id),
            ("Mobile Number", acc.mobile_number),
            ("Address", acc.address or "N/A"),
            ("Balance", f"₹ {acc.balance}")
        ]

        if acc.dob:

            details.append(("DOB", acc.dob))


        for label_text, value in details:

            row = Frame(
                container,
                bg="white"
            )

            row.pack(
                fill="x",
                padx=35,
                pady=8
            )

            label = Label(
                row,
                text=label_text,
                bg="white",
                fg="#475569",
                font=("Segoe UI", 11, "bold")
            )

            label.pack(side="left")


            value_label = Label(
                row,
                text=value,
                bg="white",
                fg="#0f172a",
                font=("Segoe UI", 11)
            )

            value_label.pack(side="right")


        # =========================
        # CLOSE BUTTON
        # =========================

        close_btn = Button(
            container,
            text="Back to Dashboard",
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=8,
            command=overlay.destroy
        )

        close_btn.pack(pady=25)

        add_hover_effect(close_btn)


    # ---------------- LOGOUT ----------------

    def logout():

        root.show_home()


    # ==================================================
    # SIDEBAR BUTTONS
    # ==================================================

    button_frame = Frame(
        sidebar,
        bg="#0f172a"
    )

    button_frame.pack(pady=(60, 0))


    def sidebar_button(text, color, command):

        btn = Button(
            button_frame,
            text=text,
            width=22,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            pady=12,
            command=command
        )

        btn.pack(pady=12)

        add_hover_effect(btn)

        return btn


    # ==================================================
    # TOPBAR
    # ==================================================

    topbar = Frame(
        content,
        bg="white",
        height=80
    )

    topbar.pack(fill="x")

    topbar.pack_propagate(False)


    top_title = Label(
        topbar,
        text="User Banking Dashboard",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 22, "bold")
    )

    top_title.pack(side="left", padx=35, pady=20)


    profile_btn = Button(
        topbar,
        text="My Account",
        bg="white",
        fg="#2563eb",
        activebackground="white",
        activeforeground="#1d4ed8",
        font=("Segoe UI", 11, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        command=view_account
    )

    profile_btn.pack(side="right", padx=30)


    body = Frame(
        content,
        bg="#f1f5f9"
    )

    body.pack(fill="both", expand=True)


    home_view = Frame(
        body,
        bg="#f1f5f9"
    )

    home_view.pack(fill="both", expand=True)


    history_view = Frame(
        body,
        bg="#f1f5f9"
    )


    def show_dashboard_home():

        for widget in body.winfo_children():

            if getattr(widget, "_overlay", False):

                widget.destroy()

        history_view.pack_forget()

        home_view.pack(fill="both", expand=True)

        top_title.config(text="User Banking Dashboard")


    def show_transaction_history():

        for widget in body.winfo_children():

            if getattr(widget, "_overlay", False):

                widget.destroy()

        home_view.pack_forget()

        history_view.pack(fill="both", expand=True)

        top_title.config(text="Transaction History")

        refresh_history_list()


    sidebar_button(
        "👤  View Account",
        "#2563eb",
        view_account
    )

    sidebar_button(
        "📋  Transaction History",
        "#0ea5e9",
        show_transaction_history
    )

    sidebar_button(
        "🏠  Dashboard Home",
        "#64748b",
        show_dashboard_home
    )

    sidebar_button(
        "🚪  Logout",
        "#ef4444",
        logout
    )


    # ==================================================
    # DASHBOARD CARDS
    # ==================================================

    cards_frame = Frame(
        home_view,
        bg="#f1f5f9"
    )

    cards_frame.pack(pady=30)


    def create_card(parent, title, value, color):

        card = Frame(
            parent,
            bg="white",
            width=280,
            height=180,
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        card.pack(side="left", padx=18)

        card.pack_propagate(False)


        title_label = Label(
            card,
            text=title,
            bg="white",
            fg="#64748b",
            font=("Segoe UI", 12)
        )

        title_label.pack(pady=(35, 12))


        value_label = Label(
            card,
            text=value,
            bg="white",
            fg=color,
            font=("Segoe UI", 24, "bold")
        )

        value_label.pack()


        return value_label


    # ==================================================
    # CARDS
    # ==================================================

    create_card(
        cards_frame,
        "Account Holder",
        acc.name,
        "#0f172a"
    )

    create_card(
        cards_frame,
        "User ID",
        acc.user_id,
        "#2563eb"
    )

    balance_amount = create_card(
        cards_frame,
        "Total Balance",
        f"₹ {acc.balance}",
        "#16a34a"
    )


    # ==================================================
    # QUICK ACTIONS
    # ==================================================

    quick_frame = Frame(
        home_view,
        bg="#f1f5f9"
    )

    quick_frame.pack()


    quick_title = Label(
        quick_frame,
        text="Quick Banking Services",
        bg="#f1f5f9",
        fg="#0f172a",
        font=("Segoe UI", 22, "bold")
    )

    quick_title.pack(pady=(5, 25))


    action_frame = Frame(
        quick_frame,
        bg="#f1f5f9"
    )

    action_frame.pack()


    # ==================================================
    # ACTION BUTTON DESIGN
    # ==================================================

    def quick_action(text, bg_color, command):

        btn = Button(
            action_frame,
            text=text,
            width=17,
            height=5,
            bg=bg_color,
            fg="white",
            activebackground=bg_color,
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            justify="center",
            command=command
        )

        btn.pack(
            side="left",
            padx=20
        )

        add_hover_effect(btn)

        return btn


    # ==================================================
    # QUICK ACTION BUTTONS
    # ==================================================

    quick_action(
        "📥\nDeposit Money",
        "#16a34a",
        deposit
    )

    quick_action(
        "📤\nWithdraw Money",
        "#f97316",
        withdraw
    )

    quick_action(
        "🔄\nTransfer Money",
        "#7c3aed",
        transfer
    )


    # ==================================================
    # BOTTOM PANEL
    # ==================================================

    bottom_panel = Frame(
        home_view,
        bg="white",
        highlightbackground="#e2e8f0",
        highlightthickness=1
    )

    bottom_panel.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=35
    )


    panel_title = Label(
        bottom_panel,
        text="Secure Banking Services",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 24, "bold")
    )

    panel_title.pack(pady=(35, 10))


    panel_subtitle = Label(
        bottom_panel,
        text="Fast, Secure and Reliable Banking Experience.",
        bg="white",
        fg="#64748b",
        font=("Segoe UI", 12)
    )

    panel_subtitle.pack()


    line = Frame(
        bottom_panel,
        bg="#2563eb",
        width=90,
        height=4
    )

    line.pack(pady=22)


    features = [
        "✔  Instant Transactions",
        "✔  Secure Account Protection",
        "✔  Real-Time Balance Updates",
        "✔  Trusted Banking System"
    ]


    for item in features:

        feature = Label(
            bottom_panel,
            text=item,
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 13)
        )

        feature.pack(pady=5)


    footer = Label(
        bottom_panel,
        text="© 2026 Banking Management System",
        bg="white",
        fg="#94a3b8",
        font=("Segoe UI", 10)
    )

    footer.pack(side="bottom", pady=20)


    # ==================================================
    # TRANSACTION HISTORY VIEW
    # ==================================================

    show_all_var = BooleanVar(value=False)

    history_header = Frame(
        history_view,
        bg="#f1f5f9"
    )

    history_header.pack(fill="x", padx=35, pady=(15, 5))

    Label(
        history_header,
        text="Your recent banking activity",
        bg="#f1f5f9",
        fg="#64748b",
        font=("Segoe UI", 11)
    ).pack(anchor="w")


    filter_bar = Frame(
        history_view,
        bg="white",
        highlightbackground="#e2e8f0",
        highlightthickness=1
    )

    filter_bar.pack(fill="x", padx=35, pady=10)

    filter_inner = Frame(filter_bar, bg="white")

    filter_inner.pack(fill="x", padx=15, pady=(12, 6))

    count_label = Label(
        filter_bar,
        text="",
        bg="white",
        fg="#64748b",
        font=("Segoe UI", 10)
    )

    count_label.pack(anchor="w", padx=15, pady=(0, 10))

    Label(
        filter_inner,
        text="Search date",
        bg="white",
        fg="#475569",
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=0, sticky="w", padx=(0, 8))

    filter_date_entry = Entry(
        filter_inner,
        width=14,
        font=("Segoe UI", 10),
        relief="solid",
        bd=1
    )

    filter_date_entry.grid(row=0, column=1, padx=(0, 20))

    Label(
        filter_inner,
        text="Type",
        bg="white",
        fg="#475569",
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=2, sticky="w", padx=(0, 8))

    filter_type_var = StringVar(value="All Types")

    filter_type_menu = ttk.Combobox(
        filter_inner,
        textvariable=filter_type_var,
        values=[
            "All Types",
            "Deposit",
            "Withdraw",
            "Transfer",
            "Balance Update"
        ],
        state="readonly",
        width=16,
        font=("Segoe UI", 10)
    )

    filter_type_menu.grid(row=0, column=3, padx=(0, 12))

    def apply_filters():

        refresh_history_list()

    def clear_filters():

        filter_date_entry.delete(0, END)

        filter_type_var.set("All Types")

        refresh_history_list()

    apply_btn = Button(
        filter_inner,
        text="Apply",
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=6,
        command=apply_filters
    )

    apply_btn.grid(row=0, column=4, padx=6)

    add_hover_effect(apply_btn)

    clear_btn = Button(
        filter_inner,
        text="Clear",
        bg="#64748b",
        fg="white",
        activebackground="#475569",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=6,
        command=clear_filters
    )

    clear_btn.grid(row=0, column=5, padx=6)

    add_hover_effect(clear_btn)

    refresh_btn = Button(
        filter_inner,
        text="Refresh",
        bg="#16a34a",
        fg="white",
        activebackground="#15803d",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=6,
        command=refresh_history_list
    )

    refresh_btn.grid(row=0, column=6, padx=6)

    add_hover_effect(refresh_btn)

    show_all_check = Checkbutton(
        filter_inner,
        text="Show all transactions",
        variable=show_all_var,
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 10),
        activebackground="white",
        command=refresh_history_list
    )

    show_all_check.grid(row=0, column=7, padx=12)


    table_container = Frame(
        history_view,
        bg="white",
        highlightbackground="#e2e8f0",
        highlightthickness=1
    )

    table_container.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=(0, 25)
    )

    list_canvas = Canvas(
        table_container,
        bg="white",
        highlightthickness=0
    )

    list_canvas.pack(side="left", fill="both", expand=True)

    list_scroll = Scrollbar(
        table_container,
        command=list_canvas.yview
    )

    list_scroll.pack(side="right", fill="y")

    list_canvas.configure(yscrollcommand=list_scroll.set)

    list_inner = Frame(list_canvas, bg="white")

    list_window = list_canvas.create_window(
        (0, 0),
        window=list_inner,
        anchor="nw"
    )

    def resize_history_list(event):

        list_canvas.itemconfig(list_window, width=event.width)

        list_canvas.configure(scrollregion=list_canvas.bbox("all"))

    def scroll_history(event):

        if event.delta:

            list_canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        elif event.num == 4:

            list_canvas.yview_scroll(-1, "units")

        elif event.num == 5:

            list_canvas.yview_scroll(1, "units")

    list_inner.bind("<Configure>", resize_history_list)

    list_canvas.bind("<Configure>", resize_history_list)

    list_canvas.bind("<Enter>", lambda e: list_canvas.focus_set())

    list_canvas.bind("<MouseWheel>", scroll_history)

    list_canvas.bind("<Button-4>", scroll_history)

    list_canvas.bind("<Button-5>", scroll_history)

    refresh_history_list.list_inner = list_inner

    refresh_history_list.list_canvas = list_canvas
