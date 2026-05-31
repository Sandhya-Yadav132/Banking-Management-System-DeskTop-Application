from tkinter import *

from backend import Main
from create_account import open_create_account
from login import open_login
from user_dashboard import open_user_dashboard
from admin_dashboard import open_admin_dashboard
from utils import add_hover_effect

bank = Main()


def clear_frame(frame):

    for widget in frame.winfo_children():

        widget.destroy()


# ==================================================
# ROOT WINDOW
# ==================================================

root = Tk()

root.title("Banking Management System")

root.geometry("1200x650")

root.configure(bg="white")

root.minsize(1000, 600)


# ==================================================
# MAIN FRAME
# ==================================================

main_frame = Frame(root, bg="white")

main_frame.pack(fill="both", expand=True)


# ==================================================
# LEFT FRAME (50%) — FIXED BRANDING
# ==================================================

left_frame = Frame(
    main_frame,
    bg="#0f172a"
)

left_frame.place(
    relx=0,
    rely=0,
    relwidth=0.5,
    relheight=1
)


logo = Label(
    left_frame,
    text="🏦",
    bg="#0f172a",
    fg="white",
    font=("Segoe UI", 52)
)

logo.pack(anchor="w", padx=70, pady=(70, 10))


title = Label(
    left_frame,
    text="Banking\nManagement\nSystem",
    bg="#0f172a",
    fg="white",
    font=("Segoe UI", 38, "bold"),
    justify="left"
)

title.pack(anchor="w", padx=70)


line = Frame(
    left_frame,
    bg="#3b82f6",
    width=90,
    height=4
)

line.pack(anchor="w", padx=70, pady=25)


subtitle = Label(
    left_frame,
    text="Secure • Reliable • Modern Banking\nManage your accounts with confidence.",
    bg="#0f172a",
    fg="#cbd5e1",
    font=("Segoe UI", 13),
    justify="left"
)

subtitle.pack(anchor="w", padx=70)


features = [
    "✔  Secure Banking",
    "✔  Fast Transactions",
    "✔  Easy Account Access",
    "✔  24/7 Customer Support"
]

for item in features:

    feature_label = Label(
        left_frame,
        text=item,
        bg="#0f172a",
        fg="white",
        font=("Segoe UI", 11)
    )

    feature_label.pack(anchor="w", padx=70, pady=8)


footer = Label(
    left_frame,
    text="Your Security • Our Priority",
    bg="#0f172a",
    fg="#94a3b8",
    font=("Segoe UI", 10)
)

footer.pack(side="bottom", pady=30)


# ==================================================
# RIGHT FRAME (50%) — DYNAMIC CONTENT
# ==================================================

right_frame = Frame(
    main_frame,
    bg="#f8fafc"
)

right_frame.place(
    relx=0.5,
    rely=0,
    relwidth=0.5,
    relheight=1
)

root.right_frame = right_frame


# ==================================================
# LAYOUT MODES
# ==================================================

def show_split_layout():

    left_frame.place(
        relx=0,
        rely=0,
        relwidth=0.5,
        relheight=1
    )

    right_frame.place(
        relx=0.5,
        rely=0,
        relwidth=0.5,
        relheight=1
    )

    root.geometry("1200x650")


def show_full_layout():

    left_frame.place_forget()

    right_frame.place(
        relx=0,
        rely=0,
        relwidth=1,
        relheight=1
    )

    root.geometry("1280x720")


# ==================================================
# NAVIGATION
# ==================================================

def show_home():

    show_split_layout()

    root.title("Banking Management System")

    clear_frame(right_frame)

    right_frame.configure(bg="#f8fafc")

    card = Frame(
        right_frame,
        bg="white",
        highlightbackground="#e2e8f0",
        highlightthickness=1
    )

    card.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        relwidth=0.68,
        relheight=0.72
    )


    card_title = Label(
        card,
        text="Welcome",
        bg="white",
        fg="#0f172a",
        font=("Segoe UI", 26, "bold")
    )

    card_title.pack(pady=(40, 10))


    card_subtitle = Label(
        card,
        text="Choose an option to continue",
        bg="white",
        fg="#64748b",
        font=("Segoe UI", 11)
    )

    card_subtitle.pack()


    small_line = Frame(
        card,
        bg="#2563eb",
        width=70,
        height=3
    )

    small_line.pack(pady=25)


    btn_font = ("Segoe UI", 12, "bold")


    create_btn = Button(
        card,
        text="Create New Account",
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        font=btn_font,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=20,
        pady=14,
        width=24,
        command=show_create_account
    )

    create_btn.pack(pady=12)

    add_hover_effect(create_btn)


    login_btn = Button(
        card,
        text="Login",
        bg="#078605",
        fg="white",
        activebackground="#159305",
        activeforeground="white",
        font=btn_font,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=20,
        pady=14,
        width=24,
        command=show_login
    )

    login_btn.pack(pady=12)

    add_hover_effect(login_btn)


    exit_btn = Button(
        card,
        text="Exit",
        bg="#ef4444",
        fg="white",
        activebackground="#dc2626",
        activeforeground="white",
        font=btn_font,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=20,
        pady=14,
        width=24,
        command=root.destroy
    )

    exit_btn.pack(pady=12)

    add_hover_effect(exit_btn)


    copyright_label = Label(
        card,
        text="© 2026 Banking Management System",
        bg="white",
        fg="#94a3b8",
        font=("Segoe UI", 9)
    )

    copyright_label.pack(side="bottom", pady=25)


def show_login():

    show_split_layout()

    clear_frame(right_frame)

    open_login(bank, root)


def show_create_account():

    show_split_layout()

    clear_frame(right_frame)

    open_create_account(bank, root)


def show_user_dashboard(acc):

    show_full_layout()

    clear_frame(right_frame)

    open_user_dashboard(bank, acc, root)


def show_admin_dashboard(acc):

    show_full_layout()

    clear_frame(right_frame)

    open_admin_dashboard(bank, acc, root)


root.show_home = show_home
root.show_login = show_login
root.show_create_account = show_create_account
root.show_user_dashboard = show_user_dashboard
root.show_admin_dashboard = show_admin_dashboard


show_home()

root.mainloop()
