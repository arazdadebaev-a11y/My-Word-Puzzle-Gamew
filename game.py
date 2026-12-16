
import tkinter as tk
from tkinter import messagebox
import random


class WordPuzzle:

    def __init__(self, root):
        self.root = root
        self.root.title("Word Puzzle")
        self.root.geometry("450x450")
        self.root.configure(bg="#252542")
        self.root.resizable(False, False)

        self.words = [
            "apple", "banana", "school",
            "python", "computer", "flower",
            "window", "orange", "student",
            "pencil"
        ]

        self.score = 0
        self.current_word = ""

        self.title = tk.Label(
            root,
            text="WORD PUZZLE",
            font=("Arial", 24, "bold"),
            bg="#252542",
            fg="white"
        )
        self.title.pack(pady=25)

        self.score_label = tk.Label(
            root,
            text="Ball: 0",
            font=("Arial", 14),
            bg="#252542",
            fg="#FFD166"
        )
        self.score_label.pack()

        self.word_label = tk.Label(
            root,
            text="",
            font=("Arial", 28, "bold"),
            bg="#252542",
            fg="#06D6A0"
        )
        self.word_label.pack(pady=30)

        self.info_label = tk.Label(
            root,
            text="Harflarni to'g'ri tartibga keltiring!",
            font=("Arial", 11),
            bg="#252542",
            fg="white"
        )
        self.info_label.pack(pady=5)

        self.answer_entry = tk.Entry(
            root,
            font=("Arial", 16),
            justify="center",
            width=20
        )
        self.answer_entry.pack(pady=15)

        self.check_button = tk.Button(
            root,
            text="Tekshirish",
            font=("Arial", 12, "bold"),
            bg="#06D6A0",
            fg="#252542",
            width=18,
            command=self.check_answer
        )
        self.check_button.pack(pady=8)

        self.next_button = tk.Button(
            root,
            text="Keyingi so'z",
            font=("Arial", 12),
            bg="#FFD166",
            fg="#252542",
            width=18,
            command=self.new_word
        )
        self.next_button.pack(pady=8)

        self.new_word()

    def new_word(self):
        self.current_word = random.choice(self.words)

        letters = list(self.current_word)
        random.shuffle(letters)

        while "".join(letters) == self.current_word:
            random.shuffle(letters)

        self.word_label.config(text=" ".join(letters))
        self.answer_entry.delete(0, tk.END)
        self.info_label.config(
            text="Harflarni to'g'ri tartibga keltiring!",
            fg="white"
        )

    def check_answer(self):
        answer = self.answer_entry.get().lower().strip()

        if answer == "":
            messagebox.showwarning(
                "Diqqat",
                "Javobni kiriting!"
            )

        elif answer == self.current_word:
            self.score += 1

            self.score_label.config(
                text=f"Ball: {self.score}"
            )

            self.info_label.config(
                text="Ajoyib! To'g'ri javob!",
                fg="#06D6A0"
            )

        else:
            self.info_label.config(
                text="Noto'g'ri! Yana urinib ko'ring.",
                fg="#FF6B6B"
            )


root = tk.Tk()
game = WordPuzzle(root)
root.mainloop()
