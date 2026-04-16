import customtkinter as ctk
from tkinter import messagebox
import cv2, os
import numpy as np
from PIL import Image


class TrainPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.create_widgets()

    def create_widgets(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(18, 8))
        ctk.CTkLabel(header, text="TRAINING", font=ctk.CTkFont(size=11), text_color="#00d4aa").pack(anchor="w")
        ctk.CTkLabel(header, text="Build AI Recognition Model",
                     font=ctk.CTkFont(size=22, weight="bold"), text_color="#ffffff").pack(anchor="w", pady=(2, 0))

        card = ctk.CTkFrame(self, fg_color="#161616", corner_radius=16)
        card.pack(fill="both", expand=True, padx=30, pady=10)

        center = ctk.CTkFrame(card, fg_color="transparent")
        center.place(relx=0.5, rely=0.4, anchor="center")

        # Icon
        icon = ctk.CTkFrame(center, width=80, height=80, corner_radius=40, fg_color="#1a1a1a",
                             border_width=2, border_color="#00d4aa")
        icon.pack(pady=8); icon.pack_propagate(False)
        ctk.CTkLabel(icon, text="🧠", font=ctk.CTkFont(size=34)).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(center, text="TRAIN THE AI MODEL",
                     font=ctk.CTkFont(size=16, weight="bold"), text_color="#ffffff").pack(pady=(10, 3))
        ctk.CTkLabel(center, text="Process all captured face photographs and\nbuild the LBPH Face Recognizer model.",
                     font=ctk.CTkFont(size=12), text_color="#505050", justify="center").pack(pady=5)

        self.status_label = ctk.CTkLabel(center, text="Status: Ready",
                                          font=ctk.CTkFont(size=12), text_color="#505050")
        self.status_label.pack(pady=8)

        self.progress = ctk.CTkProgressBar(center, width=350, height=10, corner_radius=5,
                                            progress_color="#00d4aa", fg_color="#1a1a1a")
        self.progress.set(0); self.progress.pack(pady=6)

        ctk.CTkButton(center, text="START TRAINING", font=ctk.CTkFont(size=14, weight="bold"),
                      fg_color="#00d4aa", hover_color="#00b894", text_color="#000000",
                      width=250, height=42, corner_radius=8,
                      command=self.train_classifier).pack(pady=16)

        stats = ctk.CTkFrame(card, fg_color="#1a1a1a", corner_radius=10)
        stats.place(relx=0.5, rely=0.82, anchor="center")
        self.samples_label = ctk.CTkLabel(stats, text="Samples: --", font=ctk.CTkFont(size=11), text_color="#505050")
        self.samples_label.pack(side="left", padx=18, pady=8)
        self.ids_label = ctk.CTkLabel(stats, text="Identities: --", font=ctk.CTkFont(size=11), text_color="#505050")
        self.ids_label.pack(side="left", padx=18, pady=8)
        self.count_samples()

    def count_samples(self):
        if os.path.exists("Data"):
            files = [f for f in os.listdir("Data") if f.endswith('.jpg')]
            ids = set()
            for f in files:
                try: ids.add(f.split('.')[1])
                except: pass
            self.samples_label.configure(text=f"Samples: {len(files)}")
            self.ids_label.configure(text=f"Identities: {len(ids)}")

    def train_classifier(self):
        if not os.path.exists("Data") or not os.listdir("Data"):
            messagebox.showerror("Error", "No training data!"); return
        self.status_label.configure(text="Training...", text_color="#00d4aa")
        self.progress.set(0.1); self.update()
        try:
            path = [os.path.join("Data", f) for f in os.listdir("Data") if f.endswith('.jpg')]
            faces, ids = [], []; total = len(path)
            for idx, p in enumerate(path):
                img = Image.open(p).convert('L')
                faces.append(np.array(img, 'uint8'))
                ids.append(int(os.path.split(p)[1].split('.')[1]))
                self.progress.set((idx + 1) / total)
                if idx % 10 == 0: self.status_label.configure(text=f"Processing {idx+1}/{total}..."); self.update()
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, np.array(ids)); clf.write("classifier.xml")
            self.progress.set(1.0)
            self.status_label.configure(text="✓ Training Complete!", text_color="#00d4aa")
            self.count_samples()
            messagebox.showinfo("Done", f"Trained with {total} images!")
        except Exception as e:
            self.status_label.configure(text="✗ Failed", text_color="#ff6b6b")
            messagebox.showerror("Error", str(e))
