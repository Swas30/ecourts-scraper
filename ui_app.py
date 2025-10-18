# ui_app.py — FINAL POLISHED VERSION

import os
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from tkhtmlview import HTMLLabel  # For displaying HTML in Tkinter

# Import backend functions
from backend import get_captcha_and_token, submit_captcha_and_fetch

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)


class EcourtsApp:
    def __init__(self, root):
        self.root = root
        root.title("eCourts Scraper (Tk UI)")
        root.geometry("700x600")
        root.resizable(False, False)

        self._latest_session = None
        self._latest_app_token = None
        self._latest_captcha_path = None

        self.setup_ui()

    #Setup UI layout

    def setup_ui(self):
        pad = 8
        ttk.Label(self.root, text="eCourts Scraper", font=("Helvetica", 16, "bold")).pack(pady=(12, 6))

        frame = ttk.Frame(self.root)
        frame.pack(fill="x", padx=pad)

        ttk.Label(frame, text="Cause List Date (DD-MM-YYYY):").grid(row=0, column=0, sticky="w", pady=(6, 0))
        self.date_entry = ttk.Entry(frame, width=20)
        self.date_entry.grid(row=0, column=1, sticky="w", padx=(6, 0))

        ttk.Label(frame, text="Judge Code (like 1^413):").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.judge_entry = ttk.Entry(frame, width=40)
        self.judge_entry.grid(row=1, column=1, sticky="w", padx=(6, 0))

        ttk.Label(frame, text="Court label (optional):").grid(row=2, column=0, sticky="w", pady=(6, 0))
        self.court_label_entry = ttk.Entry(frame, width=40)
        self.court_label_entry.grid(row=2, column=1, sticky="w", padx=(6, 0))

        # Captcha
        self.captcha_frame = ttk.Frame(self.root)
        self.captcha_frame.pack(fill="x", padx=pad, pady=(12, 0))

        self.captcha_image_label = ttk.Label(self.captcha_frame)
        self.captcha_image_label.grid(row=0, column=0, rowspan=3, padx=(0, 12))

        right = ttk.Frame(self.captcha_frame)
        right.grid(row=0, column=1, sticky="nw")
        ttk.Label(right, text="CAPTCHA:").pack(anchor="w")
        self.captcha_entry = ttk.Entry(right, width=20)
        self.captcha_entry.pack(anchor="w", pady=(6, 0))

        ttk.Button(right, text="Fetch CAPTCHA", command=self.on_click_fetch_captcha).pack(anchor="w", pady=(8, 4))

        ttk.Button(self.root, text="Fetch Cause List", command=self.on_click_fetch_cause_list).pack(pady=(10, 6))

        self.status_label = ttk.Label(self.root, text="Load captcha to begin.", foreground="blue")
        self.status_label.pack(pady=(6, 0))

    
    # Fetch Captcha
    def on_click_fetch_captcha(self):
        judge = self.judge_entry.get().strip() or "1^5"
        date = self.date_entry.get().strip() or ""
        court_label = self.court_label_entry.get().strip() or judge

        self.status_label.config(text="Fetching captcha...", foreground="black")
        self.root.update_idletasks()

        def worker():
            try:
                sess_obj, img_path, token, errmsg = get_captcha_and_token(judge, date, court_label)
            except Exception as e:
                self.root.after(0, lambda: self._show_error(f"Captcha fetch failed: {e}"))
                return

            if not img_path:
                self.root.after(0, lambda: self._show_error(f"Captcha error: {errmsg or 'no image returned'}"))
                return

            self._latest_session = sess_obj
            self._latest_app_token = token
            self._latest_captcha_path = img_path
            self.root.after(0, lambda: self._display_captcha(img_path))
            self.root.after(0, lambda: self.status_label.config(text="Captcha loaded. Type it and click Fetch Cause List.", foreground="green"))

        threading.Thread(target=worker, daemon=True).start()

    
    # Display Captcha
    
    def _display_captcha(self, img_path):
        try:
            img = Image.open(img_path)
            img = img.resize((200, 80))
            tk_img = ImageTk.PhotoImage(img)
            self.captcha_image_label.configure(image=tk_img)
            self.captcha_image_label.image = tk_img
        except Exception as e:
            self._show_error(f"Failed to open captcha image: {e}")

    
    # Fetch Cause List
    
    def on_click_fetch_cause_list(self):
        date = self.date_entry.get().strip()
        judge = self.judge_entry.get().strip()
        captcha = self.captcha_entry.get().strip()
        court_label = self.court_label_entry.get().strip() or judge
        token = getattr(self, "_latest_app_token", "")
        sess_obj = getattr(self, "_latest_session", None)

        if not all([date, judge, captcha, token, sess_obj]):
            messagebox.showerror("Error", "Please enter Date, Judge, load captcha and type captcha before fetching.")
            return

        self.status_label.config(text="Submitting captcha and fetching cause list...", foreground="black")
        self.root.update_idletasks()

        def worker():
            try:
                res = submit_captcha_and_fetch(judge, date, court_label, captcha, token, session_obj=sess_obj)
            except Exception as e:
                self.root.after(0, lambda: self._show_error(f"Exception during fetch: {e}"))
                return

            def finish():
                status = res.get("status")
                saved_path = res.get("saved")

                if status == 1:
                    # --- open result viewer ---
                    self._open_result_window(saved_path)
                    self.status_label.config(text=f"Success - response saved to {saved_path}", foreground="green")
                else:
                    err = res.get("err") or "Unknown error"
                    self._show_error(f"Server returned error: {err}")

            self.root.after(0, finish)

        threading.Thread(target=worker, daemon=True).start()

    
    # Open result in tk window
    def _open_result_window(self, html_path):
        if not os.path.exists(html_path):
            messagebox.showerror("Error", f"File not found: {html_path}")
            return

        new_win = tk.Toplevel(self.root)
        new_win.title("Cause List Viewer")
        new_win.geometry("900x700")

        try:
            html_content = open(html_path, "r", encoding="utf-8").read()
        except Exception as e:
            html_content = f"<h3 style='color:red'>Failed to read cause list: {e}</h3>"

        html_view = HTMLLabel(new_win, html=html_content, width=100, height=50)
        html_view.pack(fill="both", expand=True, padx=10, pady=10)

        ttk.Button(new_win, text="Close", command=new_win.destroy).pack(pady=6)

    # Error helper
    
    def _show_error(self, msg):
        self.status_label.config(text=msg, foreground="red")
        messagebox.showerror("Error", msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = EcourtsApp(root)
    root.mainloop()
