# main.py
import tkinter as tk
from quiz_data import questions
from quiz_logic import QuizLogic
from quiz_ui import QuizUI

def main():
    root = tk.Tk()
    logic = QuizLogic(questions)
    app = QuizUI(root, logic)
    root.mainloop()

if __name__ == "__main__":
    main()