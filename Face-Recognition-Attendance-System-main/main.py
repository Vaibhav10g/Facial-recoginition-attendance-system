import customtkinter as ctk
from datetime import datetime
import os
import sqlite3
from PIL import Image, ImageTk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

from pages.student_page import StudentPage
from pages.train_page import TrainPage
from pages.recognition_page import RecognitionPage
from pages.attendance_page import AttendancePage
from pages.developer_page import DeveloperPage
from pages.help_page import HelpPage


class FaceRecognitionApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("FaceAttend")
        self.geometry("1420x850")
        self.minsize(1200, 700)
        self.configure(fg_color="#0f0f0f")

        self.current_page = None
        self.pages = {}

        self.create_layout()
        self.show_page("home")

    def create_layout(self):
        # ===== TOP NAVBAR =====
        navbar = ctk.CTkFrame(self, height=56, fg_color="#161616", corner_radius=0)
        navbar.pack(fill="x")
        navbar.pack_propagate(False)

        # Brand left
        brand = ctk.CTkFrame(navbar, fg_color="transparent")
        brand.pack(side="left", padx=25)

        # Logo dot
        dot = ctk.CTkFrame(brand, width=10, height=10, corner_radius=5, fg_color="#00d4aa")
        dot.pack(side="left", pady=20)
        ctk.CTkLabel(brand, text="  FACEATTEND",
                     font=ctk.CTkFont(family="SF Pro Display", size=16, weight="bold"),
                     text_color="#ffffff").pack(side="left")

        # Nav links center
        nav_center = ctk.CTkFrame(navbar, fg_color="transparent")
        nav_center.pack(side="left", padx=40)

        self.nav_buttons = {}
        nav_items = [
            ("Dashboard", "home"),
            ("Students", "students"),
            ("Recognition", "recognition"),
            ("Training", "training"),
            ("Attendance", "attendance"),
            ("Developer", "developer"),
            ("Help", "help"),
        ]

        for label, key in nav_items:
            btn = ctk.CTkButton(
                nav_center,
                text=label,
                font=ctk.CTkFont(size=13),
                fg_color="transparent",
                text_color="#707070",
                hover_color="#1f1f1f",
                height=56,
                corner_radius=0,
                width=90,
                command=lambda k=key: self.show_page(k)
            )
            btn.pack(side="left", padx=1)
            self.nav_buttons[key] = btn

        # Right side: clock + exit
        right = ctk.CTkFrame(navbar, fg_color="transparent")
        right.pack(side="right", padx=20)

        self.clock_label = ctk.CTkLabel(right, text="",
                                         font=ctk.CTkFont(size=12),
                                         text_color="#505050")
        self.clock_label.pack(side="left", padx=15)
        self.update_clock()

        exit_btn = ctk.CTkButton(right, text="Exit",
                                  font=ctk.CTkFont(size=12),
                                  fg_color="transparent",
                                  text_color="#ff6b6b",
                                  hover_color="#1a1010",
                                  border_width=1,
                                  border_color="#331a1a",
                                  width=60, height=30,
                                  corner_radius=6,
                                  command=self.exit_app)
        exit_btn.pack(side="left")

        # Thin accent line under navbar
        ctk.CTkFrame(self, height=1, fg_color="#1f1f1f", corner_radius=0).pack(fill="x")

        # ===== CONTENT AREA =====
        self.content_area = ctk.CTkFrame(self, fg_color="#0f0f0f", corner_radius=0)
        self.content_area.pack(fill="both", expand=True)

    def show_page(self, page_key):
        if self.current_page:
            self.current_page.pack_forget()

        for key, btn in self.nav_buttons.items():
            btn.configure(fg_color="transparent", text_color="#707070")

        if page_key in self.nav_buttons:
            self.nav_buttons[page_key].configure(fg_color="#1a1a1a", text_color="#00d4aa")

        if page_key not in self.pages:
            if page_key == "home":
                self.pages[page_key] = self.create_home_page()
            elif page_key == "students":
                self.pages[page_key] = StudentPage(self.content_area)
            elif page_key == "recognition":
                self.pages[page_key] = RecognitionPage(self.content_area)
            elif page_key == "training":
                self.pages[page_key] = TrainPage(self.content_area)
            elif page_key == "attendance":
                self.pages[page_key] = AttendancePage(self.content_area)
            elif page_key == "developer":
                self.pages[page_key] = DeveloperPage(self.content_area)
            elif page_key == "help":
                self.pages[page_key] = HelpPage(self.content_area)

        self.current_page = self.pages[page_key]
        self.current_page.pack(fill="both", expand=True)

    def create_home_page(self):
        page = ctk.CTkFrame(self.content_area, fg_color="transparent")

        # Hero section
        hero = ctk.CTkFrame(page, fg_color="#161616", corner_radius=16, height=300)
        hero.pack(fill="x", padx=30, pady=(25, 15))
        hero.pack_propagate(False)

        # Left: Text content
        hero_content = ctk.CTkFrame(hero, fg_color="transparent")
        hero_content.pack(side="left", padx=45, pady=40)

        greeting = "GOOD MORNING" if datetime.now().hour < 12 else "GOOD AFTERNOON" if datetime.now().hour < 17 else "GOOD EVENING"

        ctk.CTkLabel(hero_content, text=greeting,
                     font=ctk.CTkFont(size=12),
                     text_color="#00d4aa").pack(anchor="w")

        ctk.CTkLabel(hero_content, text="SMART FACE\nRECOGNITION\nATTENDANCE",
                     font=ctk.CTkFont(size=38, weight="bold"),
                     text_color="#ffffff",
                     justify="left").pack(anchor="w", pady=(8, 5))

        ctk.CTkLabel(hero_content, text="TRANSFORM ANY CAMERA INTO A SMART\nATTENDANCE TRACKING SYSTEM",
                     font=ctk.CTkFont(size=11),
                     text_color="#505050",
                     justify="left").pack(anchor="w", pady=(5, 12))

        ctk.CTkButton(hero_content, text="START NOW",
                      font=ctk.CTkFont(size=13, weight="bold"),
                      fg_color="#00d4aa", hover_color="#00b894",
                      text_color="#000000",
                      width=140, height=38, corner_radius=8,
                      command=lambda: self.show_page("recognition")).pack(anchor="w")

        # Right: Hero image
        try:
            hero_img_path = os.path.join(os.path.dirname(__file__), "img", "hero_face.jpg")
            self.hero_photo = ctk.CTkImage(Image.open(hero_img_path), size=(300, 300))
            img_label = ctk.CTkLabel(hero, text="", image=self.hero_photo)
            img_label.pack(side="right", padx=(0, 30), pady=0)
        except Exception:
            pass

        # Stats section
        stats_frame = ctk.CTkFrame(page, fg_color="transparent")
        stats_frame.pack(fill="x", padx=30, pady=5)

        student_count = 0
        try:
            conn = sqlite3.connect("face_recognizer.db")
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM student")
            student_count = cur.fetchone()[0]
            conn.close()
        except:
            pass

        photo_count = len([f for f in os.listdir("Data") if f.endswith('.jpg')]) if os.path.exists("Data") else 0
        model_ok = os.path.exists("classifier.xml")
        atten_count = 0
        if os.path.exists("attendance.csv"):
            try:
                with open("attendance.csv") as f:
                    atten_count = sum(1 for l in f if l.strip())
            except:
                pass

        cards = [
            ("Students Registered", str(student_count), "#00d4aa"),
            ("Photo Samples", str(photo_count), "#6c5ce7"),
            ("AI Model", "Ready" if model_ok else "Not Trained", "#00d4aa" if model_ok else "#ff6b6b"),
            ("Attendance Logs", str(atten_count), "#0984e3"),
        ]

        for title, value, color in cards:
            card = ctk.CTkFrame(stats_frame, fg_color="#161616", corner_radius=12, height=90)
            card.pack(side="left", fill="both", expand=True, padx=6)
            card.pack_propagate(False)

            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(padx=20, pady=15, fill="both")

            ctk.CTkLabel(inner, text=title,
                        font=ctk.CTkFont(size=11),
                        text_color="#505050").pack(anchor="w")
            ctk.CTkLabel(inner, text=value,
                        font=ctk.CTkFont(size=26, weight="bold"),
                        text_color=color).pack(anchor="w")

        # Quick Actions
        ctk.CTkLabel(page, text="QUICK ACTIONS",
                     font=ctk.CTkFont(size=11),
                     text_color="#505050").pack(anchor="w", padx=36, pady=(18, 8))

        actions_frame = ctk.CTkFrame(page, fg_color="transparent")
        actions_frame.pack(fill="x", padx=30)

        actions = [
            ("Add Student", "Register new students and\ncapture face photographs", "#00d4aa", "students"),
            ("Train Model", "Build AI model from\ncaptured face data", "#6c5ce7", "training"),
            ("Recognize", "Start live camera\nface identification", "#00d4aa", "recognition"),
            ("Attendance", "View and export\nattendance records", "#0984e3", "attendance"),
        ]

        for text, desc, color, key in actions:
            card = ctk.CTkFrame(actions_frame, fg_color="#161616", corner_radius=12)
            card.pack(side="left", fill="both", expand=True, padx=6, pady=6)

            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(padx=20, pady=18, fill="both")

            ctk.CTkLabel(inner, text=text,
                        font=ctk.CTkFont(size=14, weight="bold"),
                        text_color="#ffffff").pack(anchor="w")
            ctk.CTkLabel(inner, text=desc,
                        font=ctk.CTkFont(size=11),
                        text_color="#505050",
                        justify="left").pack(anchor="w", pady=(4, 10))

            ctk.CTkButton(inner, text="Open →", fg_color=color,
                          hover_color=self._darken(color),
                          text_color="#000000",
                          width=80, height=28, corner_radius=6,
                          font=ctk.CTkFont(size=11, weight="bold"),
                          command=lambda k=key: self.show_page(k)).pack(anchor="w")

        # Footer
        ctk.CTkLabel(page, text="FaceAttend v2.0",
                     font=ctk.CTkFont(size=10),
                     text_color="#252525").pack(side="bottom", pady=10)

        return page

    def update_clock(self):
        now = datetime.now()
        self.clock_label.configure(text=now.strftime("%I:%M %p  •  %b %d"))
        self.after(1000, self.update_clock)

    def exit_app(self):
        from tkinter import messagebox
        if messagebox.askyesno("Exit", "Exit FaceAttend?"):
            self.destroy()

    @staticmethod
    def _darken(hex_color, factor=0.75):
        hex_color = hex_color.lstrip('#')
        r, g, b = int(hex_color[:2], 16), int(hex_color[2:4], 16), int(hex_color[4:], 16)
        return f"#{int(r*factor):02x}{int(g*factor):02x}{int(b*factor):02x}"


if __name__ == "__main__":
    app = FaceRecognitionApp()
    app.mainloop()