# quiz_ui.py
import tkinter as tk
from tkinter import messagebox

class QuizUI:
    def __init__(self, root, logic):
        self.root = root
        self.logic = logic
        
        self.root.title("Quiz App")
        self.root.geometry("450x350")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)

        self.question_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"), wraplength=400, bg="#f0f0f0")
        self.question_label.pack(pady=20)

        self.var = tk.IntVar()
        self.radio_btns = []
        
        for i in range(4):
            btn = tk.Radiobutton(self.root, text="", variable=self.var, value=i, font=("Arial", 12), bg="#f0f0f0", activebackground="#f0f0f0")
            btn.pack(anchor="w", padx=40, pady=5)
            self.radio_btns.append(btn)

        self.submit_btn = tk.Button(self.root, text="Valider", font=("Arial", 12, "bold"), command=self.check_answer, bg="#4CAF50", fg="white", bd=0, padx=20, pady=5)
        self.submit_btn.pack(pady=25)

        self.load_question()

    def load_question(self):
        self.var.set(-1) # Désélectionne toutes les options
        question_data = self.logic.get_current_question()
        
        if question_data:
            self.question_label.config(text=f"Question {self.logic.current_question_index + 1}: {question_data['question']}")
            for i, option in enumerate(question_data["options"]):
                self.radio_btns[i].config(text=option)
        else:
            self.show_results()

    def check_answer(self):
        selected = self.var.get()
        if selected == -1:
            messagebox.showwarning("Attention", "Veuillez sélectionner une réponse.")
            return

        self.logic.check_answer(selected)
        self.logic.next_question()
        self.load_question()

    def show_results(self):
        self.question_label.pack_forget()
        for btn in self.radio_btns:
            btn.pack_forget()
        self.submit_btn.pack_forget()
        score = self.logic.get_score()
        total = self.logic.get_total_questions()
        
        result_label = tk.Label(self.root, text=f"Quiz Terminé !\n\nVotre score : {score} / {total}", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
        result_label.pack(pady=80)