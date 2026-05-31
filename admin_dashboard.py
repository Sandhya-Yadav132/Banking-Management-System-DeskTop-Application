from tkinter import *
from tkinter import messagebox, ttk
from utils import add_hover_effect


def open_admin_dashboard(bank, acc, root):

    # ==================================================
    # DASHBOARD (FULL WINDOW)
    # ==================================================

    dashboard = root.right_frame

    dashboard.configure(bg="#f1f5f9")

    root.title("Admin Dashboard — Banking Management System")


    # ==================================================
    # MAIN FRAME
    # ==================================================

    main_frame = Frame(
        dashboard,
        bg="#f1f5f9"
    )

    main_frame.pack(fill="both", expand=True)


    # ==================================================
    # LEFT PANEL
    # ==================================================

    left_panel = Frame(
        main_frame,
        bg="white",
        width=340
    )

    left_panel.pack(
        side="left",
        fill="y"
    )

    left_panel.pack_propagate(False)


    # ==================================================
    # RIGHT PANEL
    # ==================================================

    right_panel = Frame(
        main_frame,
        bg="#f8fafc"
    )

    right_panel.pack(
        side="right",
        fill="both",
        expand=True
    )


    def clear_right_panel():

        for widget in right_panel.winfo_children():

            widget.destroy()


    # ==================================================
    # LEFT HEADER
    # ==================================================

    logo = Label(
        left_panel,
        text="🛡️",
        bg="white",
        fg="#2563eb",
        font=("Segoe UI", 45)
    )

    logo.pack(pady=(35, 10))


    title = Label(
        left_panel,
        text="Admin Control Panel",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 24, "bold")
    )

    title.pack()


    subtitle = Label(
        left_panel,
        text="Manage users and monitor\nbanking activities easily.",
        bg="white",
        fg="#64748b",
        font=("Segoe UI", 11),
        justify="center"
    )

    subtitle.pack(pady=12)


    line = Frame(
        left_panel,
        bg="#2563eb",
        width=90,
        height=4
    )

    line.pack(pady=10)


    # ==================================================
    # BUTTON FRAME
    # ==================================================

    button_frame = Frame(
        left_panel,
        bg="white"
    )

    button_frame.pack(pady=40)


    # ==================================================
    # FUNCTIONS
    # ==================================================

    # ---------------- VIEW PROFILE ----------------

    def view_profile():

        clear_right_panel()

        topbar = Frame(
            right_panel,
            bg="white",
            height=80
        )

        topbar.pack(fill="x")

        topbar.pack_propagate(False)

        Label(
            topbar,
            text="Administrator Profile",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 22, "bold")
        ).pack(side="left", padx=35, pady=20)

        back_btn = Button(
            topbar,
            text="← Back to Dashboard",
            bg="#64748b",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=show_admin_home
        )

        back_btn.pack(side="right", padx=30)

        add_hover_effect(back_btn)

        body = Frame(
            right_panel,
            bg="#f8fafc"
        )

        body.pack(fill="both", expand=True)

        container = Frame(
            body,
            bg="white",
            highlightbackground="#dbeafe",
            highlightthickness=2
        )

        container.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            relwidth=0.55,
            relheight=0.7
        )

        Label(
            container,
            text="👨‍💼",
            bg="white",
            fg="#2563eb",
            font=("Segoe UI", 45)
        ).pack(pady=(25, 10))

        Label(
            container,
            text="Administrator Profile",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=(0, 20))

        details = [
            ("Admin Name", acc.name),
            ("Admin ID", acc.user_id),
            ("Mobile Number", getattr(acc, "mobile_number", "N/A")),
            ("Address", getattr(acc, "address", "N/A") or "N/A"),
            ("DOB", getattr(acc, "dob", "N/A") or "N/A"),
            ("Role", acc.role.title())
        ]

        for label_text, value in details:

            row = Frame(container, bg="white")

            row.pack(fill="x", padx=35, pady=8)

            Label(
                row,
                text=label_text,
                bg="white",
                fg="#475569",
                font=("Segoe UI", 10, "bold")
            ).pack(side="left")

            Label(
                row,
                text=value,
                bg="white",
                fg="#0f172a",
                font=("Segoe UI", 10)
            ).pack(side="right")


    # ---------------- VIEW USERS ----------------

    def view_users():

        clear_right_panel()

        topbar = Frame(
            right_panel,
            bg="white",
            height=80
        )

        topbar.pack(fill="x")

        topbar.pack_propagate(False)

        Label(
            topbar,
            text="Registered Users",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 22, "bold")
        ).pack(side="left", padx=35, pady=20)

        back_btn = Button(
            topbar,
            text="← Back to Dashboard",
            bg="#64748b",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=show_admin_home
        )

        back_btn.pack(side="right", padx=30)

        add_hover_effect(back_btn)

        output_frame = Frame(
            right_panel,
            bg="white",
            highlightbackground="#cbd5e1",
            highlightthickness=1
        )

        output_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=35
        )

        scrollbar = Scrollbar(output_frame)

        scrollbar.pack(side="right", fill="y")

        output = Text(
            output_frame,
            bg="white",
            fg="#0f172a",
            font=("Consolas", 11),
            bd=0,
            yscrollcommand=scrollbar.set,
            padx=20,
            pady=20
        )

        output.pack(fill="both", expand=True)

        scrollbar.config(command=output.yview)

        found = False

        for user in bank.accounts.values():

            if user.role == "user":

                found = True

                output.insert(
                    END,
                    f"{'='*55}\n"
                    f"USER ID       : {user.user_id}\n"
                    f"NAME          : {user.name}\n"
                    f"BALANCE       : ₹ {user.balance}\n"
                    f"MOBILE NUMBER : {user.mobile_number}\n"
                    f"ADDRESS       : {getattr(user, 'address', 'N/A')}\n"
                    f"DOB           : {user.dob or 'N/A'}\n"
                    f"ROLE          : {user.role}\n"
                    f"{'='*55}\n\n"
                )

        if not found:

            output.insert(END, "No Users Found")


    # ---------------- SEARCH USER ----------------

    def search_user():

        clear_right_panel()

        topbar = Frame(
            right_panel,
            bg="white",
            height=80
        )

        topbar.pack(fill="x")

        topbar.pack_propagate(False)

        Label(
            topbar,
            text="Search Accounts",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 22, "bold")
        ).pack(side="left", padx=35, pady=20)

        back_btn = Button(
            topbar,
            text="← Back to Dashboard",
            bg="#64748b",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=show_admin_home
        )

        back_btn.pack(side="right", padx=30)

        add_hover_effect(back_btn)

        search_panel = Frame(
            right_panel,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        search_panel.pack(fill="x", padx=35, pady=(15, 10))

        search_inner = Frame(search_panel, bg="white")

        search_inner.pack(fill="x", padx=20, pady=18)

        Label(
            search_inner,
            text="Search by Account Number or Customer Name",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 12, "bold")
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 8))

        Label(
            search_inner,
            text="Examples: 2001  |  sandhya  |  Rahul Verma",
            bg="white",
            fg="#64748b",
            font=("Segoe UI", 10)
        ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 12))

        search_entry = Entry(
            search_inner,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )

        search_entry.grid(row=2, column=0, sticky="ew", padx=(0, 10), ipady=6)

        search_inner.grid_columnconfigure(0, weight=1)

        results_summary = Label(
            right_panel,
            text="",
            bg="#f8fafc",
            fg="#2563eb",
            font=("Segoe UI", 11, "bold"),
            anchor="w"
        )

        results_summary.pack(fill="x", padx=35, pady=(0, 5))

        results_container = Frame(
            right_panel,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        results_container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 25)
        )

        results_canvas = Canvas(
            results_container,
            bg="white",
            highlightthickness=0
        )

        results_canvas.pack(side="left", fill="both", expand=True)

        results_scroll = Scrollbar(
            results_container,
            command=results_canvas.yview
        )

        results_scroll.pack(side="right", fill="y")

        results_canvas.configure(yscrollcommand=results_scroll.set)

        results_inner = Frame(results_canvas, bg="white")

        results_window = results_canvas.create_window(
            (0, 0),
            window=results_inner,
            anchor="nw"
        )

        def resize_results(event):

            results_canvas.itemconfig(results_window, width=event.width)

            results_canvas.configure(scrollregion=results_canvas.bbox("all"))

        results_inner.bind("<Configure>", resize_results)

        results_canvas.bind("<Configure>", resize_results)

        def scroll_results(event):

            if event.delta:

                results_canvas.yview_scroll(
                    int(-1 * (event.delta / 120)),
                    "units"
                )

            elif event.num == 4:

                results_canvas.yview_scroll(-1, "units")

            elif event.num == 5:

                results_canvas.yview_scroll(1, "units")

        results_canvas.bind("<Enter>", lambda e: results_canvas.focus_set())

        results_canvas.bind("<MouseWheel>", scroll_results)

        results_canvas.bind("<Button-4>", scroll_results)

        results_canvas.bind("<Button-5>", scroll_results)

        def display_search_results(matches):

            for widget in results_inner.winfo_children():

                widget.destroy()

            if not matches:

                results_summary.config(text="")

                Label(
                    results_inner,
                    text="Account not found.",
                    bg="white",
                    fg="#dc2626",
                    font=("Segoe UI", 13, "bold")
                ).pack(pady=40)

                results_inner.update_idletasks()

                results_canvas.configure(scrollregion=results_canvas.bbox("all"))

                return

            count = len(matches)

            results_summary.config(
                text=f"{count} account(s) found"
            )

            header = Frame(results_inner, bg="#f1f5f9")

            header.pack(fill="x", padx=10, pady=(10, 5))

            for col, title in enumerate(
                ["Account No", "Customer Name", "Balance"]
            ):

                Label(
                    header,
                    text=title,
                    bg="#f1f5f9",
                    fg="#0f172a",
                    font=("Segoe UI", 10, "bold"),
                    width=18,
                    anchor="center"
                ).grid(row=0, column=col, padx=8, pady=8)

            for index, account in enumerate(matches):

                summary_bg = "#ffffff" if index % 2 == 0 else "#f8fafc"

                summary_row = Frame(
                    results_inner,
                    bg=summary_bg,
                    highlightbackground="#e2e8f0",
                    highlightthickness=1
                )

                summary_row.pack(fill="x", padx=10, pady=2)

                Label(
                    summary_row,
                    text=str(account.user_id),
                    bg=summary_bg,
                    fg="#0f172a",
                    font=("Segoe UI", 10, "bold"),
                    width=18,
                    anchor="center"
                ).grid(row=0, column=0, padx=8, pady=8)

                Label(
                    summary_row,
                    text=account.name,
                    bg=summary_bg,
                    fg="#0f172a",
                    font=("Segoe UI", 10),
                    width=18,
                    anchor="center"
                ).grid(row=0, column=1, padx=8, pady=8)

                Label(
                    summary_row,
                    text=f"₹ {account.balance:.2f}",
                    bg=summary_bg,
                    fg="#16a34a",
                    font=("Segoe UI", 10, "bold"),
                    width=18,
                    anchor="center"
                ).grid(row=0, column=2, padx=8, pady=8)

                card = Frame(
                    results_inner,
                    bg="white",
                    highlightbackground="#dbeafe",
                    highlightthickness=1
                )

                card.pack(fill="x", padx=10, pady=(2, 12))

                status = bank.get_account_status(account)

                details = [
                    ("Account Number", account.user_id),
                    ("Customer Name", account.name),
                    ("Mobile Number", account.mobile_number),
                    ("Address", getattr(account, "address", "N/A") or "N/A"),
                    ("Current Balance", f"₹ {account.balance:.2f}"),
                    ("Account Status", status)
                ]

                for label_text, value in details:

                    row = Frame(card, bg="white")

                    row.pack(fill="x", padx=20, pady=5)

                    Label(
                        row,
                        text=label_text,
                        bg="white",
                        fg="#475569",
                        font=("Segoe UI", 10, "bold")
                    ).pack(side="left")

                    Label(
                        row,
                        text=value,
                        bg="white",
                        fg="#0f172a",
                        font=("Segoe UI", 10),
                        wraplength=420,
                        justify="right"
                    ).pack(side="right")

            results_inner.update_idletasks()

            results_canvas.configure(scrollregion=results_canvas.bbox("all"))

            results_canvas.yview_moveto(0)

        def run_search(event=None):

            query = search_entry.get().strip()

            if not query:

                messagebox.showwarning(
                    "Search",
                    "Please enter an Account Number or Customer Name.",
                    parent=root
                )

                search_entry.focus()

                return

            matches = bank.search_accounts(query)

            display_search_results(matches)

        search_btn = Button(
            search_inner,
            text="Search",
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8,
            command=run_search
        )

        search_btn.grid(row=2, column=1, padx=(0, 10))

        add_hover_effect(search_btn)

        clear_btn = Button(
            search_inner,
            text="Clear",
            bg="#64748b",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=lambda: (
                search_entry.delete(0, END),
                display_search_results([]),
                search_entry.focus()
            )
        )

        clear_btn.grid(row=2, column=2)

        add_hover_effect(clear_btn)

        search_entry.bind("<Return>", run_search)

        search_entry.focus()


    # ---------------- ALL TRANSACTIONS ----------------

    def view_all_transactions():

        clear_right_panel()

        topbar = Frame(
            right_panel,
            bg="white",
            height=80
        )

        topbar.pack(fill="x")

        topbar.pack_propagate(False)

        Label(
            topbar,
            text="All Transaction Records",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 22, "bold")
        ).pack(side="left", padx=35, pady=20)

        back_btn = Button(
            topbar,
            text="← Back to Dashboard",
            bg="#64748b",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=show_admin_home
        )

        back_btn.pack(side="right", padx=30)

        add_hover_effect(back_btn)

        table_container = Frame(
            right_panel,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        table_container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=35
        )

        scroll_y = Scrollbar(table_container)

        scroll_y.pack(side="right", fill="y")

        scroll_x = Scrollbar(
            table_container,
            orient="horizontal"
        )

        scroll_x.pack(side="bottom", fill="x")

        columns = (
            "account",
            "date",
            "time",
            "txn_type",
            "amount",
            "balance"
        )

        tree = ttk.Treeview(
            table_container,
            columns=columns,
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        tree.pack(fill="both", expand=True)

        scroll_y.config(command=tree.yview)

        scroll_x.config(command=tree.xview)

        headings = {
            "account": ("Account", 80),
            "date": ("Date", 95),
            "time": ("Time", 80),
            "txn_type": ("Type", 110),
            "amount": ("Amount", 100),
            "balance": ("Balance After", 120)
        }

        for col, (title, width) in headings.items():

            tree.heading(col, text=title)

            tree.column(col, width=width, anchor="center")

        for txn in bank.get_all_transactions():

            tree.insert(
                "",
                END,
                values=(
                    txn.get("account_number", ""),
                    txn["date"],
                    txn["time"],
                    txn["type"],
                    f"₹ {txn['amount']:.2f}",
                    f"₹ {txn['balance']:.2f}"
                )
            )


    # ---------------- LOGOUT ----------------

    def logout():

        root.show_home()


    # ==================================================
    # BUTTON STYLE
    # ==================================================

    def admin_button(text, color, command):

        btn = Button(
            button_frame,
            text=text,
            width=24,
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
    # BUTTONS
    # ==================================================

    admin_button(
        "👨‍💼  View Profile",
        "#2563eb",
        view_profile
    )

    admin_button(
        "👥  View All Users",
        "#7c3aed",
        view_users
    )

    admin_button(
        "🔍  Search Accounts",
        "#16a34a",
        search_user
    )

    admin_button(
        "📋  All Transactions",
        "#0ea5e9",
        view_all_transactions
    )

    admin_button(
        "🚪  Logout",
        "#ef4444",
        logout
    )


    # ==================================================
    # ADMIN HOME VIEW
    # ==================================================

    def show_admin_home():

        clear_right_panel()

        topbar = Frame(
            right_panel,
            bg="white",
            height=80
        )

        topbar.pack(fill="x")

        topbar.pack_propagate(False)

        Label(
            topbar,
            text="Banking Management Analytics",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 22, "bold")
        ).pack(side="left", padx=35, pady=20)

        cards_frame = Frame(
            right_panel,
            bg="#f8fafc"
        )

        cards_frame.pack(pady=35)

        def create_card(title, value, color):

            card = Frame(
                cards_frame,
                bg="white",
                width=250,
                height=150,
                highlightbackground="#e2e8f0",
                highlightthickness=1
            )

            card.pack(side="left", padx=18)

            card.pack_propagate(False)

            Label(
                card,
                text=title,
                bg="white",
                fg="#64748b",
                font=("Segoe UI", 12)
            ).pack(pady=(35, 10))

            Label(
                card,
                text=value,
                bg="white",
                fg=color,
                font=("Segoe UI", 24, "bold")
            ).pack()

        total_accounts = 0

        total_balance = 0

        for user in bank.accounts.values():

            if user.role == "user":

                total_accounts += 1

                total_balance += user.balance

        create_card("Admin Name", acc.name, "#0f172a")

        create_card("Total Users", total_accounts, "#2563eb")

        create_card("Total Balance", f"₹ {total_balance}", "#16a34a")

        welcome_box = Frame(
            right_panel,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        welcome_box.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 35)
        )

        Label(
            welcome_box,
            text=f"Welcome Back, {acc.name}",
            bg="white",
            fg="#0f172a",
            font=("Segoe UI", 26, "bold")
        ).pack(pady=(90, 15))

        Label(
            welcome_box,
            text="Manage users, monitor banking activities,\nand control the banking system securely.",
            bg="white",
            fg="#64748b",
            font=("Segoe UI", 13),
            justify="center"
        ).pack()


    show_admin_home()
