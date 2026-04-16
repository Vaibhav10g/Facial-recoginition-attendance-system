import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
import sqlite3, cv2, os


class RecognitionPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.create_widgets()

    def create_widgets(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(18, 8))
        ctk.CTkLabel(header, text="RECOGNITION", font=ctk.CTkFont(size=11), text_color="#00d4aa").pack(anchor="w")
        ctk.CTkLabel(header, text="Live Face Identification",
                     font=ctk.CTkFont(size=22, weight="bold"), text_color="#ffffff").pack(anchor="w", pady=(2, 0))

        card = ctk.CTkFrame(self, fg_color="#161616", corner_radius=16)
        card.pack(fill="both", expand=True, padx=30, pady=10)

        center = ctk.CTkFrame(card, fg_color="transparent")
        center.place(relx=0.5, rely=0.4, anchor="center")

        icon = ctk.CTkFrame(center, width=80, height=80, corner_radius=40, fg_color="#1a1a1a",
                             border_width=2, border_color="#00d4aa")
        icon.pack(pady=8); icon.pack_propagate(False)
        ctk.CTkLabel(icon, text="📹", font=ctk.CTkFont(size=34)).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(center, text="LIVE FACE RECOGNITION",
                     font=ctk.CTkFont(size=16, weight="bold"), text_color="#ffffff").pack(pady=(10, 3))
        ctk.CTkLabel(center, text="Opens camera to identify registered faces.\nAttendance is automatically marked.",
                     font=ctk.CTkFont(size=12), text_color="#505050", justify="center").pack(pady=5)

        self.status_label = ctk.CTkLabel(center, text="Status: Ready",
                                          font=ctk.CTkFont(size=12), text_color="#505050")
        self.status_label.pack(pady=8)

        ctk.CTkButton(center, text="START RECOGNITION", font=ctk.CTkFont(size=14, weight="bold"),
                      fg_color="#00d4aa", hover_color="#00b894", text_color="#000000",
                      width=250, height=42, corner_radius=8,
                      command=self.face_recog).pack(pady=16)

        tips = ctk.CTkFrame(card, fg_color="transparent")
        tips.place(relx=0.5, rely=0.82, anchor="center")
        for txt in ["Good lighting", "Face camera directly", "Press ESC to stop"]:
            t = ctk.CTkFrame(tips, fg_color="#1a1a1a", corner_radius=8)
            t.pack(side="left", padx=6)
            ctk.CTkLabel(t, text=txt, font=ctk.CTkFont(size=10), text_color="#505050").pack(padx=12, pady=6)

    def mark_attendance(self, i, r, n, d):
        try:
            with open("attendance.csv", "r+", newline="\n") as f:
                names = [line.split(",")[0] for line in f.readlines()]
                if i not in names and r not in names and n not in names:
                    now = datetime.now()
                    f.writelines(f"\n{i},{r},{n},{d},{now.strftime('%H:%M:%S')},{now.strftime('%d/%m/%Y')},Present")
        except FileNotFoundError:
            with open("attendance.csv", "w", newline="\n") as f:
                now = datetime.now()
                f.write(f"{i},{r},{n},{d},{now.strftime('%H:%M:%S')},{now.strftime('%d/%m/%Y')},Present")

    def face_recog(self):
        if not os.path.exists("classifier.xml"):
            messagebox.showerror("Error", "No model! Train first."); return
        self.status_label.configure(text="Camera Active...", text_color="#00d4aa"); self.update()

        faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create(); clf.read("classifier.xml")
        cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION); cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        while True:
            ret, img = cap.read()
            if not ret: break
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = faceCascade.detectMultiScale(gray, 1.1, 10)

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)
                id, predict = clf.predict(gray[y:y+h, x:x+w])
                confidence = int(100 * (1 - predict / 300))

                conn = sqlite3.connect("face_recognizer.db"); cur = conn.cursor()
                cur.execute("SELECT Student_id, Name, Roll, Dep FROM student WHERE Student_id=?", (str(id),))
                result = cur.fetchone()
                if not result:
                    cur.execute("SELECT Student_id, Name, Roll, Dep FROM student")
                    all_s = cur.fetchall()
                    if all_s and 1 <= id <= len(all_s): result = all_s[id - 1]
                conn.close()

                if result: i, n, r, d = str(result[0]), str(result[1]), str(result[2]), str(result[3])
                else: i, n, r, d = "Unknown", "Unknown", "Unknown", "Unknown"

                if confidence > 50:
                    cv2.rectangle(img, (x, max(0, y-110)), (x+w, y), (50, 50, 50), -1)
                    cv2.putText(img, f"ID:{i}", (x+5, max(20, y-85)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Name:{n}", (x+5, max(40, y-65)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Roll:{r}", (x+5, max(60, y-45)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Dep:{d}", (x+5, max(80, y-25)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Conf:{confidence}%", (x+5, max(100, y-5)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                    self.mark_attendance(i, r, n, d)
                else:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                    cv2.rectangle(img, (x, max(0, y-30)), (x+w, y), (50, 50, 50), -1)
                    cv2.putText(img, f"Unknown ({confidence}%)", (x+5, max(20, y-8)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

            cv2.imshow("Face Recognition - Press ESC to exit", img)
            if cv2.waitKey(10) & 0xFF == 27: break
        cap.release(); cv2.destroyAllWindows()
        self.status_label.configure(text="Stopped", text_color="#505050")
