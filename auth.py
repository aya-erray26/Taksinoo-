import customtkinter as ctk
import db


def main():
    fenetre = ctk.CTk()
    fenetre.title("AUTHENTIFICATION")
    fenetre.geometry("500x500")

    fenetre.columnconfigure(0, weight=1)
    fenetre.rowconfigure(0, weight=0)
    fenetre.rowconfigure(1, weight=0)
    fenetre.rowconfigure(2, weight=0)
    fenetre.rowconfigure(3, weight=0)
    fenetre.rowconfigure(4, weight=0)

    label = ctk.CTkLabel(fenetre, text="WELCOME !", font=("Chewy", 30, "italic"))
    label.grid(row=0, column=0, padx=100, pady=100, sticky="nsew")

    ent1 = ctk.CTkEntry(
        fenetre,
        placeholder_text="Username..",
        font=("Arial", 20),
        corner_radius=50,
        border_width=0.5,
        border_color="black",
    )
    ent1.grid(row=1, column=0, padx=100, pady=5, sticky="ns", ipadx=200, ipady=10)

    ent2 = ctk.CTkEntry(
        fenetre,
        placeholder_text="Password..",
        font=("Arial", 20),
        corner_radius=50,
        border_width=0.5,
        border_color="black",
        show="*",
    )
    ent2.grid(row=2, column=0, padx=100, pady=5, sticky="ns", ipadx=200, ipady=10)

    error_label = ctk.CTkLabel(fenetre, text="", font=("Arial", 12), text_color="red")
    error_label.grid(row=3, column=0, padx=100, pady=5, sticky="ns")

    def open_dashboard(username: str):
        fenetre.destroy()
        import dash

        dash.start_dashboard(username)

    def login():
        username = ent1.get().strip()
        password = ent2.get()

        if not username or not password:
            error_label.configure(text="Please fill all fields!", text_color="red")
            return

        if db.validate_user(username, password):
            error_label.configure(text="Login successful!", text_color="green")
            fenetre.after(500, lambda: open_dashboard(username))
        else:
            error_label.configure(text="Invalid username or password!", text_color="red")
            ent2.delete(0, "end")

    def register():
        username = ent1.get().strip()
        password = ent2.get()

        if not username or not password:
            error_label.configure(text="Please fill all fields!", text_color="red")
            return

        if db.register_user(username, password):
            error_label.configure(
                text="Account created! You can now login.", text_color="green"
            )
            ent1.delete(0, "end")
            ent2.delete(0, "end")
        else:
            error_label.configure(text="Username already exists!", text_color="red")

    button_frame = ctk.CTkFrame(fenetre, fg_color="transparent")
    button_frame.grid(row=4, column=0, padx=100, pady=30, sticky="ns")

    but_login = ctk.CTkButton(
        button_frame,
        text="LOGIN",
        font=("Arial", 20),
        corner_radius=70,
        border_width=0.5,
        border_color="black",
        command=login,
        width=150,
    )
    but_login.pack(side="left", padx=10, ipady=10)

    but_register = ctk.CTkButton(
        button_frame,
        text="REGISTER",
        font=("Arial", 20),
        corner_radius=70,
        border_width=0.5,
        border_color="black",
        fg_color="blue",
        command=register,
        width=150,
    )
    but_register.pack(side="left", padx=10, ipady=10)

    fenetre.mainloop()


if __name__ == "__main__":
    main()
