"""Tkinter desktop interface for Purple Lua AI."""
import tkinter as tk
from tkinter import filedialog, messagebox
from purplelua.engine import PurpleLuaEngine
from purplelua.context import ContextManager

BG = "#100b1d"
PANEL = "#1b1230"
PURPLE = "#9b5cff"
TEXT = "#f4efff"
MUTED = "#b8a9d1"

class PurpleLuaApp:
    def __init__(self, root):
        self.root = root
        self.engine = PurpleLuaEngine()
        self.context = ContextManager()
        root.title("Purple Lua AI")
        root.geometry("1000x700")
        root.minsize(760, 520)
        root.configure(bg=BG)
        self._build()

    def _build(self):
        header = tk.Frame(self.root, bg=BG, padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(header, text="PURPLE LUA AI", bg=BG, fg=TEXT,
                 font=("Segoe UI", 20, "bold")).pack(side="left")
        tk.Label(header, text="LOCAL ENGINE  •  v1.0.0", bg=BG, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(side="right", pady=8)
        body = tk.Frame(self.root, bg=BG, padx=22, pady=8)
        body.pack(fill="both", expand=True)
        sidebar = tk.Frame(body, bg=PANEL, width=190, padx=12, pady=14)
        sidebar.pack(side="left", fill="y", padx=(0, 14))
        sidebar.pack_propagate(False)
        tk.Label(sidebar, text="NARZĘDZIA", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 12))
        self._side_button(sidebar, "Nowa rozmowa", self.clear)
        self._side_button(sidebar, "Analizuj plik Lua", self.analyze_file)
        self._side_button(sidebar, "Wygeneruj projekt", self.build_project)
        self._side_button(sidebar, "Informacje", self.about)
        tk.Label(sidebar, text="BEZ API\nBEZ MODELI\nLOKALNIE", bg=PANEL, fg=PURPLE,
                 justify="left", font=("Segoe UI", 10, "bold")).pack(side="bottom", anchor="w")
        main = tk.Frame(body, bg=BG)
        main.pack(side="left", fill="both", expand=True)
        tk.Label(main, text="Asystent Lua", bg=BG, fg=TEXT,
                 font=("Segoe UI", 17, "bold")).pack(anchor="w", pady=(2, 10))
        self.output = tk.Text(main, bg=PANEL, fg=TEXT, insertbackground=TEXT,
                              relief="flat", wrap="word", padx=16, pady=14,
                              font=("Consolas", 10), state="disabled")
        self.output.pack(fill="both", expand=True)
        self._write("Purple Lua AI v1.0.0\nWpisz pytanie o Lua lub wybierz narzędzie po lewej.\n\nPamiętaj: to silnik algorytmiczny, nie model LLM.")
        composer = tk.Frame(main, bg=BG, pady=12)
        composer.pack(fill="x")
        self.entry = tk.Entry(composer, bg=PANEL, fg=TEXT, insertbackground=TEXT,
                              relief="flat", font=("Segoe UI", 11))
        self.entry.pack(side="left", fill="x", expand=True, ipady=12, padx=(0, 8))
        self.entry.bind("<Return>", lambda event: self.send())
        tk.Button(composer, text="Wyślij", command=self.send, bg=PURPLE, fg="white",
                  activebackground="#8240df", relief="flat", padx=20, pady=10,
                  font=("Segoe UI", 10, "bold")).pack(side="right")

    def _side_button(self, parent, label, command):
        tk.Button(parent, text=label, command=command, anchor="w",
                  bg="#281a40", fg=TEXT, activebackground="#39245b",
                  activeforeground=TEXT, relief="flat", padx=10, pady=10,
                  font=("Segoe UI", 9)).pack(fill="x", pady=4)

    def _write(self, text):
        self.output.configure(state="normal")
        self.output.insert("end", text + "\n\n")
        self.output.see("end")
        self.output.configure(state="disabled")

    def send(self):
        question = self.entry.get().strip()
        if not question:
            return
        self.entry.delete(0, "end")
        answer = self.engine.respond(question)
        self._write("TY > " + question + "\nPURPLE LUA AI > " + answer)
        self.context.remember(question, answer)

    def clear(self):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")
        self._write("Nowa rozmowa. W czym pomóc z Lua?")

    def analyze_file(self):
        path = filedialog.askopenfilename(filetypes=[("Pliki Lua", "*.lua"), ("Wszystkie pliki", "*.*")])
        if not path:
            return
        try:
            _, report = self.engine.analyze_file(path)
            self._write("ANALIZA: " + path + "\n" + report)
        except (OSError, ValueError) as exc:
            messagebox.showerror("Błąd analizy", str(exc))

    def build_project(self):
        from tkinter import simpledialog
        request = simpledialog.askstring("Generator", "Co utworzyć? (np. system ekwipunku)")
        if not request:
            return
        folder = filedialog.askdirectory(title="Wybierz folder wyjściowy")
        if not folder:
            return
        from purplelua.generator import build_project
        try:
            result = build_project(request, folder)
            self._write("Projekt zapisano w: " + str(result))
        except (OSError, ValueError) as exc:
            messagebox.showerror("Generator", str(exc))

    def about(self):
        self._write("Purple Lua AI v1.0.0\nLokalny silnik regułowy. Bez API, pobranych modeli i trenowania.\nAnaliza i generowanie są ograniczone do jawnych reguł i szablonów.")

def launch():
    root = tk.Tk()
    PurpleLuaApp(root)
    root.mainloop()
