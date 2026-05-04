import tkinter as tk
from tkinter import messagebox, ttk
import random
import json
import os

class TaskGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Предопределённые задачи
        self.predefined_tasks = [
            {"text": "Прочитать статью", "type": "учёба"},
            {"text": "Сделать зарядку", "type": "спорт"},
            {"text": "Написать отчёт", "type": "работа"},
            {"text": "Выучить 10 новых слов", "type": "учёба"},
            {"text": "Пробежка 2 км", "type": "спорт"},
            {"text": "Провести встречу", "type": "работа"},
            {"text": "Посмотреть лекцию", "type": "учёба"},
            {"text": "Отжаться 30 раз", "type": "спорт"},
            {"text": "Сделать код-ревью", "type": "работа"},
        ]

        # История задач
        self.history = []

        # Загрузка истории из JSON
        self.load_history()

        # Переменные для фильтра
        self.filter_var = tk.StringVar(value="Все")

        # Построение интерфейса
        self.create_widgets()

        # Обновление списка истории
        self.update_history_list()

    def create_widgets(self):
        # Рамка для генерации
        frame_gen = tk.LabelFrame(self.root, text="Генератор задач", padx=10, pady=10)
        frame_gen.pack(fill="x", padx=10, pady=5)

        self.generate_btn = tk.Button(frame_gen, text="🎲 Сгенерировать задачу", command=self.generate_task, bg="#4CAF50", fg="white", font=("Arial", 12))
        self.generate_btn.pack(pady=5)

        self.current_task_label = tk.Label(frame_gen, text="", font=("Arial", 14, "bold"), fg="#2196F3")
        self.current_task_label.pack(pady=5)

        # Рамка для добавления новой задачи
        frame_add = tk.LabelFrame(self.root, text="Добавить новую задачу", padx=10, pady=10)
        frame_add.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_add, text="Название задачи:").grid(row=0, column=0, sticky="w")
        self.new_task_entry = tk.Entry(frame_add, width=40)
        self.new_task_entry.grid(row=0, column=1, padx=5)

        tk.Label(frame_add, text="Тип задачи:").grid(row=1, column=0, sticky="w")
        self.new_type_combo = ttk.Combobox(frame_add, values=["учёба", "спорт", "работа"], width=37)
        self.new_type_combo.grid(row=1, column=1, padx=5)
        self.new_type_combo.current(0)

        self.add_btn = tk.Button(frame_add, text="➕ Добавить", command=self.add_task, bg="#FF9800")
        self.add_btn.grid(row=2, column=1, pady=5, sticky="e")

        # Рамка для фильтрации
        frame_filter = tk.LabelFrame(self.root, text="Фильтр по типу задачи", padx=10, pady=10)
        frame_filter.pack(fill="x", padx=10, pady=5)

        types = ["Все", "учёба", "спорт", "работа"]
        for t in types:
            rb = tk.Radiobutton(frame_filter, text=t.capitalize(), variable=self.filter_var, value=t, command=self.update_history_list)
            rb.pack(side="left", padx=10)

        # Рамка для истории
        frame_history = tk.LabelFrame(self.root, text="История задач", padx=10, pady=10)
        frame_history.pack(fill="both", expand=True, padx=10, pady=5)

        scrollbar = tk.Scrollbar(frame_history)
        scrollbar.pack(side="right", fill="y")

        self.history_listbox = tk.Listbox(frame_history, yscrollcommand=scrollbar.set, height=12)
        self.history_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=self.history_listbox.yview)

    def generate_task(self):
        """Выбор случайной задачи из предопределённого списка"""
        if not self.predefined_tasks:
            messagebox.showwarning("Нет задач", "Список предопределённых задач пуст.")
            return

        task = random.choice(self.predefined_tasks)
        self.history.append(task.copy())
        self.current_task_label.config(text=f"Текущая задача: {task['text']} ({task['type']})")
        self.save_history()
        self.update_history_list()

    def add_task(self):
        """Добавление новой задачи пользователем с валидацией"""
        text = self.new_task_entry.get().strip()
        task_type = self.new_type_combo.get()

        # Валидация: не пустая строка
        if not text:
            messagebox.showerror("Ошибка", "Название задачи не может быть пустым!")
            return

        if task_type not in ["учёба", "спорт", "работа"]:
            messagebox.showerror("Ошибка", "Выберите корректный тип задачи!")
            return

        new_task = {"text": text, "type": task_type}
        self.predefined_tasks.append(new_task)
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", f"Задача '{text}' добавлена в список!")

    def update_history_list(self):
        """Обновление отображения истории с учётом фильтра"""
        self.history_listbox.delete(0, tk.END)

        filter_type = self.filter_var.get()
        filtered_history = self.history
        if filter_type != "Все":
            filtered_history = [task for task in self.history if task["type"] == filter_type]

        if not filtered_history:
            self.history_listbox.insert(tk.END, "📭 История пуста")
        else:
            for i, task in enumerate(filtered_history, 1):
                self.history_listbox.insert(tk.END, f"{i}. {task['text']} ({task['type']})")

    def save_history(self):
        """Сохранение истории в JSON"""
        try:
            with open("tasks.json", "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=4)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить историю: {e}")

    def load_history(self):
        """Загрузка истории из JSON"""
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r", encoding="utf-8") as f:
                    self.history = json.load(f)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить историю: {e}")
                self.history = []
        else:
            self.history = []

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()