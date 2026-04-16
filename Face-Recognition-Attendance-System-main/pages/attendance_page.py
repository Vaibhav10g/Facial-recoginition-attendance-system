import customtkinter as ctk
from tkinter import ttk, StringVar, END, messagebox, VERTICAL, BOTH, RIGHT, Y
import os, csv
from tkinter import filedialog


class AttendancePage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.var_atten_id = StringVar(); self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar(); self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar(); self.var_atten_date = StringVar()
        self.var_atten_attendance = StringVar()
        self.mydata = []
        self.create_widgets()
        self.auto_load_attendance()

    def create_widgets(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(18, 8))
        ctk.CTkLabel(header, text="ATTENDANCE", font=ctk.CTkFont(size=11), text_color="#00d4aa").pack(anchor="w")
        ctk.CTkLabel(header, text="View & Manage Records", font=ctk.CTkFont(size=22, weight="bold"),
                     text_color="#ffffff").pack(anchor="w", pady=(2, 0))

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=25, pady=5)

        left = ctk.CTkFrame(container, fg_color="#161616", corner_radius=14, width=370)
        left.pack(side="left", fill="both", padx=(0, 5)); left.pack_propagate(False)  
        right = ctk.CTkFrame(container, fg_color="#161616", corner_radius=14)
        right.pack(side="right", fill="both", expand=True, padx=(5, 0))

        self.build_form(left); self.build_table(right)

    def build_form(self, parent):
        ctk.CTkLabel(parent, text="RECORD DETAILS", font=ctk.CTkFont(size=10),
                     text_color="#505050").pack(anchor="w", padx=15, pady=(12, 5))

        form = ctk.CTkFrame(parent, fg_color="transparent"); form.pack(fill="x", padx=15)
        fields = [("ID", self.var_atten_id), ("Roll", self.var_atten_roll), ("Name", self.var_atten_name),
                  ("Dept", self.var_atten_dep), ("Time", self.var_atten_time), ("Date", self.var_atten_date)]
        for lbl, var in fields:
            row = ctk.CTkFrame(form, fg_color="transparent"); row.pack(fill="x", pady=2)
            ctk.CTkLabel(row, text=lbl, width=60, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=5)
            ctk.CTkEntry(row, textvariable=var, width=230, fg_color="#1a1a1a", border_color="#252525",
                        text_color="#e0e0e0", corner_radius=6, height=30).pack(side="left", padx=3)

        row = ctk.CTkFrame(form, fg_color="transparent"); row.pack(fill="x", pady=2)
        ctk.CTkLabel(row, text="Status", width=60, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=5)
        sc = ctk.CTkComboBox(row, variable=self.var_atten_attendance, width=230,
                              values=["Status", "Present", "Absent"], fg_color="#1a1a1a",
                              border_color="#252525", button_color="#252525", dropdown_fg_color="#1a1a1a",
                              text_color="#c0c0c0", state="readonly", corner_radius=6, height=30)
        sc.set("Status"); sc.pack(side="left", padx=3)

        ctk.CTkFrame(parent, height=1, fg_color="#1f1f1f").pack(fill="x", padx=15, pady=10)

        bf = ctk.CTkFrame(parent, fg_color="transparent"); bf.pack(fill="x", padx=15)
        for txt, clr, cmd in [("Import CSV", "#00d4aa", self.import_csv), ("Export CSV", "#6c5ce7", self.export_csv),
                               ("Reset", "#505050", self.reset_data)]:
            ctk.CTkButton(bf, text=txt, fg_color=clr, text_color="#000000" if clr != "#505050" else "#ffffff",
                          width=100, height=30, corner_radius=6, font=ctk.CTkFont(size=11, weight="bold"),
                          command=cmd).pack(side="left", padx=4, expand=True)

        self.stats_label = ctk.CTkLabel(parent, text="", font=ctk.CTkFont(size=11), text_color="#505050")
        self.stats_label.pack(pady=10)

    def build_table(self, parent):
        ctk.CTkLabel(parent, text="ATTENDANCE RECORDS", font=ctk.CTkFont(size=10),
                     text_color="#505050").pack(anchor="w", padx=15, pady=(12, 5))

        tf = ctk.CTkFrame(parent, fg_color="#0f0f0f", corner_radius=8)
        tf.pack(fill="both", expand=True, padx=15, pady=(4, 12))

        style = ttk.Style(); style.theme_use("clam")
        style.configure("Att.Treeview", background="#0f0f0f", foreground="#a0a0a0",
                        fieldbackground="#0f0f0f", rowheight=28, font=("SF Pro Display", 10))
        style.configure("Att.Treeview.Heading", background="#00d4aa", foreground="#000000",
                        font=("SF Pro Display", 10, "bold"), relief="flat")
        style.map("Att.Treeview", background=[("selected", "#1a3a2f")], foreground=[("selected", "#00d4aa")])

        cols = ("id", "roll", "name", "dept", "time", "date", "status")
        sy = ttk.Scrollbar(tf, orient=VERTICAL)
        self.atten_table = ttk.Treeview(tf, columns=cols, show="headings", style="Att.Treeview", yscrollcommand=sy.set)
        sy.config(command=self.atten_table.yview); sy.pack(side=RIGHT, fill=Y)
        for c, h, w in zip(cols, ["ID", "Roll", "Name", "Dept", "Time", "Date", "Status"], [80, 60, 110, 100, 80, 90, 70]):
            self.atten_table.heading(c, text=h); self.atten_table.column(c, width=w, minwidth=45)
        self.atten_table.pack(fill=BOTH, expand=True, padx=3, pady=3)
        self.atten_table.bind("<ButtonRelease-1>", self.get_cursor)

    def auto_load_attendance(self):
        if os.path.exists("attendance.csv"):
            try:
                self.mydata.clear()
                with open("attendance.csv") as f:
                    for row in csv.reader(f, delimiter=","):
                        if row and row[0].strip(): self.mydata.append(row)
                self.fetch_data(self.mydata)
                self.stats_label.configure(text=f"{len(self.mydata)} records loaded")
            except: pass

    def import_csv(self):
        self.mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",
                                          filetypes=(("CSV", "*.csv"), ("All", "*.*")))
        if fln:
            try:
                with open(fln) as f:
                    for row in csv.reader(f, delimiter=","): 
                        if row and row[0].strip(): self.mydata.append(row)
                self.fetch_data(self.mydata)
                self.stats_label.configure(text=f"{len(self.mydata)} records imported")
            except Exception as e: messagebox.showerror("Error", str(e))

    def export_csv(self):
        if not self.mydata: messagebox.showerror("Error", "No data!"); return
        fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV",
                                            filetypes=(("CSV", "*.csv"), ("All", "*.*")))
        if fln:
            with open(fln, "w", newline="") as f:
                w = csv.writer(f); [w.writerow(r) for r in self.mydata]
            messagebox.showinfo("Done", f"Exported!")

    def fetch_data(self, rows):
        self.atten_table.delete(*self.atten_table.get_children())
        for row in rows: self.atten_table.insert("", END, values=row)

    def get_cursor(self, event=""):
        r = self.atten_table.item(self.atten_table.focus())['values']
        if not r: return
        for v, val in zip([self.var_atten_id, self.var_atten_roll, self.var_atten_name,
                           self.var_atten_dep, self.var_atten_time, self.var_atten_date, self.var_atten_attendance], r): v.set(val)

    def reset_data(self):
        for v in [self.var_atten_id, self.var_atten_roll, self.var_atten_name, self.var_atten_dep,
                  self.var_atten_time, self.var_atten_date]: v.set("")
        self.var_atten_attendance.set("Status")
