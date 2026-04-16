import customtkinter as ctk


class DeveloperPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.create_widgets()

    def create_widgets(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(18, 8))
        ctk.CTkLabel(header, text="DEVELOPER", font=ctk.CTkFont(size=11), text_color="#00d4aa").pack(anchor="w")
        ctk.CTkLabel(header, text="About the Creator",
                     font=ctk.CTkFont(size=22, weight="bold"), text_color="#ffffff").pack(anchor="w", pady=(2, 0))

        card = ctk.CTkFrame(self, fg_color="#161616", corner_radius=16)
        card.pack(fill="both", expand=True, padx=30, pady=10)

        center = ctk.CTkFrame(card, fg_color="transparent")
        center.place(relx=0.5, rely=0.4, anchor="center")

        avatar = ctk.CTkFrame(center, width=90, height=90, corner_radius=45, fg_color="#1a1a1a",
                               border_width=2, border_color="#00d4aa")
        avatar.pack(pady=8); avatar.pack_propagate(False)
        ctk.CTkLabel(avatar, text="👨‍💻", font=ctk.CTkFont(size=38)).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(center, text="DEVELOPER",
                     font=ctk.CTkFont(size=20, weight="bold"), text_color="#ffffff").pack(pady=(10, 2))
        ctk.CTkLabel(center, text="Full Stack Developer",
                     font=ctk.CTkFont(size=12), text_color="#00d4aa").pack()

        info_frame = ctk.CTkFrame(center, fg_color="transparent")
        info_frame.pack(pady=18)

        for label, value in [("Email", "developer@gmail.com"), ("University", "JIMS Engineering"),
                              ("Focus", "Face Recognition & AI"), ("Project", "FaceAttend v2.0")]:
            row = ctk.CTkFrame(info_frame, fg_color="#1a1a1a", corner_radius=8)
            row.pack(fill="x", pady=3, padx=10)
            inner = ctk.CTkFrame(row, fg_color="transparent"); inner.pack(padx=14, pady=7, fill="x")
            ctk.CTkLabel(inner, text=label, width=100, anchor="w", text_color="#505050",
                        font=ctk.CTkFont(size=11, weight="bold")).pack(side="left")
            ctk.CTkLabel(inner, text=value, text_color="#c0c0c0",
                        font=ctk.CTkFont(size=11)).pack(side="left")
