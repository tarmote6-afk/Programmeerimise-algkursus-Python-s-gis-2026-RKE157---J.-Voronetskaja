import tkinter as tk


def main():
    aken = tk.Tk()
    aken.title("Hello, user!")

    tk.Label(aken, text="Sinu nimi").grid(row=0, column=0, padx=10, pady=8)
    nimi = tk.Entry(aken)
    nimi.grid(row=0, column=1, padx=10, pady=8)

    tervitus = tk.Label(aken)
    tervitus.grid(row=2, column=0, columnspan=2, pady=8)

    def say_hello():
        name = nimi.get().strip()
        if name:
            tervitus.config(text=f"Hello, {name}!")
        else:
            tervitus.config(text="Palun sisesta nimi.")

    tk.Button(aken, text="Tervita", command=say_hello).grid(row=1, column=1)
    aken.bind("<Return>", lambda event: say_hello())
    nimi.focus()
    aken.mainloop()


if __name__ == "__main__":
    main()
