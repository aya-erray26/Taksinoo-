import customtkinter as ctk
import db


def start_dashboard(username: str):
    fe = ctk.CTk()
    fe.title(f"DASHBOARD - {username}")
    fe.geometry("1000x600")

    fe.columnconfigure(0, weight=0)
    fe.columnconfigure(1, weight=1)
    fe.rowconfigure(0, weight=1)

    frame1 = ctk.CTkFrame(fe, corner_radius=10)
    frame1.grid(row=0, column=0, padx=0, pady=0, sticky="ns")

    frame1.rowconfigure(0, weight=1)
    frame1.rowconfigure(1, weight=0)
    frame1.rowconfigure(2, weight=0)
    frame1.rowconfigure(3, weight=0)
    frame1.rowconfigure(4, weight=1)
    frame1.columnconfigure(0, weight=1)

    frame2 = ctk.CTkFrame(fe, corner_radius=10)
    frame2.grid(row=0, column=1, padx=0, pady=0, sticky="nswe", ipadx=100, ipady=100)

    frame2.rowconfigure(0, weight=0)
    frame2.rowconfigure(1, weight=1)
    frame2.columnconfigure(0, weight=1)

    frame3 = ctk.CTkFrame(frame2, corner_radius=10)
    frame3.grid(row=1, column=0, padx=0, pady=0, sticky="nswe", ipadx=100, ipady=100)

    frame3.rowconfigure(0, weight=1)
    frame3.columnconfigure(0, weight=1)

    scrollable_tasks = ctk.CTkScrollableFrame(frame3, corner_radius=10)
    scrollable_tasks.grid(row=0, column=0, sticky="nswe", padx=10, pady=10)
    scrollable_tasks.columnconfigure(0, weight=1)

    title_label = ctk.CTkLabel(
        frame1,
        text="TAKSINOO :)",
        font=("Arial", 30, "italic"),
        corner_radius=10,
    )
    title_label.grid(row=0, column=0, padx=50, pady=30, sticky="ns")

    user_label = ctk.CTkLabel(
        frame1,
        text=f"User: {username}",
        font=("Arial", 16),
    )
    user_label.grid(row=1, column=0, padx=50, pady=10, sticky="n")

    def display_tasks():
        for widget in scrollable_tasks.winfo_children():
            widget.destroy()

        tasks = db.get_tasks(username)
        if not tasks:
            empty_label = ctk.CTkLabel(
                scrollable_tasks,
                text="No tasks yet. Add one!",
                font=("Arial", 14),
            )
            empty_label.pack(padx=10, pady=10)
            return

        for task in tasks:
            task_frame = ctk.CTkFrame(scrollable_tasks, corner_radius=10, fg_color="gray25")
            task_frame.pack(fill="x", padx=5, pady=5)
            task_frame.columnconfigure(0, weight=1)

            task_label = ctk.CTkLabel(
                task_frame,
                text=task["title"],
                font=("Arial", 12),
                justify="left",
            )
            task_label.pack(side="left", padx=15, pady=10, fill="x", expand=True)

            delete_btn = ctk.CTkButton(
                task_frame,
                text="✕",
                width=30,
                fg_color="red",
                command=lambda task_id=task["id"]: delete_task(task_id),
            )
            delete_btn.pack(side="right", padx=10, pady=10)

    def add_task():
        top = ctk.CTkToplevel(fe)
        top.title("Add Task")
        top.geometry("440x260")
        top.resizable(False, False)
        top.grab_set()

        top.columnconfigure(0, weight=1)
        top.rowconfigure(0, weight=0)
        top.rowconfigure(1, weight=1)
        top.rowconfigure(2, weight=0)

        container = ctk.CTkFrame(top, corner_radius=20, fg_color="#1f1f1f")
        container.grid(row=0, column=0, padx=20, pady=20, sticky="nswe")
        container.columnconfigure(0, weight=1)

        header = ctk.CTkLabel(
            container,
            text="Nouvelle tâche",
            font=("Arial", 20, "italic"),
            anchor="w",
        )
        header.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        entry = ctk.CTkEntry(
            container,
            font=("Arial", 14),
            corner_radius=15,
            border_width=1,
            border_color="gray",
            placeholder_text="Entrez la tâche...",
        )
        entry.grid(row=1, column=0, padx=20, pady=10, sticky="ew", ipady=10)

        button_frame = ctk.CTkFrame(container, fg_color="transparent")
        button_frame.grid(row=2, column=0, padx=20, pady=(10, 20), sticky="ew")
        button_frame.columnconfigure((0, 1), weight=1)

        def save_task():
            task_text = entry.get().strip()
            if task_text:
                db.add_task(username, task_text)
                display_tasks()
                top.destroy()

        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Annuler",
            font=("Arial", 14),
            corner_radius=20,
            border_width=1,
            border_color="black",
            fg_color="transparent",
            hover_color="#333333",
            command=top.destroy,
        )
        cancel_btn.grid(row=0, column=0, padx=(0, 10), sticky="ew", ipady=10)

        save_btn = ctk.CTkButton(
            button_frame,
            text="Enregistrer",
            font=("Arial", 14),
            corner_radius=20,
            fg_color="green",
            hover_color="#0d8b20",
            command=save_task,
        )
        save_btn.grid(row=0, column=1, sticky="ew", ipady=10)

    def delete_task(task_id: int):
        db.delete_task(task_id)
        display_tasks()

    all_btn = ctk.CTkButton(
        frame1,
        text="ALL TASKS",
        font=("Arial", 20),
        corner_radius=70,
        border_width=0.5,
        border_color="black",
        fg_color="black",
        hover_color="gray",
        command=display_tasks,
    )
    all_btn.grid(row=2, column=0, padx=50, pady=0, sticky="ns", ipadx=100, ipady=10)

    add_btn = ctk.CTkButton(
        frame1,
        text="ADD TASK",
        font=("Arial", 20),
        corner_radius=70,
        border_width=0.5,
        border_color="black",
        fg_color="black",
        hover_color="gray",
        command=add_task,
    )
    add_btn.grid(row=3, column=0, padx=50, pady=30, sticky="ns", ipadx=100, ipady=10)

    def logout():
        fe.destroy()
        import auth

        auth.main()

    out_btn = ctk.CTkButton(
        frame1,
        text="LOG OUT",
        font=("Arial", 20),
        corner_radius=70,
        border_width=0.5,
        border_color="black",
        command=logout,
        fg_color="red",
        hover_color="dark red",
    )
    out_btn.grid(row=4, column=0, padx=50, pady=30, sticky="s", ipadx=100, ipady=10)

    sentence = ctk.CTkLabel(
        frame2,
        text="Your personal task manager, \n Step by step to achieve success!",
        font=("Arial", 20, "italic"),
        corner_radius=10,
    )
    sentence.grid(row=0, column=0, padx=0, pady=50, sticky="n")

    display_tasks()
    fe.mainloop()


if __name__ == "__main__":
    start_dashboard("test_user")
