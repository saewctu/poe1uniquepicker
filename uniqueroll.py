import csv
import random
import tkinter as tk
import webbrowser

def load_csv(filename):
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        data = [row for row in reader if row]
    return data

class RandomPickerApp:
    def __init__(self, master, data):
        self.master = master
        self.data = data
        self.n = len(data)
        self.running = False

        self.display_label = tk.Label(master, text="", font=("Arial", 24), width=40)
        self.display_label.pack(pady=40)
        self.button = tk.Button(master, text="Roll", command=self.start_rolling)
        self.button.pack(pady=10)
        self.result_label = tk.Label(master, text="", font=("Arial", 16))
        self.result_label.pack(pady=10)

    def start_rolling(self):
        if self.running:
            return
        self.running = True
        self.result_label.config(text="")
        self.roll_count = 0
        self.max_rolls = random.randint(30, 50)
        self._roll()

    def _roll(self):
        if self.roll_count >= self.max_rolls:
            selected = random.choice(self.data)
            parts = selected[0].split(";")
            if len(parts) == 2:
                # Display the first part as text, second part as a clickable link (using tk.Label with <a> tag)
                link = parts[1].strip()
                display_html = f"{parts[0]}<br><a href='{link}'>{link}</a>"
                self.display_label.config(text="")
                # Use tk.Label with HTML is not supported, so open link on click
                def open_link(event):
                    webbrowser.open(link)
                self.display_label.config(text=parts[0])
                if hasattr(self, 'link_label'):
                    self.link_label.destroy()
                self.link_label = tk.Label(self.master, text=link, fg="blue", cursor="hand2", font=("Arial", 24))
                self.link_label.pack()
                self.link_label.bind("<Button-1>", open_link)
            else:
                self.display_label.config(text=", ".join(selected))
                if hasattr(self, 'link_label'):
                    self.link_label.destroy()
            self.running = False
            return
        random_row = random.choice(self.data)
        parts = random_row[0].split(";")
        if len(parts) == 2:
            display_text = f"{parts[0]}"
        else:
            display_text = ", ".join(random_row)
        self.display_label.config(text=display_text)
        self.roll_count += 1
        self.master.after(50, self._roll)

if __name__ == "__main__":
    data = load_csv("data.csv")
    root = tk.Tk()
    root.title("Unique Item Picker")
    app = RandomPickerApp(root, data)
    root.mainloop()
