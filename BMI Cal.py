import tkinter as tk
import customtkinter as ctk
import math

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BMICalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("BMI Calculator")
        self.geometry("1020x620")
        self.resizable(False, False)
        self.configure(fg_color="#0d1117")

        self.card_color  = "#161b22"
        self.card2_color = "#1c2333"
        self.cyan_color  = "#00d4ff"
        self.cyan_dim    = "#0a2535"
        self.text_gray   = "#8b949e"
        self.text_light  = "#c9d1d9"

        self.colors = {
            "underweight": "#58a6ff",
            "normal":      "#3fb950",
            "overweight":  "#e3b341",
            "obese":       "#f85149",
        }
        self.colors_dim = {
            "underweight": "#0d2744",
            "normal":      "#0d2e1a",
            "overweight":  "#2e1f06",
            "obese":       "#2e0d0b",
        }

        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        self._build_left()
        self._build_right()
        self.draw_gauge(22.9)
        self.draw_chart("normal")

    # ─────────────────────────── LEFT PANEL ───────────────────────────
    def _build_left(self):
        panel = ctk.CTkFrame(self, fg_color="transparent")
        panel.grid(row=0, column=0, padx=(30, 12), pady=30, sticky="nsew")

        # ── Title
        title_row = ctk.CTkFrame(panel, fg_color="transparent")
        title_row.pack(fill="x", pady=(0, 28))
        ctk.CTkLabel(title_row, text="BMI", font=("Inter", 26, "bold"),
                     text_color="white").pack(side="left")
        ctk.CTkLabel(title_row, text=" Calculator", font=("Inter", 26),
                     text_color=self.cyan_color).pack(side="left")
        ctk.CTkLabel(title_row, text="  Pro", font=("Inter", 11),
                     text_color=self.text_gray).pack(side="left", pady=(6, 0))

        # ── Slider cards
        self.weight_frame = self._slider_card(panel, "⚖  Weight", "kg", 40, 150, 72.5)
        self.weight_frame.pack(fill="x", pady=(0, 14))
        self.weight_slider = self.weight_frame.slider
        self.weight_label  = self.weight_frame.val_lbl

        self.height_frame = self._slider_card(panel, "↕  Height", "cm", 140, 210, 178.0)
        self.height_frame.pack(fill="x", pady=(0, 30))
        self.height_slider = self.height_frame.slider
        self.height_label  = self.height_frame.val_lbl

        # ── Buttons
        ctk.CTkButton(
            panel, text="Calculate BMI",
            fg_color=self.cyan_color, hover_color="#00b0d4",
            text_color="#000000", font=("Inter", 15, "bold"),
            height=52, corner_radius=14, command=self.calculate_bmi
        ).pack(fill="x", pady=(0, 10))

        ctk.CTkButton(
            panel, text="Reset to Default",
            fg_color="transparent", hover_color="#1c2333",
            text_color=self.text_gray, font=("Inter", 13),
            height=42, corner_radius=14,
            border_width=1, border_color="#30363d",
            command=self.clear_fields
        ).pack(fill="x")

    def _slider_card(self, parent, title, unit, lo, hi, start):
        frame = ctk.CTkFrame(parent, fg_color=self.card_color,
                             corner_radius=16, height=118)
        frame.pack_propagate(False)

        # header row
        hdr = ctk.CTkFrame(frame, fg_color="transparent")
        hdr.pack(fill="x", padx=18, pady=(14, 0))

        ctk.CTkLabel(hdr, text=title, font=("Inter", 13, "bold"),
                     text_color=self.text_light).pack(side="left")

        badge = ctk.CTkFrame(hdr, fg_color=self.cyan_dim, corner_radius=8)
        badge.pack(side="right")
        val_lbl = ctk.CTkLabel(badge, text=f"{start:.1f} {unit}",
                                font=("Inter", 13, "bold"),
                                text_color=self.cyan_color, padx=10, pady=3)
        val_lbl.pack()

        # slider
        slider = ctk.CTkSlider(
            frame, from_=lo, to=hi,
            button_color=self.cyan_color, button_hover_color="white",
            progress_color=self.cyan_color, fg_color="#21262d",
            command=lambda v: self._sync_labels()
        )
        slider.set(start)
        slider.pack(fill="x", padx=18, pady=(8, 0))

        # range labels
        rng = ctk.CTkFrame(frame, fg_color="transparent")
        rng.pack(fill="x", padx=18, pady=(3, 0))
        ctk.CTkLabel(rng, text=f"{lo} {unit}", font=("Inter", 10),
                     text_color=self.text_gray).pack(side="left")
        ctk.CTkLabel(rng, text=f"{hi} {unit}", font=("Inter", 10),
                     text_color=self.text_gray).pack(side="right")

        frame.slider  = slider
        frame.val_lbl = val_lbl
        return frame

    # ─────────────────────────── RIGHT PANEL ──────────────────────────
    def _build_right(self):
        panel = ctk.CTkFrame(self, fg_color=self.card_color, corner_radius=24)
        panel.grid(row=0, column=1, padx=(12, 30), pady=30, sticky="nsew")

        # gauge
        self.gauge_canvas = tk.Canvas(panel, width=360, height=210,
                                      bg=self.card_color, highlightthickness=0)
        self.gauge_canvas.pack(pady=(22, 0))

        # BMI number
        self.bmi_val_lbl = ctk.CTkLabel(panel, text="22.9",
                                         font=("Inter", 54, "bold"),
                                         text_color="white")
        self.bmi_val_lbl.pack(pady=(0, 0))

        ctk.CTkLabel(panel, text="Body Mass Index",
                     font=("Inter", 12), text_color=self.text_gray).pack()

        self.cat_lbl = ctk.CTkLabel(panel, text="Normal Weight",
                                     font=("Inter", 20, "bold"),
                                     text_color=self.colors["normal"])
        self.cat_lbl.pack(pady=(8, 2))

        self.range_lbl = ctk.CTkLabel(panel, text="Healthy range: 18.5 – 24.9",
                                       font=("Inter", 12),
                                       text_color=self.text_gray)
        self.range_lbl.pack()

        # info strip
        strip = ctk.CTkFrame(panel, fg_color=self.card2_color, corner_radius=16)
        strip.pack(fill="x", padx=20, pady=16)

        left_strip = ctk.CTkFrame(strip, fg_color="transparent")
        left_strip.pack(side="left", padx=22, pady=16)

        ctk.CTkLabel(left_strip, text="BODY COMPOSITION",
                     font=("Inter", 9, "bold"),
                     text_color=self.text_gray).pack(anchor="w")
        self.comp_lbl = ctk.CTkLabel(left_strip, text="Healthy",
                                      font=("Inter", 17, "bold"),
                                      text_color=self.colors["normal"])
        self.comp_lbl.pack(anchor="w", pady=(2, 10))

        ctk.CTkLabel(left_strip, text="HEALTH RISK",
                     font=("Inter", 9, "bold"),
                     text_color=self.text_gray).pack(anchor="w")
        self.risk_lbl = ctk.CTkLabel(left_strip, text="Low",
                                      font=("Inter", 17, "bold"),
                                      text_color="white")
        self.risk_lbl.pack(anchor="w", pady=(2, 0))

        # divider
        ctk.CTkFrame(strip, fg_color="#30363d", width=1).pack(
            side="left", fill="y", pady=12)

        self.chart_canvas = tk.Canvas(strip, width=170, height=100,
                                       bg=self.card2_color, highlightthickness=0)
        self.chart_canvas.pack(side="right", padx=18, pady=10)

    # ─────────────────────────── DRAWING ──────────────────────────────
    def draw_gauge(self, bmi):
        c = self.gauge_canvas
        c.delete("all")
        cx, cy, r, w = 180, 195, 130, 20

        # shadow track
        c.create_arc(cx-r, cy-r, cx+r, cy+r,
                     start=0, extent=180,
                     outline="#21262d", width=w + 6, style="arc")

        # coloured segments
        for start, extent, key in [
            (180, 45, "underweight"),
            (135, 55, "normal"),
            (80,  40, "overweight"),
            (40,  40, "obese"),
        ]:
            c.create_arc(cx-r, cy-r, cx+r, cy+r,
                         start=start, extent=-extent,
                         outline=self.colors[key], width=w, style="arc")

        # zone labels outside the arc
        def zone_label(mid_deg, lines, key):
            rad = math.radians(mid_deg)
            lx = cx + (r + 32) * math.cos(rad)
            ly = cy - (r + 32) * math.sin(rad)
            c.create_text(lx, ly, text=lines, fill=self.colors[key],
                          font=("Segoe UI", 8, "bold"), justify="center")

        zone_label(157, "Under\nweight", "underweight")
        zone_label(107, "Normal",        "normal")
        zone_label(60,  "Over\nweight",  "overweight")
        zone_label(20,  "Obese",         "obese")

        # needle
        clamped = max(15, min(40, bmi))
        angle = 180 - ((clamped - 15) / 25 * 180)
        rad   = math.radians(angle)
        nx = cx + (r - 14) * math.cos(rad)
        ny = cy - (r - 14) * math.sin(rad)

        # shadow
        c.create_line(cx, cy, nx, ny, fill="#0d1117", width=6, capstyle="round")
        # needle
        c.create_line(cx, cy, nx, ny, fill="white", width=3, capstyle="round")
        # hub
        c.create_oval(cx-9, cy-9, cx+9, cy+9,
                      fill=self.card_color, outline="white", width=3)
        c.create_oval(cx-3, cy-3, cx+3, cy+3, fill="white", outline="")

    def draw_chart(self, category):
        c = self.chart_canvas
        c.delete("all")
        entries = [
            ("Under", "underweight", 34),
            ("Normal","normal",      54),
            ("Over",  "overweight",  42),
            ("Obese", "obese",       66),
        ]
        bar_w, bottom = 20, 76

        for i, (label, key, h) in enumerate(entries):
            x0 = 10 + i * 40
            y0 = bottom - h
            active = (key == category)
            clr = self.colors[key] if active else self.colors_dim[key]

            if active:
                # glow border
                c.create_rectangle(x0-2, y0-4, x0+bar_w+2, bottom+1,
                                   fill="", outline=self.colors[key], width=1)
            c.create_rectangle(x0, y0, x0+bar_w, bottom, fill=clr, outline="")

            txt_clr = self.colors[key] if active else self.text_gray
            c.create_text(x0 + bar_w//2, bottom + 10, text=label,
                          fill=txt_clr, font=("Segoe UI", 7))

    # ─────────────────────────── LOGIC ────────────────────────────────
    def _sync_labels(self):
        self.weight_label.configure(
            text=f"{self.weight_slider.get():.1f} kg")
        self.height_label.configure(
            text=f"{self.height_slider.get():.1f} cm")

    def calculate_bmi(self):
        w   = self.weight_slider.get()
        h   = self.height_slider.get() / 100
        bmi = w / (h * h)

        self.bmi_val_lbl.configure(text=f"{bmi:.1f}")

        if bmi < 18.5:
            cat, key, comp, risk = "Underweight",  "underweight", "Underweight", "High"
        elif bmi < 25:
            cat, key, comp, risk = "Normal Weight", "normal",     "Healthy",     "Low"
        elif bmi < 30:
            cat, key, comp, risk = "Overweight",    "overweight", "Overweight",  "Moderate"
        else:
            cat, key, comp, risk = "Obese",         "obese",      "Obese",       "Very High"

        ranges = {
            "underweight": "< 18.5",
            "normal":      "18.5 – 24.9",
            "overweight":  "25 – 29.9",
            "obese":       "≥ 30",
        }

        self.cat_lbl.configure(text=cat, text_color=self.colors[key])
        self.range_lbl.configure(text=f"Healthy range: {ranges[key]}")
        self.comp_lbl.configure(text=comp, text_color=self.colors[key])
        self.risk_lbl.configure(text=risk)
        self.draw_gauge(bmi)
        self.draw_chart(key)

    def clear_fields(self):
        self.weight_slider.set(72.5)
        self.height_slider.set(178.0)
        self._sync_labels()
        self.calculate_bmi()


if __name__ == "__main__":
    app = BMICalculator()
    app.mainloop()
