import ion
import customtkinter as ctk

if __name__ == "__main__":
    root = ctk.CTk()
    result = ""

    def quiz():
        global result, soluble, answer
        for widget in root.winfo_children():
            widget.destroy()
        def yes():
            global answer, soluble
            answer = True if soluble else False
            root.quit()
        def no():
            global answer, soluble
            answer = False if soluble else True
            root.quit()

        salt, soluble = ion.generate()

        label = ctk.CTkLabel(root, text=result)
        label.grid(row=0, column=0, columnspan=2, padx=20)
        label = ctk.CTkLabel(root, text=f"Is this salt soluble: {salt}")
        label.grid(row=1, column=0, columnspan=2, padx=20)
        button = ctk.CTkButton(root, text="Yes", width=100, command=yes)
        button.grid(row=2, column=0, padx=20)
        button2 = ctk.CTkButton(root, text="No", width = 100, command=no)
        button2.grid(row=2, column=1, padx=20)
        button3 = ctk.CTkButton(root, text="Close", width=240, command=root.destroy)
        button3.grid(row=3, column=0, columnspan=2, padx=20)

        root.mainloop()
        result = "You got it!" if answer else "Nah..."
        quiz()
    quiz()