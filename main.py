import customtkinter as ctk
import json
import os
from tkinter import messagebox

FILE_NAME = "notes.json"


class NoteApp(ctk.CTk):
    """Главный класс приложения — менеджер заметок."""

    def __init__(self):
        super().__init__()
        self.title("Менеджер заметок")
        self.geometry("700x500")

        self.notes = []  # список заметок

        # --- Левая панель: список заметок ---
        self.sidebar = ctk.CTkFrame(self, width=250)
        self.sidebar.pack(side="left", fill="y", padx=10, pady=10)

        ctk.CTkLabel(self.sidebar, text="Мои заметки",
                     font=("Arial", 16, "bold")).pack(pady=5)

        self.listbox = ctk.CTkScrollableFrame(self.sidebar, width=220)
        self.listbox.pack(fill="both", expand=True, padx=5, pady=5)

        # --- Правая панель: редактор ---
        self.editor = ctk.CTkFrame(self)
        self.editor.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        ctk.CTkLabel(self.editor, text="Заголовок").pack(anchor="w")
        self.title_entry = ctk.CTkEntry(self.editor, placeholder_text="Введите заголовок")
        self.title_entry.pack(fill="x", pady=5)

        ctk.CTkLabel(self.editor, text="Текст заметки").pack(anchor="w")
        self.text_box = ctk.CTkTextbox(self.editor, height=250)
        self.text_box.pack(fill="both", expand=True, pady=5)

        # --- Кнопки ---
        self.buttons = ctk.CTkFrame(self.editor)
        self.buttons.pack(fill="x", pady=10)

        ctk.CTkButton(self.buttons, text="Добавить", command=self.add_note).pack(side="left", padx=5)
        ctk.CTkButton(self.buttons, text="Удалить", command=self.delete_note).pack(side="left", padx=5)
        ctk.CTkButton(self.buttons, text="Сохранить", command=self.save_notes).pack(side="left", padx=5)
        ctk.CTkButton(self.buttons, text="Загрузить", command=self.load_notes).pack(side="left", padx=5)

        self.refresh_list()

    # ---- Функции (пользовательские действия) ----

    def refresh_list(self):
        """Перерисовать список заметок."""
        for w in self.listbox.winfo_children():
            w.destroy()
        for i, note in enumerate(self.notes):
            btn = ctk.CTkButton(
                self.listbox,
                text=note["title"],
                anchor="w",
                command=lambda idx=i: self.show_note(idx)
            )
            btn.pack(fill="x", pady=2)

    def show_note(self, index):
        """Показать выбранную заметку в редакторе."""
        note = self.notes[index]
        self.title_entry.delete(0, "end")
        self.title_entry.insert(0, note["title"])
        self.text_box.delete("1.0", "end")
        self.text_box.insert("1.0", note["text"])

    def add_note(self):
        """Добавить новую заметку с проверкой ввода."""
        title = self.title_entry.get().strip()
        text = self.text_box.get("1.0", "end").strip()
        if not title:
            messagebox.showwarning("Ошибка", "Заголовок не может быть пустым!")
            return
        self.notes.append({"title": title, "text": text})
        self.refresh_list()
        self.title_entry.delete(0, "end")
        self.text_box.delete("1.0", "end")

    def delete_note(self):
        """Удалить заметку по заголовку из поля ввода."""
        title = self.title_entry.get().strip()
        for i, note in enumerate(self.notes):
            if note["title"] == title:
                del self.notes[i]
                self.refresh_list()
                self.title_entry.delete(0, "end")
                self.text_box.delete("1.0", "end")
                return
        messagebox.showwarning("Ошибка", "Заметка с таким заголовком не найдена")

    def save_notes(self):
        """Сохранить заметки в JSON."""
        try:
            with open(FILE_NAME, "w", encoding="utf-8") as f:
                json.dump(self.notes, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("Готово", "Заметки сохранены")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")

    def load_notes(self):
        """Загрузить заметки из JSON."""
        if not os.path.exists(FILE_NAME):
            messagebox.showinfo("Инфо", "Файл с заметками пока не создан")
            return
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                self.notes = json.load(f)
            self.refresh_list()
            messagebox.showinfo("Готово", "Заметки загружены")
        except json.JSONDecodeError:
            messagebox.showerror("Ошибка", "Файл повреждён или имеет неверный формат")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить: {e}")


if __name__ == "__main__":
    app = NoteApp()
    app.mainloop()