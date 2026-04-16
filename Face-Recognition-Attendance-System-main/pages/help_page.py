import customtkinter as ctk


class HelpPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.create_widgets()

    def create_widgets(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(18, 8))
        ctk.CTkLabel(header, text="HELP", font=ctk.CTkFont(size=11), text_color="#00d4aa").pack(anchor="w")
        ctk.CTkLabel(header, text="How to Use FaceAttend",
                     font=ctk.CTkFont(size=22, weight="bold"), text_color="#ffffff").pack(anchor="w", pady=(2, 0))

        card = ctk.CTkFrame(self, fg_color="#161616", corner_radius=16)
        card.pack(fill="both", expand=True, padx=30, pady=10)

        scroll = ctk.CTkScrollableFrame(card, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=8, pady=8)

        steps = [
            ("01", "Add a Student", "Go to Students → Fill details → Click Save"),
            ("02", "Capture Photos", "Select 'Take Photo' → Click Capture → Camera takes 100 shots"),
            ("03", "Train Model", "Go to Training → Click Start → Wait for completion"),
            ("04", "Recognize", "Go to Recognition → Click Start → Press ESC to stop"),
            ("05", "Attendance", "Go to Attendance → Records auto-load from CSV"),
        ]

        for num, title, desc in steps:
            step = ctk.CTkFrame(scroll, fg_color="#1a1a1a", corner_radius=10)
            step.pack(fill="x", padx=8, pady=3)

            content = ctk.CTkFrame(step, fg_color="transparent")
            content.pack(fill="x", padx=14, pady=10)

            top = ctk.CTkFrame(content, fg_color="transparent"); top.pack(fill="x")
            ctk.CTkLabel(top, text=num, font=ctk.CTkFont(size=18, weight="bold"),
                        text_color="#00d4aa", width=35).pack(side="left")
            ctk.CTkLabel(top, text=title, font=ctk.CTkFont(size=13, weight="bold"),
                        text_color="#ffffff").pack(side="left", padx=5)

            ctk.CTkLabel(content, text=desc, font=ctk.CTkFont(size=11),
                        text_color="#606060", anchor="w").pack(anchor="w", padx=40, pady=(2, 0))

        ctk.CTkLabel(scroll, text="TIPS", font=ctk.CTkFont(size=10), text_color="#505050").pack(anchor="w", padx=12, pady=(12, 4))

        for tip in ["Good lighting for better accuracy", "Different angles when capturing photos",
                    "Re-train after adding students", "Min 50 photos per student"]:
            t = ctk.CTkFrame(scroll, fg_color="#1a1a1a", corner_radius=6)
            t.pack(fill="x", padx=8, pady=2)
            ctk.CTkLabel(t, text=f"→  {tip}", font=ctk.CTkFont(size=10),
                        text_color="#505050", anchor="w").pack(padx=12, pady=4, anchor="w")
