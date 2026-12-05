import tkinter as tk


def main():
    aken = tk.Tk()
    aken.title("Hello, world!")
    tk.Label(aken, text="Hello, world!", padx=24, pady=20).grid(row=0, column=0)
    aken.mainloop()


if __name__ == "__main__":
    main()
