import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import date, timedelta
import csv

def parse_date(value):
    try:
        return date.fromisoformat(value.strip()) if "-" in value else date(
            int(value.strip().split("/")[2]),
            int(value.strip().split("/")[1]),
            int(value.strip().split("/")[0])
        )
    except Exception:
        raise ValueError("Digite a data no formato DD/MM/AAAA.")

def format_date(d):
    return d.strftime("%d/%m/%Y")

class FolgasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calendário de Folgas 2x2")
        self.root.geometry("620x700")
        self.root.minsize(500, 560)
        self.root.configure(bg="#f3f6fa")
        self.dates = []
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TLabel", background="#ffffff", foreground="#18212f", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 19, "bold"))
        style.configure("Hint.TLabel", foreground="#64748b")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9)

        outer = tk.Frame(root, bg="#f3f6fa", padx=18, pady=18)
        outer.pack(fill="both", expand=True)
        card = tk.Frame(outer, bg="white", padx=22, pady=20, highlightthickness=1, highlightbackground="#dbe3ec")
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="Calendário de Folgas 2x2", style="Title.TLabel").pack(anchor="w")
        ttk.Label(card, text="Informe dois dias consecutivos de folga para calcular o ano inteiro.",
                  style="Hint.TLabel", wraplength=540).pack(anchor="w", pady=(5, 18))

        fields = tk.Frame(card, bg="white")
        fields.pack(fill="x")
        self.first_var = tk.StringVar()
        self.second_var = tk.StringVar()
        self.year_var = tk.StringVar(value=str(date.today().year))
        self.add_field(fields, "Primeiro dia de folga (DD/MM/AAAA)", self.first_var)
        self.add_field(fields, "Segundo dia de folga (DD/MM/AAAA)", self.second_var)
        self.add_field(fields, "Ano que deseja consultar", self.year_var)

        ttk.Button(card, text="GERAR CALENDÁRIO", command=self.generate).pack(fill="x", pady=(18, 12))
        self.summary = ttk.Label(card, text="Informe as datas acima e clique em Gerar calendário.", style="Hint.TLabel")
        self.summary.pack(anchor="w", pady=(4, 10))
        list_frame = tk.Frame(card, bg="white")
        list_frame.pack(fill="both", expand=True)
        self.listbox = tk.Listbox(list_frame, font=("Segoe UI", 11), activestyle="none",
                                  selectbackground="#dcebe2", selectforeground="#18212f",
                                  borderwidth=1, relief="solid")
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scrollbar.set)
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        actions = tk.Frame(card, bg="white")
        actions.pack(fill="x", pady=(12, 0))
        ttk.Button(actions, text="Salvar lista em CSV", command=self.save_csv).pack(side="left")
        ttk.Button(actions, text="Sair", command=root.destroy).pack(side="right")
        ttk.Label(card, text="Ciclo contínuo: 2 dias trabalhando + 2 dias de folga.",
                  style="Hint.TLabel").pack(anchor="w", pady=(14, 0))

    def add_field(self, parent, label, variable):
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill="x", pady=5)
        ttk.Label(frame, text=label).pack(anchor="w")
        ttk.Entry(frame, textvariable=variable, font=("Segoe UI", 11)).pack(fill="x", ipady=5, pady=(4, 0))

    def generate(self):
        try:
            first = parse_date(self.first_var.get())
            second = parse_date(self.second_var.get())
            year = int(self.year_var.get().strip())
            if (second - first).days != 1:
                raise ValueError("O segundo dia precisa ser exatamente o dia seguinte ao primeiro.")
            if year < 1900 or year > 2200:
                raise ValueError("Informe um ano entre 1900 e 2200.")
        except ValueError as exc:
            messagebox.showerror("Verifique os dados", str(exc))
            return
        current, end = date(year, 1, 1), date(year + 1, 1, 1)
        self.dates = []
        while current < end:
            if (current - first).days % 4 in (0, 1):
                self.dates.append(current)
            current += timedelta(days=1)
        self.listbox.delete(0, tk.END)
        for d in self.dates:
            self.listbox.insert(tk.END, "   " + format_date(d) + "       •  FOLGA")
        periods = (len(self.dates) + 1) // 2
        self.summary.config(text=f"{len(self.dates)} dias de folga em {year}  |  aproximadamente {periods} períodos de folga")

    def save_csv(self):
        if not self.dates:
            messagebox.showinfo("Nenhum calendário", "Gere o calendário antes de salvar.")
            return
        year = self.year_var.get().strip()
        path = filedialog.asksaveasfilename(title="Salvar calendário de folgas", defaultextension=".csv",
            initialfile=f"calendario-de-folgas-{year}.csv", filetypes=[("Arquivo CSV", "*.csv")])
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file, delimiter=";")
                writer.writerow(["Data", "Status"])
                for d in self.dates:
                    writer.writerow([format_date(d), "Folga"])
            messagebox.showinfo("Arquivo salvo", f"Lista salva com sucesso em:\n{path}")
        except OSError as exc:
            messagebox.showerror("Erro ao salvar", str(exc))

if __name__ == "__main__":
    root = tk.Tk()
    FolgasApp(root)
    root.mainloop()
