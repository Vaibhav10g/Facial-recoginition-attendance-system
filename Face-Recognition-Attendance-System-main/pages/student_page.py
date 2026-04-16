import customtkinter as ctk
from tkinter import ttk, StringVar, END, messagebox, HORIZONTAL, VERTICAL, BOTH, BOTTOM, RIGHT, X, Y
import sqlite3
import cv2
import os


class StudentPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.init_db()

        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1 = StringVar()

        self.create_widgets()

    def _combo(self, parent, var, values, width=155):
        c = ctk.CTkComboBox(parent, variable=var, width=width, values=values,
                             fg_color="#1a1a1a", border_color="#252525", button_color="#252525",
                             dropdown_fg_color="#1a1a1a", text_color="#c0c0c0",
                             state="readonly", corner_radius=6, height=30)
        return c

    def _entry(self, parent, var, width=155):
        return ctk.CTkEntry(parent, textvariable=var, width=width,
                            fg_color="#1a1a1a", border_color="#252525",
                            text_color="#e0e0e0", corner_radius=6, height=30)

    def create_widgets(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(18, 8))
        ctk.CTkLabel(header, text="STUDENT MANAGEMENT",
                     font=ctk.CTkFont(size=11), text_color="#00d4aa").pack(anchor="w")
        ctk.CTkLabel(header, text="Manage Records & Capture Photos",
                     font=ctk.CTkFont(size=22, weight="bold"), text_color="#ffffff").pack(anchor="w", pady=(2, 0))

        # Container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=25, pady=5)

        left = ctk.CTkFrame(container, fg_color="#161616", corner_radius=14)
        left.pack(side="left", fill="both", expand=True, padx=(0, 5))

        right = ctk.CTkFrame(container, fg_color="#161616", corner_radius=14)
        right.pack(side="right", fill="both", expand=True, padx=(5, 0))

        self.build_form(left)
        self.build_table(right)

    def build_form(self, parent):
        # Course section
        ctk.CTkLabel(parent, text="COURSE INFORMATION",
                     font=ctk.CTkFont(size=10), text_color="#505050").pack(anchor="w", padx=15, pady=(12, 5))

        cf = ctk.CTkFrame(parent, fg_color="transparent")
        cf.pack(fill="x", padx=15)

        row1 = ctk.CTkFrame(cf, fg_color="transparent"); row1.pack(fill="x", pady=2)
        ctk.CTkLabel(row1, text="Department", width=85, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=4)
        dep = self._combo(row1, self.var_dep, ["Select Dept", "Computer", "IT", "Civil", "Mechanical"])
        dep.set("Select Dept"); dep.pack(side="left", padx=2)
        ctk.CTkLabel(row1, text="Course", width=60, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=4)
        course = self._combo(row1, self.var_course, ["Select Course", "B.Tech", "M.Tech", "BCA", "MCA"])
        course.set("Select Course"); course.pack(side="left", padx=2)

        row2 = ctk.CTkFrame(cf, fg_color="transparent"); row2.pack(fill="x", pady=2)
        ctk.CTkLabel(row2, text="Year", width=85, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=4)
        year = self._combo(row2, self.var_year, ["Select Year", "2020-21", "2021-22", "2022-23", "2023-24", "2024-25"])
        year.set("Select Year"); year.pack(side="left", padx=2)
        ctk.CTkLabel(row2, text="Semester", width=60, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=4)
        sem = self._combo(row2, self.var_semester, ["Select Sem", "Sem-1", "Sem-2", "Sem-3", "Sem-4", "Sem-5", "Sem-6", "Sem-7", "Sem-8"])
        sem.set("Select Sem"); sem.pack(side="left", padx=2)

        # Divider
        ctk.CTkFrame(parent, height=1, fg_color="#1f1f1f").pack(fill="x", padx=15, pady=8)

        # Student info
        ctk.CTkLabel(parent, text="STUDENT INFORMATION",
                     font=ctk.CTkFont(size=10), text_color="#505050").pack(anchor="w", padx=15, pady=(0, 5))

        sf = ctk.CTkFrame(parent, fg_color="transparent")
        sf.pack(fill="x", padx=15)

        fields = [
            ("Student ID", self.var_std_id, "Name", self.var_std_name),
            ("Division", self.var_div, "Roll No", self.var_roll),
            ("Gender", self.var_gender, "D.O.B", self.var_dob),
            ("Email", self.var_email, "Phone", self.var_phone),
            ("Address", self.var_address, "Teacher", self.var_teacher),
        ]

        for ll, lv, rl, rv in fields:
            row = ctk.CTkFrame(sf, fg_color="transparent"); row.pack(fill="x", pady=2)
            ctk.CTkLabel(row, text=ll, width=85, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=4)
            if ll == "Gender":
                w = self._combo(row, lv, ["Male", "Female", "Other"]); w.set("Male"); w.pack(side="left", padx=2)
            elif ll == "Division":
                w = self._combo(row, lv, ["A", "B", "C"]); w.set("A"); w.pack(side="left", padx=2)
            else:
                self._entry(row, lv).pack(side="left", padx=2)
            ctk.CTkLabel(row, text=rl, width=60, text_color="#707070", font=ctk.CTkFont(size=11), anchor="w").pack(side="left", padx=4)
            self._entry(row, rv).pack(side="left", padx=2)

        # Photo radio
        rf = ctk.CTkFrame(sf, fg_color="transparent"); rf.pack(fill="x", pady=5)
        ctk.CTkRadioButton(rf, text="Take Photo", variable=self.var_radio1, value="Yes",
                           fg_color="#00d4aa", hover_color="#00b894",
                           font=ctk.CTkFont(size=11)).pack(side="left", padx=6)
        ctk.CTkRadioButton(rf, text="No Photo", variable=self.var_radio1, value="No",
                           fg_color="#00d4aa", hover_color="#00b894",
                           font=ctk.CTkFont(size=11)).pack(side="left", padx=6)

        # Divider
        ctk.CTkFrame(parent, height=1, fg_color="#1f1f1f").pack(fill="x", padx=15, pady=6)

        # Buttons
        bf = ctk.CTkFrame(parent, fg_color="transparent")
        bf.pack(fill="x", padx=15, pady=4)

        for txt, clr, cmd in [("Save", "#00d4aa", self.add_data), ("Update", "#6c5ce7", self.update_data),
                               ("Delete", "#ff6b6b", self.delete_data), ("Reset", "#505050", self.reset_data)]:
            ctk.CTkButton(bf, text=txt, fg_color=clr, text_color="#000000" if clr != "#505050" else "#ffffff",
                          hover_color=self._dk(clr), width=95, height=30, corner_radius=6,
                          font=ctk.CTkFont(size=11, weight="bold"), command=cmd).pack(side="left", padx=3, expand=True)

        ctk.CTkButton(parent, text="📷  CAPTURE FACE PHOTOS", fg_color="#00d4aa",
                      hover_color="#00b894", text_color="#000000",
                      height=36, corner_radius=8, font=ctk.CTkFont(size=12, weight="bold"),
                      command=self.generate_dataset).pack(fill="x", padx=15, pady=(4, 12))

    def build_table(self, parent):
        ctk.CTkLabel(parent, text="STUDENT RECORDS",
                     font=ctk.CTkFont(size=10), text_color="#505050").pack(anchor="w", padx=15, pady=(12, 5))

        sf = ctk.CTkFrame(parent, fg_color="transparent"); sf.pack(fill="x", padx=15, pady=4)
        self.search_var = StringVar()
        ctk.CTkEntry(sf, textvariable=self.search_var, placeholder_text="Search...",
                     width=200, fg_color="#1a1a1a", border_color="#252525",
                     text_color="#e0e0e0", corner_radius=6, height=30).pack(side="left", padx=2)
        ctk.CTkButton(sf, text="Search", width=65, height=30, fg_color="#00d4aa",
                      text_color="#000000", corner_radius=6, font=ctk.CTkFont(size=11, weight="bold"),
                      command=self.search_data).pack(side="left", padx=3)
        ctk.CTkButton(sf, text="All", width=45, height=30, fg_color="#252525",
                      text_color="#888888", corner_radius=6, font=ctk.CTkFont(size=11),
                      command=self.fetch_data).pack(side="left", padx=3)

        tf = ctk.CTkFrame(parent, fg_color="#0f0f0f", corner_radius=8)
        tf.pack(fill="both", expand=True, padx=15, pady=(4, 12))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Dark.Treeview", background="#0f0f0f", foreground="#a0a0a0",
                        fieldbackground="#0f0f0f", rowheight=28, font=("SF Pro Display", 10))
        style.configure("Dark.Treeview.Heading", background="#00d4aa", foreground="#000000",
                        font=("SF Pro Display", 10, "bold"), relief="flat")
        style.map("Dark.Treeview", background=[("selected", "#1a3a2f")], foreground=[("selected", "#00d4aa")])
        style.map("Dark.Treeview.Heading", background=[("active", "#00b894")])

        cols = ("Dep", "Course", "Year", "Sem", "ID", "Name", "Div", "Roll", "Gender", "DOB", "Email", "Phone", "Address", "Teacher", "Photo")
        sy = ttk.Scrollbar(tf, orient=VERTICAL)
        sx = ttk.Scrollbar(tf, orient=HORIZONTAL)
        self.student_table = ttk.Treeview(tf, columns=cols, show="headings", style="Dark.Treeview",
                                           yscrollcommand=sy.set, xscrollcommand=sx.set)
        sy.config(command=self.student_table.yview); sx.config(command=self.student_table.xview)
        sx.pack(side=BOTTOM, fill=X); sy.pack(side=RIGHT, fill=Y)

        hdrs = ["Dept", "Course", "Year", "Sem", "ID", "Name", "Div", "Roll", "Gender", "DOB", "Email", "Phone", "Addr", "Teacher", "Photo"]
        ws = [70, 60, 60, 50, 70, 90, 40, 45, 55, 70, 100, 80, 100, 80, 45]
        for c, h, w in zip(cols, hdrs, ws):
            self.student_table.heading(c, text=h); self.student_table.column(c, width=w, minwidth=35)
        self.student_table.pack(fill=BOTH, expand=True, padx=3, pady=3)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    # DB
    def init_db(self):
        conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS student(Dep TEXT, course TEXT, Year TEXT, Semester TEXT,
            Student_id TEXT PRIMARY KEY, Name TEXT, Division TEXT, Roll TEXT, Gender TEXT, Dob TEXT,
            Email TEXT, Phone TEXT, Address TEXT, Teacher TEXT, PhotoSample TEXT)""")
        conn.commit(); conn.close()

    def add_data(self):
        if self.var_dep.get() == "Select Dept" or not self.var_std_name.get() or not self.var_std_id.get():
            messagebox.showerror("Error", "All Fields required"); return
        try:
            conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
            cur.execute("INSERT INTO student VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(),
                self.var_std_id.get(), self.var_std_name.get(), self.var_div.get(), self.var_roll.get(),
                self.var_gender.get(), self.var_dob.get(), self.var_email.get(), self.var_phone.get(),
                self.var_address.get(), self.var_teacher.get(), self.var_radio1.get()))
            conn.commit(); conn.close(); self.fetch_data()
            messagebox.showinfo("Success", "Student added!")
        except Exception as e: messagebox.showerror("Error", str(e))

    def fetch_data(self):
        conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
        cur.execute("SELECT * FROM student"); rows = cur.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for row in rows: self.student_table.insert("", END, values=row)
        conn.close()

    def get_cursor(self, event=""):
        f = self.student_table.focus(); d = self.student_table.item(f)["values"]
        if not d: return
        vs = [self.var_dep, self.var_course, self.var_year, self.var_semester, self.var_std_id,
              self.var_std_name, self.var_div, self.var_roll, self.var_gender, self.var_dob,
              self.var_email, self.var_phone, self.var_address, self.var_teacher, self.var_radio1]
        for v, val in zip(vs, d): v.set(val)

    def update_data(self):
        if self.var_dep.get() == "Select Dept" or not self.var_std_name.get() or not self.var_std_id.get():
            messagebox.showerror("Error", "All Fields required"); return
        try:
            if messagebox.askyesno("Update", "Update student?"):
                conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
                cur.execute("""UPDATE student SET Dep=?,course=?,Year=?,Semester=?,Name=?,Division=?,Roll=?,
                    Gender=?,Dob=?,Email=?,Phone=?,Address=?,Teacher=?,PhotoSample=? WHERE Student_id=?""",
                    (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(),
                     self.var_std_name.get(), self.var_div.get(), self.var_roll.get(), self.var_gender.get(),
                     self.var_dob.get(), self.var_email.get(), self.var_phone.get(), self.var_address.get(),
                     self.var_teacher.get(), self.var_radio1.get(), self.var_std_id.get()))
                conn.commit(); conn.close(); self.fetch_data()
                messagebox.showinfo("Success", "Updated!")
        except Exception as e: messagebox.showerror("Error", str(e))

    def delete_data(self):
        if not self.var_std_id.get(): messagebox.showerror("Error", "ID required"); return
        try:
            if messagebox.askyesno("Delete", "Delete?"):
                conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
                cur.execute("DELETE FROM student WHERE Student_id=?", (self.var_std_id.get(),))
                conn.commit(); conn.close(); self.fetch_data()
        except Exception as e: messagebox.showerror("Error", str(e))

    def reset_data(self):
        self.var_dep.set("Select Dept"); self.var_course.set("Select Course")
        self.var_year.set("Select Year"); self.var_semester.set("Select Sem")
        for v in [self.var_std_id, self.var_std_name, self.var_roll, self.var_dob,
                  self.var_email, self.var_phone, self.var_address, self.var_teacher, self.var_radio1]: v.set("")
        self.var_div.set("A"); self.var_gender.set("Male")

    def search_data(self):
        q = self.search_var.get().strip()
        if not q: self.fetch_data(); return
        conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
        cur.execute("SELECT * FROM student WHERE Name LIKE ? OR Student_id LIKE ?", (f"%{q}%", f"%{q}%"))
        rows = cur.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for row in rows: self.student_table.insert("", END, values=row)
        conn.close()

    def generate_dataset(self):
        if self.var_dep.get() == "Select Dept" or not self.var_std_name.get() or not self.var_std_id.get():
            messagebox.showerror("Error", "All Fields required"); return
        try:
            conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM student"); count = cur.fetchone()[0]
            cur.execute("""UPDATE student SET Dep=?,course=?,Year=?,Semester=?,Name=?,Division=?,Roll=?,
                Gender=?,Dob=?,Email=?,Phone=?,Address=?,Teacher=?,PhotoSample=? WHERE Student_id=?""",
                (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(),
                 self.var_std_name.get(), self.var_div.get(), self.var_roll.get(), self.var_gender.get(),
                 self.var_dob.get(), self.var_email.get(), self.var_phone.get(), self.var_address.get(),
                 self.var_teacher.get(), self.var_radio1.get(), self.var_std_id.get()))
            conn.commit(); self.fetch_data(); conn.close()
            os.makedirs("Data", exist_ok=True)
            fc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
            def face_cropped(img):
                g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = fc.detectMultiScale(g, 1.3, 5)
                for (x, y, w, h) in faces: return img[y:y+h, x:x+w]
                return None
            cap = cv2.VideoCapture(0); img_id = 0
            while True:
                ret, frame = cap.read(); cropped = face_cropped(frame)
                if cropped is not None:
                    img_id += 1; face = cv2.resize(cropped, (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                    cv2.imwrite(f"Data/user.{count}.{img_id}.jpg", face)
                    cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                    cv2.imshow("Capturing Faces", face)
                if cv2.waitKey(1) == 13 or img_id == 100: break
            cap.release(); cv2.destroyAllWindows(); self.reset_data()
            messagebox.showinfo("Done", f"Captured {img_id} photos!")
        except Exception as e: messagebox.showerror("Error", str(e))

    @staticmethod
    def _dk(c, f=0.75):
        c = c.lstrip('#'); r, g, b = int(c[:2], 16), int(c[2:4], 16), int(c[4:], 16)
        return f"#{int(r*f):02x}{int(g*f):02x}{int(b*f):02x}"
